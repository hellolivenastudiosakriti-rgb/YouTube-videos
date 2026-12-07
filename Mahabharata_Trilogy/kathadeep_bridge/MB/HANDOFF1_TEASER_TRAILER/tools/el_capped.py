#!/usr/bin/env python3
"""el_capped.py: the only way agents call ElevenLabs (owner decision U7): a per-task cap, an account reserve and a ledger.
id: HT1-TOOL-EL · version: 1.8 · date: 2026-12-07 · status: READY

The key is read from ELEVENLABS_API_KEY, or from the file named by ELEVENLABS_KEY_FILE (or --key-file). It is never printed,
logged or written anywhere. A voice is found by its NAME: the speaker's row in the local cast file (voice_ids.local.csv, never
committed or zipped) if there is one, else its LOCKED row in the kit's voices.csv (v1.1). The id is looked up at run time and
kept in memory only; no file needs an id. The ledger records the voice NAME, never the id.
v1.2: a LOCKED row may name its model in `settings` ("model eleven_v3"); an OFF line of such a voice is sent as its tts_v3
text (v3 direction tags, the way the owner heard it in the audition), with only stability and similarity.
v1.3: stt on a line take (L10_t2.mp3, voice_temp/L10.mp3) prints its speech length, first word to last word, against the
line's slot (est_s in lines.csv). LONGER: make another take; if three takes are longer, STOP and send the lengths to the Brain.
v1.4: a key file saved with a byte-order mark (Notepad) works too; HTTP 401 says to STOP and tell the owner, never to open the file.
v1.5 (B66): music <cue> composes a cue of EDIT_*/music.csv with Eleven Music (instrumental, the cue's length plus a 1.5 s tail);
a WALLA line whose LOCKED row names several voices ("A; B") makes one take per voice (W01_v1.mp3, W01_v2.mp3 ...).
plan <cue> asks Eleven Music for a composition plan (JSON, sections with lengths); music <cue> --plan <file> composes from a
plan whose section lengths the Brain set to the picture (music cut to the edit, B66).
v1.6 (B68): music and plan also take a VOX row of sounds.csv (a sung title): sung, not instrumental, takes into
<media>/sfx/takes/<id>_t1.mp3 (or _p1 from a plan); the words go in the plan's `lines`.
stt --stt-grain character gives every letter its time (where each syllable of the sung title starts).
v1.7 (B69): a temp take (--temp) of an ON line in a v3 voice is sent as its tts_v3 text (direction tags) when it has one;
a local cast row (--cast) can name "eleven_v3" for a temp take without changing the LOCKED voice.
v1.8 (B71): stt --events also tags the sounds that are not words (crying, shouting, sighs, laughter) and the speakers:
the Brain's ears for a take's emotion, next to tools/listen.py.

  python el_capped.py quota
  python el_capped.py tts L09 --task S8-L09 --cap 600 --takes 3        -> <media>/voice/takes/L09_t1.mp3 ...
  python el_capped.py tts L02 --task S6-TEMP --cap 900 --temp          -> <media>/voice_temp/L02.mp3 (animatic only; ON lines too)
  python el_capped.py sts TT-HALL-06 --task S8-HALL06 --cap 2500        -> <media>/voice/TT-HALL-06.wav (STS of the chosen take)
  python el_capped.py stt <media>/voice/TT-HALL-06.wav --task QC-HALL06 -> <media>/stt/TT-HALL-06.json (word timings)
  python el_capped.py sfx SFX_DICE --task S9-SFX --cap 400 --takes 2    -> <media>/sfx/takes/SFX_DICE_t1.mp3 ...
  python el_capped.py isolate <file> --task S8-ISO --cap 500            -> <file>_iso.wav (echo or noise in a take)
  python el_capped.py music TZ-M3 --task S9-MUS --cap 9000 --takes 2    -> <media>/music/takes/TZ-M3_t1.mp3 ...
  python el_capped.py music VOX_TITLE --task S9-VOX --cap 2000 --plan <plan.json>  -> <media>/sfx/takes/VOX_TITLE_p1.mp3 (sung)
  python el_capped.py plan TZ-M3 --task S9-MUS                          -> <media>/music/plans/TZ-M3_plan.json
  python el_capped.py music TZ-M3 --plan TZ-M3_sync.json --task S9-MUS  -> <media>/music/takes/TZ-M3_p1.mp3 (sections timed)
Exit codes: 0 ok, 3 refused by the cap or the reserve (nothing was sent), 2 API or input error.
"""
import argparse, csv, datetime, hashlib, io, json, os, re, subprocess, sys, time, urllib.error, urllib.parse, urllib.request
from pathlib import Path

API = 'https://api.elevenlabs.io'
LEDGER_COLS = ['utc', 'task', 'cmd', 'asset', 'model', 'voice_name', 'est', 'cost', 'out', 'sha256', 'request_id', 'status']
PER_SEC = {'sts': 17.0, 'isolate': 17.0, 'sfx': 40.0, 'stt': 0.0, 'music': 60.0}   # credit estimates per audio second [E]; the ledger keeps the real cost


def read_csv(path):
    with open(path, encoding='utf-8-sig') as f:
        text = f.read()
    if text.startswith('#'):
        text = text.split('\n', 1)[1]
    return list(csv.DictReader(io.StringIO(text)))


class EL:
    def __init__(self, a):
        self.a = a
        self.kit = Path(a.kit)
        self.media = Path(a.media)
        self.ledger = self.media / 'ledger_elevenlabs.csv'
        key = os.environ.get('ELEVENLABS_API_KEY', '').strip()
        kf = a.key_file or os.environ.get('ELEVENLABS_KEY_FILE', '')
        if not key and kf:
            try:
                key = Path(kf).read_text(encoding='utf-8-sig').strip()
            except OSError:
                raise SystemExit('Key file not readable (path given by --key-file or ELEVENLABS_KEY_FILE).')
        if not key and not a.proxy_auth:
            raise SystemExit('No key: set ELEVENLABS_API_KEY or ELEVENLABS_KEY_FILE (or --proxy-auth behind a proxy that adds it).')
        self._key = key or 'proxy-injected'

    # ---------- http (the key goes only into the request header)
    def req(self, method, path, body=None, ctype='application/json', timeout=300):
        data = json.dumps(body).encode() if isinstance(body, dict) else body
        h = {'xi-api-key': self._key}
        if data is not None:
            h['Content-Type'] = ctype
        r = urllib.request.Request(API + path, data=data, headers=h, method=method)
        for attempt in range(4):
            try:
                with urllib.request.urlopen(r, timeout=timeout) as resp:
                    return resp.read(), {k.lower(): v for k, v in resp.headers.items()}
            except urllib.error.HTTPError as e:
                msg = e.read()[:300].decode('utf-8', 'replace')
                if e.code in (429, 500, 502, 503) and attempt < 3:
                    time.sleep(3 * 2 ** attempt)
                    continue
                hint = (' The key was refused or lacks a permission: STOP and tell the owner; never open or print the key file.'
                        if e.code == 401 else '')
                raise SystemExit('%s %s: HTTP %d %s%s' % (method, path, e.code, re.sub(r'[A-Za-z0-9_\-]{28,}', '[redacted]', msg), hint))
            except urllib.error.URLError as e:
                if attempt < 3:
                    time.sleep(3 * 2 ** attempt)
                    continue
                raise SystemExit('%s %s: network error %s' % (method, path, e.reason))

    def multipart(self, fields, files):
        b = '----htone' + hashlib.md5(os.urandom(8)).hexdigest()
        out = io.BytesIO()
        for k, v in fields.items():
            out.write(('--%s\r\nContent-Disposition: form-data; name="%s"\r\n\r\n%s\r\n' % (b, k, v)).encode('utf-8'))
        for k, (name, data, ct) in files.items():
            out.write(('--%s\r\nContent-Disposition: form-data; name="%s"; filename="%s"\r\nContent-Type: %s\r\n\r\n' % (b, k, name, ct)).encode('utf-8'))
            out.write(data + b'\r\n')
        out.write(('--%s--\r\n' % b).encode())
        return out.getvalue(), 'multipart/form-data; boundary=%s' % b

    def quota(self):
        data, _ = self.req('GET', '/v1/user/subscription')
        j = json.loads(data)
        return int(j.get('character_count', 0)), int(j.get('character_limit', 0)), j.get('next_character_count_reset_unix')

    # ---------- cap, reserve and ledger
    def spent(self, task):
        if not self.ledger.exists():
            return 0.0
        tot = 0.0
        with open(self.ledger, encoding='utf-8') as f:
            for r in csv.DictReader(f):
                if r['task'] == task and r['status'] == 'ok':
                    tot += float(r['cost'] or r['est'] or 0)
        return tot

    def guard(self, est):
        if not self.a.task:
            raise SystemExit('--task is required for spending commands (it names the cap).')
        sp = self.spent(self.a.task)
        if sp + est > self.a.cap:
            print('REFUSED: task %s has spent %.0f of its cap %d; this call needs about %.0f. Ask the DIRECTOR for a bigger cap.' % (self.a.task, sp, self.a.cap, est))
            sys.exit(3)
        used, limit, _ = self.quota()
        if limit and limit - used - est < self.a.reserve:
            print('REFUSED: the account would drop below its reserve of %d characters (left %d). The DIRECTOR decides.' % (self.a.reserve, limit - used))
            sys.exit(3)
        return used

    def log(self, **row):
        new = not self.ledger.exists()
        self.ledger.parent.mkdir(parents=True, exist_ok=True)
        with open(self.ledger, 'a', encoding='utf-8', newline='') as f:
            w = csv.DictWriter(f, fieldnames=LEDGER_COLS)
            if new:
                w.writeheader()
            row.setdefault('utc', datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'))
            w.writerow({k: row.get(k, '') for k in LEDGER_COLS})

    def actual(self, h, before):
        c = h.get('character-cost') or h.get('x-character-count')
        if c and str(c).isdigit():
            return float(c)
        try:
            return float(self.quota()[0] - before)
        except SystemExit:
            return ''

    def save(self, path, data):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
        return hashlib.sha256(data).hexdigest()[:16]

    # ---------- cast
    def voices(self, speaker):
        """v1.5: a LOCKED row may list several names separated by ';' (a walla of designed voices): one row per name."""
        k = next((r for r in read_csv(self.kit / 'voices.csv') if r['id'] == speaker), None)
        names = [n.strip() for n in (k or {}).get('candidates', '').split(';') if n.strip()]
        if not k or k['status'] != 'LOCKED' or len(names) < 2:
            return [self.voice(speaker)]
        out = []
        for n in names:
            row = dict(speaker=speaker, voice_name=n, voice_id='', model='')
            row.update({m.group(1): m.group(2) for m in re.finditer(r'(stability|similarity|style|speed)\s+([\d.]+)', k['settings'])})
            mm = re.search(r'model\s+(eleven_\w+)', k['settings'])
            if mm:
                row['model'] = mm.group(1)
            out.append(dict(row, voice_id=self.voice_id(n)))   # memory only
        return out

    def voice(self, speaker):
        cast = Path(self.a.cast or os.environ.get('EL_CAST') or (self.media / 'voice_ids.local.csv'))
        row = next((r for r in read_csv(cast) if r['speaker'] == speaker), None) if cast.exists() else None
        if row is None:   # v1.1: the LOCKED row of voices.csv, found by name
            k = next((r for r in read_csv(self.kit / 'voices.csv') if r['id'] == speaker), None)
            if not k or k['status'] != 'LOCKED':
                raise SystemExit('Speaker %s has no LOCKED voice yet (S4): the owner picks by ear first.' % speaker)
            row = dict(speaker=speaker, voice_name=k['candidates'].strip(), voice_id='', model='')
            row.update({m.group(1): m.group(2) for m in re.finditer(r'(stability|similarity|style|speed)\s+([\d.]+)', k['settings'])})
            mm = re.search(r'model\s+(eleven_\w+)', k['settings'])   # v1.2: the model the owner heard
            if mm:
                row['model'] = mm.group(1)
        if not row.get('voice_id'):
            row = dict(row, voice_id=self.voice_id(row['voice_name']))   # memory only: never written, logged or printed
        return row

    def voice_id(self, name):
        norm = lambda s: re.sub(r'\s+', ' ', re.sub('[\u2013\u2014]', '-', s)).strip().casefold()
        if not hasattr(self, '_ids'):
            self._ids, tok = {}, ''
            while True:
                d, _ = self.req('GET', '/v2/voices?page_size=100' + ('&next_page_token=' + urllib.parse.quote(tok) if tok else ''))
                j = json.loads(d)
                for v in j.get('voices', []):
                    self._ids.setdefault(norm(v.get('name', '')), []).append(v['voice_id'])
                tok = j.get('next_page_token') or ''
                if not j.get('has_more') or not tok:
                    break
        hits = self._ids.get(norm(name), [])
        if len(hits) != 1:
            raise SystemExit('Voice "%s": %d matches in the account, need exactly 1. Add it from the Voice Library, or fix the name in voices.csv.' % (name, len(hits)))
        return hits[0]

    @staticmethod
    def settings(v):
        if (v.get('model') or '') == 'eleven_v3':   # v1.2: as auditioned; v3 takes no style or speaker boost
            return dict(stability=float(v.get('stability') or 0.5), similarity_boost=float(v.get('similarity') or 0.8))
        s = dict(stability=float(v.get('stability') or 0.4), similarity_boost=float(v.get('similarity') or 0.8),
                 style=float(v.get('style') or 0.3), use_speaker_boost=True)
        if v.get('speed'):
            s['speed'] = float(v['speed'])
        return s

    # ---------- commands
    def tts(self, line_id):
        lines = {r['id']: r for r in read_csv(self.kit / 'lines.csv')}
        x = lines.get(line_id) or sys.exit('Unknown line %s' % line_id)
        temp = getattr(self.a, 'temp', False)
        if x['kind'] not in ('OFF', 'WALLA') and not temp:
            raise SystemExit('%s is an ON line: use sts on the chosen take instead (or --temp for an animatic voice).' % line_id)
        vs = self.voices(x['speaker']) if x['kind'] == 'WALLA' else [self.voice(x['speaker'])]
        jobs = [(v, k) for v in vs for k in range(1, (1 if (temp or len(vs) > 1) else self.a.takes) + 1)]
        for n, (v, k) in enumerate(jobs, 1):
            model = v.get('model') or 'eleven_multilingual_v2'
            if x['kind'] == 'ON':   # v1.7: a v3 temp take of an ON line follows its tts_v3 direction when it has one
                text = x['tts_v3'] if (model == 'eleven_v3' and (x.get('tts_v3') or '').strip()) else self.respell(x['text_hi'])
            else:
                text = (x.get('tts_v3') or x['tts_text']) if model == 'eleven_v3' else x['tts_text']
            before = self.guard(len(text))
            body = dict(text=text, model_id=model, voice_settings=self.settings(v))
            data, h = self.req('POST', '/v1/text-to-speech/%s?output_format=mp3_44100_192' % v['voice_id'], body)
            # --temp: one take for the animatic only; build_edit reads voice_temp\ in animatic mode and never in draft or final
            # a walla of several voices: one take per voice, W01_v1.mp3 ... (mixed and panned by the sound agent or make_pack.py)
            name = ('%s_v%d.mp3' % (line_id, n)) if len(vs) > 1 else ('%s_t%d.mp3' % (line_id, k))
            out = self.media / 'voice_temp' / ('%s.mp3' % line_id) if (temp and len(vs) == 1) else self.media / 'voice' / 'takes' / name
            sha = self.save(out, data)
            self.log(task=self.a.task, cmd='tts-temp' if temp else 'tts', asset=line_id, model=model, voice_name=v['voice_name'], est=len(text),
                     cost=self.actual(h, before), out=str(out.relative_to(self.media)), sha256=sha, request_id=h.get('request-id', ''), status='ok')
            print('ok', out.name, '| file %.2f s (stt gives the speech length)' % self.audio_seconds(out))

    def respell(self, text):
        """v1.5: a temp take of an ON line gets the respellings of lexicon.csv, as OFF lines do (जितम् was heard as चित्तम)."""
        p = self.kit / 'lexicon.csv'
        lex = sorted(((r['devanagari'], r['respelling']) for r in read_csv(p) if r['devanagari'] not in ('', '-')), key=lambda t: -len(t[0])) if p.exists() else []
        for word, sp in lex:
            text = text.replace(word, sp)
        return text

    def audio_seconds(self, f):
        p = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(f)], stdout=subprocess.PIPE, text=True)
        return float(p.stdout.strip() or 0)

    def sts(self, shot):
        shots = {}
        for p in self.kit.glob('SEQ_*/shots.csv'):
            shots.update({r['shot']: r for r in read_csv(p)})
        s = shots.get(shot) or sys.exit('Unknown shot %s' % shot)
        if s['kind'] != 'ON':
            raise SystemExit('%s is not an ON shot.' % shot)
        src = Path(self.a.src) if self.a.src else self.media / 'clips' / (shot + '.mp4')
        if not src.exists():
            raise SystemExit('Chosen take not found: %s (pass --src).' % src)
        wav = self.media / 'voice' / ('_%s_src.wav' % shot)
        wav.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', str(src), '-vn', '-ac', '1', '-ar', '44100', str(wav)], check=True)
        audio = wav.read_bytes(); wav.unlink()
        v = self.voice(s['speaker'])
        before = self.guard(self.audio_seconds(src) * PER_SEC['sts'])
        body, ct = self.multipart(dict(model_id='eleven_multilingual_sts_v2', voice_settings=json.dumps(self.settings(v)), remove_background_noise='true'),
                                  dict(audio=(shot + '.wav', audio, 'audio/wav')))
        data, h = self.req('POST', '/v1/speech-to-speech/%s?output_format=mp3_44100_192' % v['voice_id'], body, ct)
        mp3 = self.media / 'voice' / 'takes' / ('%s_sts.mp3' % shot)
        sha = self.save(mp3, data)
        out = self.media / 'voice' / (shot + '.wav')
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', str(mp3), '-ar', '48000', '-ac', '2', str(out)], check=True)
        self.log(task=self.a.task, cmd='sts', asset=shot, model='eleven_multilingual_sts_v2', voice_name=v['voice_name'],
                 est=round(self.audio_seconds(src) * PER_SEC['sts']), cost=self.actual(h, before), out=str(out.relative_to(self.media)),
                 sha256=sha, request_id=h.get('request-id', ''), status='ok')
        print('ok', out.name, '(now run: el_capped.py stt on it, then qc_clip.py --stt)')

    def stt(self, f):
        f = Path(f)
        before = self.guard(0)
        body, ct = self.multipart(dict(model_id=self.a.stt_model, language_code='hin', timestamps_granularity=self.a.stt_grain, tag_audio_events='true' if self.a.events else 'false', diarize='true' if self.a.events else 'false'),
                                  dict(file=(f.name, f.read_bytes(), 'audio/wav' if f.suffix == '.wav' else 'audio/mpeg')))
        data, h = self.req('POST', '/v1/speech-to-text', body, ct)
        stem = f.stem.replace('_sts', '')
        out = self.media / 'stt' / (stem + '.json')
        sha = self.save(out, data)
        self.log(task=self.a.task, cmd='stt', asset=stem, model=self.a.stt_model, est=0, cost=self.actual(h, before),
                 out=str(out.relative_to(self.media)), sha256=sha, request_id=h.get('request-id', ''), status='ok')
        js = json.loads(data)
        print('ok', out.name, '|', js.get('text', '')[:160])
        lid = stem.split('_t')[0]   # v1.3: a line take: its speech length against the slot the edit was timed with
        line = {r['id']: r for r in read_csv(self.kit / 'lines.csv')}.get(lid)
        ws = [w for w in js.get('words', []) if w.get('type') == 'word']
        if line and ws and line.get('est_s'):
            sec, slot = ws[-1]['end'] - ws[0]['start'], float(line['est_s'])
            print('speech %.2f s, slot %.2f s: %s' % (sec, slot, 'OK' if sec <= slot + 0.1 else
                  'LONGER than its slot. Make another take; if three takes are longer, STOP and send the lengths to the Brain.'))

    def sfx(self, sid):
        snd = {r['id']: r for r in read_csv(self.kit / 'sounds.csv')}
        x = snd.get(sid) or sys.exit('Unknown sound %s' % sid)
        sec = min(22.0, float(x['sec'] or 5))
        tail = 'High-end cinema sound design, clean, wide stereo, no music, no voices.'
        prompt = x['prompt'] if tail in x['prompt'] else x['prompt'].rstrip('. ') + '. ' + tail
        for k in range(1, self.a.takes + 1):
            before = self.guard(sec * PER_SEC['sfx'])
            data, h = self.req('POST', '/v1/sound-generation', dict(text=prompt, duration_seconds=sec, prompt_influence=0.45))
            out = self.media / 'sfx' / 'takes' / ('%s_t%d.mp3' % (sid, k))
            sha = self.save(out, data)
            self.log(task=self.a.task, cmd='sfx', asset=sid, model='eleven_text_to_sound_v2', est=round(sec * PER_SEC['sfx']), cost=self.actual(h, before),
                     out=str(out.relative_to(self.media)), sha256=sha, request_id=h.get('request-id', ''), status='ok')
            print('ok', out.name)

    def cue(self, cue):
        """v1.6: a cue of EDIT_*/music.csv (instrumental) or a VOX row of sounds.csv (sung): (row, seconds, sung)."""
        rows = {}
        for p in sorted(self.kit.glob('EDIT_*/music.csv')):
            rows.update({r['cue']: r for r in read_csv(p)})
        if cue in rows:
            return rows[cue], min(600.0, float(rows[cue]['length']) + 1.5), False
        snd = {r['id']: r for r in read_csv(self.kit / 'sounds.csv')}
        if cue in snd and snd[cue]['type'] == 'VOX':
            return snd[cue], min(60.0, float(snd[cue]['sec'] or 8)), True
        sys.exit('Unknown cue %s (EDIT_*/music.csv, or a VOX row of sounds.csv)' % cue)

    def music(self, cue):
        """v1.5: one cue of EDIT_*/music.csv, instrumental, the cue's length plus a 1.5 s tail (the edit fades or cuts it).
        v1.6: a VOX row of sounds.csv is sung (no force_instrumental); its takes go to <media>/sfx/takes/.
        Eleven Music, self-serve terms [E, 6 Dec]: online use such as YouTube is allowed on a paid plan; film, TV and radio are not."""
        x, sec, sung = self.cue(cue)
        plan = json.loads(Path(self.a.plan).read_text(encoding='utf-8')) if self.a.plan else None
        if plan:
            sec = sum(int(z['duration_ms']) for z in plan['sections']) / 1000.0
        for k in range(1, self.a.takes + 1):
            before = self.guard(sec * PER_SEC['music'])
            body = dict(prompt=x['prompt'], music_length_ms=int(sec * 1000), model_id='music_v1', force_instrumental=True)
            if sung:
                body.pop('force_instrumental')
            if plan:   # sections timed to the picture: the plan replaces prompt and length; each section keeps its length
                body = dict(composition_plan=plan, model_id='music_v1', respect_sections_durations=True)
            try:
                data, h = self.req('POST', '/v1/music?output_format=mp3_44100_192', body, timeout=600)
            except SystemExit as e:   # an API without an optional field: drop it and send once more (the text already says instrumental)
                opt = [f for f in ('force_instrumental', 'respect_sections_durations') if f in body and f in str(e)]
                if 'HTTP 4' not in str(e) or not opt:
                    raise
                for f in opt:
                    body.pop(f)
                data, h = self.req('POST', '/v1/music?output_format=mp3_44100_192', body, timeout=600)
            out = self.media / ('sfx' if sung else 'music') / 'takes' / ('%s_%s%d.mp3' % (cue, 'p' if plan else 't', k))
            sha = self.save(out, data)
            self.log(task=self.a.task, cmd='music-plan' if plan else 'music', asset=cue, model='music_v1', est=round(sec * PER_SEC['music']), cost=self.actual(h, before),
                     out=str(out.relative_to(self.media)), sha256=sha, request_id=h.get('request-id', ''), status='ok')
            print('ok', out.name, '| %.2f s' % self.audio_seconds(out))

    def plan(self, cue):
        """v1.5: a composition plan for a cue (sections, styles, lengths) to edit before composing; the plan itself costs nothing [E]."""
        x, sec, sung = self.cue(cue)
        self.guard(0)
        data, h = self.req('POST', '/v1/music/plan', dict(prompt=x['prompt'], music_length_ms=int(sec * 1000), model_id='music_v1'))
        out = self.media / 'music' / 'plans' / ('%s_plan.json' % cue)
        sha = self.save(out, data)
        self.log(task=self.a.task, cmd='plan', asset=cue, model='music_v1', est=0, cost='', out=str(out.relative_to(self.media)),
                 sha256=sha, request_id=h.get('request-id', ''), status='ok')
        j = json.loads(data)
        for z in j.get('sections', []):
            print('%-22s %6d ms  %s' % (z.get('section_name', '?')[:22], int(z.get('duration_ms', 0)), ', '.join(z.get('positive_local_styles', []))[:90]))
        print('ok', out.name)

    def isolate(self, f):
        f = Path(f)
        before = self.guard(self.audio_seconds(f) * PER_SEC['isolate'])
        body, ct = self.multipart({}, dict(audio=(f.name, f.read_bytes(), 'audio/wav' if f.suffix == '.wav' else 'audio/mpeg')))
        data, h = self.req('POST', '/v1/audio-isolation', body, ct)
        out = f.with_name(f.stem + '_iso.mp3')
        sha = self.save(out, data)
        self.log(task=self.a.task, cmd='isolate', asset=f.stem, model='audio-isolation', est=round(self.audio_seconds(f) * PER_SEC['isolate']),
                 cost=self.actual(h, before), out=out.name, sha256=sha, request_id=h.get('request-id', ''), status='ok')
        print('ok', out.name)


def main():
    here = Path(__file__).resolve().parent
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('cmd', choices=['quota', 'tts', 'sts', 'stt', 'sfx', 'isolate', 'music', 'plan'])
    ap.add_argument('target', nargs='?', help='line id (tts), shot id (sts), sound id (sfx), music cue or VOX sound (music, plan) or a file (stt, isolate)')
    ap.add_argument('--task', default=None, help='task id given by the DIRECTOR; the cap counts per task')
    ap.add_argument('--cap', type=int, default=1000, help='credits this task may spend in total (default 1000)')
    ap.add_argument('--reserve', type=int, default=20000, help='never let the account drop below this many characters')
    ap.add_argument('--takes', type=int, default=1)
    ap.add_argument('--temp', action='store_true', help='tts: one take into <media>/voice_temp/<line>.mp3, ON lines too (animatic only)')
    ap.add_argument('--src', default=None, help='sts: the chosen take (default <media>/clips/<shot>.mp4)')
    ap.add_argument('--plan', default=None, help='music: a composition plan (JSON) whose sections are timed to the picture')
    ap.add_argument('--stt-model', default='scribe_v2')
    ap.add_argument('--events', action='store_true', help='stt: v1.8 tag non-speech sounds (crying, shouting ...) and speakers')
    ap.add_argument('--stt-grain', default='word', choices=['word', 'character'], help='stt: v1.6 character = a time for every letter (the syllables of a sung title)')
    ap.add_argument('--kit', default=str(here.parent))
    ap.add_argument('--media', default=None)
    ap.add_argument('--cast', default=None, help='local cast file with voice ids (never committed)')
    ap.add_argument('--key-file', default=None)
    ap.add_argument('--proxy-auth', action='store_true', help='send no key (a proxy adds it)')
    a = ap.parse_args()
    a.media = a.media or str(Path(a.kit).resolve().parent / 'media')
    el = EL(a)
    if a.cmd == 'quota':
        used, limit, reset = el.quota()
        when = datetime.datetime.fromtimestamp(reset, datetime.timezone.utc).strftime('%Y-%m-%d') if reset else '?'
        print('characters used %d of %d (left %d); resets %s' % (used, limit, limit - used, when))
        return 0
    if not a.target:
        raise SystemExit('%s needs a target' % a.cmd)
    getattr(el, a.cmd)(a.target)
    return 0


if __name__ == '__main__':
    sys.exit(main())
