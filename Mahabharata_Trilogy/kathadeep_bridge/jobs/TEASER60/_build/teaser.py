#!/usr/bin/env python3
"""TEASER60 audio + 60 s build (Mahabharat-Claude side of the Kathadeep pipeline).

  python3 teaser.py fetch            # OFF lines + TTS fallbacks from ElevenLabs history -> vo/<shot>_tts.wav (cut by STT word times)
  python3 teaser.py regen T10 T12    # fresh untagged v2 take (v2 reads [tags] aloud)
  python3 teaser.py sts  [T06 ...]   # clips/<shot>.mp4 -> audio isolation -> tools/el_generate.py sts -> STT check -> vo/<shot>_sts.wav
  python3 teaser.py check FILE SHOT  # speech-to-text one file against the shot's line
  python3 teaser.py build [--disclaimer]   # 60.0 s video + mix -> build/TEASER60_vNN.mp4, report.md

Media lives in 04_Production/deliverables/TEASER60/ (git-ignored):
  clips/<shot>.mp4   Captain's Flow / Vids clips, named by shot ID      frames/<shot>_start.png  stills (used if no clip)
  sfx/<SFX_ID>.mp3   the 43 SFX (TRL01_Audio_VO_SFX.zip -> sfx/)         music/M01_teaser.wav     Flow Music cue
  edit.csv           optional per-shot overrides: shot,in_s,vo  (vo = sts | tts | none)
Levels (audio.md): VO -17 LUFS, ambience -30, music -25 ducked under VO, master -14 LUFS, true peak <= -1 dBTP.
No voice_id / key is written anywhere: voices come from the ElevenLabs history at run time (see el_generate.cast_from_history).
"""
import csv, difflib, hashlib, json, os, re, subprocess, sys, time, unicodedata, urllib.request, urllib.error

HERE = os.path.dirname(os.path.abspath(__file__))
JOB = os.path.dirname(HERE)
MBH = os.path.abspath(os.path.join(JOB, '..', '..', '..'))
PROD = os.path.join(MBH, '04_Production')
OUT = os.path.join(PROD, 'deliverables', 'TEASER60')
API = 'https://api.elevenlabs.io'
KEY = os.environ.get('ELEVENLABS_API_KEY', 'proxy-injected')
FPS, W, H = 24, 1920, 1080
sys.path.insert(0, os.path.join(PROD, 'tools'))
import el_generate as EL  # noqa: E402

# shot -> (VOX, voice name prefix in history, tag hint, teaser text); OFF text for T02 / T22 lives in shots.csv notes
LINES = {
    'T02': ('VOX_02', ['Grandpa Danish'], None, 'धर्मक्षेत्रे कुरुक्षेत्रे समवेता युयुत्सवः। मामकाः पाण्डवाश्चैव किमकुर्वत संजय॥'),
    'T06': ('VOX_01A', ['Rudra'], None, None),
    'T07': ('VOX_24', ['Roohi', 'Saanu', 'Anil'], None, None),
    'T08': ('VOX_09', ['Neel'], None, None),
    'T09': ('VOX_24', ['Roohi', 'Saanu', 'Anil'], None, 'सब स्त्रियों में श्रेष्ठ यह कृष्णा — क्षत्रियों का क्षय करेगी।'),
    'T10': ('VOX_11', ['Anil'], '[soft]', None),
    'T11': ('VOX_05', ['Viraj - Calm'], None, None),
    'T12': ('VOX_11', ['Anil'], '[almost a whisper]', None),
    'T13': ('VOX_12', ['Kanika – Confident', 'Kanika - Confident'], None, None),
    'T14': ('VOX_06', ['Ranga'], None, None),
    'T19': ('VOX_13', ['Arjun'], None, None),
    'T22': ('VOX_00', ['Sanjay'], None, 'जो यहाँ है, वही अन्यत्र है; जो यहाँ नहीं, वह कहीं नहीं।'),
}

# SFX cues: (time s on the 60 s timeline, SFX id, gain dB, length s or None, kind) - kind amb = ambience bed (-30 LUFS)
# Times follow audio.md section 3 and shots.csv; fine timing is an estimate until the clips are cut.
SFX = [
    (0.00, 'SFX_TRL_DICE_SLOW', 0, None, 'fx'), (0.00, 'SFX_AMB_ROOM_TONE', 0, 4.5, 'amb'),
    (1.00, 'SFX_DICE_RATTLE', -3, 2.0, 'fx'), (3.00, 'SFX_DICE_CLACK', 0, None, 'fx'),
    (4.50, 'SFX_AMB_KURU_DAWN', 0, 6.5, 'amb'), (10.50, 'SFX_CONCH_FAR', -2, None, 'fx'),
    (11.00, 'SFX_PRESSURE_BOOM', 0, None, 'fx'), (15.00, 'SFX_SKY_VOICE_BED', -4, 2.5, 'fx'),
    (15.20, 'SFX_FLOWER_FALL', -6, 2.0, 'fx'), (22.00, 'SFX_SACRIFICE_FIRE', -4, 3.0, 'fx'),
    (25.00, 'SFX_AMB_COURT', 0, 11.5, 'amb'), (25.00, 'SFX_DICE_CLACK', 0, None, 'fx'),
    (29.00, 'SFX_DICE_CLACK', 0, None, 'fx'), (30.50, 'SFX_TRL_SUBDROP', 0, None, 'fx'),
    (42.00, 'SFX_CONCH_BHISHMA', 0, None, 'fx'), (42.60, 'SFX_CONCH_TUMULT_KURU', -3, 2.0, 'fx'),
    (44.00, 'SFX_CHARIOT_ROLL', -2, 1.5, 'fx'), (45.50, 'SFX_TORCH', -4, 1.0, 'fx'),
    (46.50, 'SFX_HEARTBEAT', 0, 2.0, 'fx'), (48.50, 'SFX_SUN_BLAZE', -2, 3.0, 'fx'),
    (48.50, 'SFX_VISHVARUPA', -3, 3.0, 'fx'), (51.50, 'SFX_GANDIVA_TWANG', 0, None, 'fx'),
    (53.50, 'SFX_TRL_GOLD_FORM', 0, None, 'fx'), (53.50, 'SFX_TRL_WHOOSH', -2, None, 'fx'),
    (55.00, 'SFX_TRL_BRAAM', 0, None, 'fx'),
]


def P(*a):
    return os.path.join(OUT, *a)


def sh(cmd, **kw):
    return subprocess.run(cmd, check=True, capture_output=True, text=True, **kw)


def shots():
    rows = list(csv.DictReader(open(os.path.join(JOB, 'shots.csv'), encoding='utf-8')))
    for r in rows:
        m = re.match(r'(-?)(\d+):(\d+(?:\.\d+)?)', r['start'])
        r['t0'] = (-1 if m.group(1) else 1) * (int(m.group(2)) * 60 + float(m.group(3)))
        r['dur'] = float(r['est_s'])
    return rows


def line_text(sid):
    t = LINES[sid][3]
    if t:
        return t
    return next(r['text'] for r in shots() if r['shot'] == sid)


# ---------- ElevenLabs ----------
def get(path):
    req = urllib.request.Request(API + path, headers={'xi-api-key': KEY})
    for a in range(4):
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                return r.read(), {k.lower(): v for k, v in r.headers.items()}
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503) and a < 3:
                time.sleep(3 * 2 ** a)
                continue
            raise SystemExit(f'{path}: HTTP {e.code} {e.read()[:200]!r}')


def post_form(path, fields, file_field, file_path, mime='audio/wav'):
    b = '----tsr' + hashlib.md5(os.urandom(8)).hexdigest()
    body = b''
    for k, v in fields.items():
        body += f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode()
    body += (f'--{b}\r\nContent-Disposition: form-data; name="{file_field}"; filename="{os.path.basename(file_path)}"\r\n'
             f'Content-Type: {mime}\r\n\r\n').encode() + open(file_path, 'rb').read() + f'\r\n--{b}--\r\n'.encode()
    req = urllib.request.Request(API + path, data=body, method='POST',
                                 headers={'xi-api-key': KEY, 'Content-Type': f'multipart/form-data; boundary={b}'})
    for a in range(4):
        try:
            with urllib.request.urlopen(req, timeout=300) as r:
                return r.read(), {k.lower(): v for k, v in r.headers.items()}
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503) and a < 3:
                time.sleep(3 * 2 ** a)
                continue
            raise SystemExit(f'{path}: HTTP {e.code} {e.read()[:300]!r}')


def history():
    cache = P('cache', 'history.json')
    if os.path.exists(cache) and time.time() - os.path.getmtime(cache) < 600:
        return json.load(open(cache))
    items, after = [], None
    while True:
        d = json.loads(get('/v1/history?page_size=1000' + (f'&start_after_history_item_id={after}' if after else ''))[0])
        items += d['history']
        if not d.get('has_more'):
            break
        after = d['last_history_item_id']
    for i in items:  # keep only what we need; ids stay in the cache dir, which is git-ignored and never zipped
        i.pop('voice_id', None)
        for dl in i.get('dialogue') or []:
            dl.pop('voice_id', None)
    os.makedirs(P('cache'), exist_ok=True)
    json.dump(items, open(cache, 'w'))
    return items


def norm(s):
    s = unicodedata.normalize('NFC', re.sub(r'\[[^\]]*\]', '', s or ''))
    s = s.replace('़', '').replace('्', '').replace('ँ', 'ं')  # nukta, virama, chandrabindu ~ anusvara
    return re.sub(r'[^ऀ-ॣ०-ॿ]', '', s)  # Devanagari letters only, no danda / punctuation


def stt(path):
    """ElevenLabs Scribe, Hindi, word timestamps. Cached by file hash."""
    hsh = hashlib.sha256(open(path, 'rb').read()).hexdigest()[:16]
    cache = P('cache', f'stt_{hsh}.json')
    if os.path.exists(cache):
        return json.load(open(cache))
    last = None
    for model in ('scribe_v2', 'scribe_v1'):
        try:
            d = json.loads(post_form('/v1/speech-to-text', {'model_id': model, 'language_code': 'hin',
                                                            'timestamps_granularity': 'word', 'tag_audio_events': 'false'},
                                     'file', path)[0])
            d['_model'] = model
            os.makedirs(P('cache'), exist_ok=True)
            json.dump(d, open(cache, 'w'), ensure_ascii=False)
            return d
        except SystemExit as e:
            last = e
    raise last


def align(d, ref):
    """Find the reference line inside an STT result. Returns (start_s, end_s, similarity 0-1, heard text)."""
    words = [w for w in d.get('words', []) if w.get('type', 'word') == 'word']
    hyp, owner = '', []
    for i, w in enumerate(words):
        n = norm(w['text'])
        hyp += n
        owner += [i] * len(n)
    r = norm(ref)
    if not hyp or not r:
        return None, None, 0.0, d.get('text', '')
    sm = difflib.SequenceMatcher(None, hyp, r, autojunk=False)
    blocks = [b for b in sm.get_matching_blocks() if b.size >= 2]
    if not blocks:
        return None, None, 0.0, d.get('text', '')
    a0, a1 = blocks[0].a, blocks[-1].a + blocks[-1].size - 1
    w0, w1 = owner[a0], owner[a1]
    span = ''.join(norm(w['text']) for w in words[w0:w1 + 1])
    sim = difflib.SequenceMatcher(None, span, r, autojunk=False).ratio()
    heard = ' '.join(w['text'] for w in words[w0:w1 + 1])
    return words[w0]['start'], words[w1]['end'], sim, heard


def word_diff(heard, ref):
    """Word-level differences, spelling-normalised (so करूँगा = करूंगा). [] = every word matches."""
    h = [norm(w) for w in heard.split() if norm(w)]
    r = [norm(w) for w in re.split(r'[\s—]+', ref) if norm(w)]
    out = []
    for op, a0, a1, b0, b1 in difflib.SequenceMatcher(None, r, h, autojunk=False).get_opcodes():
        if op != 'equal':
            out.append(f"{' '.join(r[a0:a1]) or '∅'} → {' '.join(h[b0:b1]) or '∅'}")
    return out


def loud(path):
    o = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-af', 'loudnorm=print_format=json', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    j = json.loads(o[o.rindex('{'):o.rindex('}') + 1])
    return float(j['input_i']), float(j['input_tp'])


def to_wav(src, dst, ss=None, to=None, gain_to=None):
    """Mono 48 k wav; optional cut and loudness match (linear gain + soft fade so cuts never click)."""
    tmp = dst + '.tmp.wav'
    cmd = ['ffmpeg', '-y', '-loglevel', 'error']
    if ss is not None:
        cmd += ['-ss', f'{ss:.3f}']
    if to is not None:
        cmd += ['-to', f'{to:.3f}']
    cmd += ['-i', src, '-vn', '-ac', '1', '-ar', '48000', tmp]
    sh(cmd)
    af = 'afade=t=in:d=0.015,areverse,afade=t=in:d=0.04,areverse'
    if gain_to is not None:
        i, _ = loud(tmp)
        if i > -70:
            af += f',volume={gain_to - i:.2f}dB'
    sh(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-af', af, dst])
    os.remove(tmp)


def dur(path):
    return float(sh(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path]).stdout.strip())


def log(row):
    led = P('ledger.csv')
    if os.path.exists(led) and any(r['FILE'] == row.get('FILE') and r['SHA256'] == row.get('SHA256')
                                   for r in csv.DictReader(open(led, encoding='utf-8'))):
        return  # same file, same bytes: already proven
    EL.ledger(OUT, {c: row.get(c, '') for c in EL.LEDGER_COLS})


def report(name, rows):
    p = P(name)
    with open(p, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    return p


# ---------- fetch: existing TTS takes from history, cut to the teaser span ----------
def cmd_fetch():
    os.makedirs(P('vo_src'), exist_ok=True)
    os.makedirs(P('vo'), exist_ok=True)
    items = [i for i in history() if i.get('model_id') == 'eleven_multilingual_v2' and i.get('source') == 'TTS']
    out, CUT = [], 'ffmpeg cut of ElevenLabs TTS take (own edit)'
    led = P('ledger.csv')
    if os.path.exists(led):  # fetch re-derives its cuts: replace its old rows, keep everything else
        keep = [r for r in csv.DictReader(open(led, encoding='utf-8')) if r['TOOL'] != CUT]
        with open(led, 'w', encoding='utf-8', newline='') as f:
            w = csv.DictWriter(f, EL.LEDGER_COLS)
            w.writeheader()
            w.writerows(keep)
    for sid, (vox, voices, tag, _) in LINES.items():
        ref = line_text(sid)
        layers, pend = [], []
        for vname in voices:
            hits = [i for i in items if (i.get('voice_name') or '').startswith(vname) and norm(ref) in norm(i.get('text'))]
            clean = [i for i in hits if '[' not in (i.get('text') or '')]  # untagged v2 takes first (v2 speaks tags)
            if clean:
                hits = [i for i in clean if (i.get('text') or '').strip() == ref.strip()] or clean
            elif tag:
                hits = [i for i in hits if (i.get('text') or '').strip().startswith(tag)] or hits
            if not hits:
                print(sid, 'no v2 take for', vname)
                continue
            src = P('vo_src', f"{sid}_{vox}_{vname.split()[0]}_v2.mp3")
            rg = P('cache', f'regen_{sid}_{len(layers)}.mp3')
            if os.path.exists(rg):  # a fresh untagged take made by `regen` wins (history can lag behind)
                row = next(r for r in csv.DictReader(open(P('ledger.csv'), encoding='utf-8')) if r['FILE'] == os.path.relpath(rg, OUT))
                it = dict(history_item_id=row['HISTORY_ITEM_ID'], request_id=row['REQUEST_ID'], text=row['TEXT_OR_PROMPT'],
                          voice_name=row['VOICE_NAME'])
                open(src, 'wb').write(open(rg, 'rb').read())
            else:
                it = max(hits, key=lambda i: i['date_unix'])
            if not os.path.exists(src):
                data, _ = get(f"/v1/history/{it['history_item_id']}/audio")
                open(src, 'wb').write(data)
            d = stt(src)
            t0, t1, sim, heard = align(d, ref)
            whole = dur(src)
            # Multilingual v2 reads [tags] aloud: skip the spoken tag words. If the take is exactly the line (+ tag),
            # cut from the first word after the tag to the end; otherwise use the STT alignment.
            htext = it.get('text') or ''
            ntag = sum(len(re.findall(r'[A-Za-z]+', t)) for t in re.findall(r'\[([^\]]*)\]', htext))
            words = [w for w in d.get('words', []) if w.get('type', 'word') == 'word']
            body = norm(htext)
            if body.startswith(norm(ref)) and len(words) > ntag:
                t0 = words[ntag]['start']
            if body.endswith(norm(ref)) and words:
                t1 = words[-1]['end']
            if sim < 0.5 and len(words) > ntag:  # Sanskrit often comes back in Latin letters: take that run
                run = []
                for w in words[ntag:]:
                    if re.search(r'[\u0900-\u097F]', w['text']):
                        break
                    run.append(w)
                if run:
                    t0, t1, heard, sim = run[0]['start'], run[-1]['end'], ' '.join(w['text'] for w in run), -1.0
            else:
                heard = ' '.join(w['text'] for w in words if t0 - 0.01 <= w['start'] and w['end'] <= t1 + 0.01)
            t0, t1 = (t0 or 0.0), (t1 or whole)
            prev = max([w['end'] for w in words if w['end'] <= t0 + 0.01] + [0.0])
            nxt = min([w['start'] for w in words if w['start'] >= t1 - 0.01] + [whole + 1])
            a = max(0.0, t0 - 0.08, prev + 0.08 if prev else 0.0)  # never keep a neighbour word (or the spoken tag)
            b = min(whole, t1 + 0.30, nxt - 0.03)
            cut = P('vo', f'{sid}_layer{len(layers) + 1}.wav')
            to_wav(src, cut, a, b, gain_to=-17)
            layers.append(cut)
            out.append(dict(shot=sid, vox=vox, voice=vname, take=os.path.basename(src), history_text=(it.get('text') or '')[:80],
                            cut_s=f'{a:.2f}-{b:.2f}', heard=heard, similarity=('latin-STT, ear check' if sim < 0 else f'{sim:.2f}'), stt_model=d.get('_model', '')))
            pend.append(dict(FILE=cut, TOOL=CUT, ENDPOINT='/v1/history/{id}/audio',
                     MODEL='eleven_multilingual_v2', VOICE_ID='(local)', VOICE_NAME=it.get('voice_name', '').strip(),
                     ASSET=f'{vox} {sid}', TEXT_OR_PROMPT=ref, SETTINGS=f'cut {a:.2f}-{b:.2f} s; STT sim {sim:.2f}',
                     REQUEST_ID=it.get('request_id', ''), HISTORY_ITEM_ID=it['history_item_id']))
        if len(layers) > 1:  # sky chorus: stretch every layer to the median length so the voices land in unison
            lens = sorted(dur(l) for l in layers)
            med = lens[len(lens) // 2]
            for l in layers:
                k = dur(l) / med
                if abs(k - 1) > 0.02:
                    sh(['ffmpeg', '-y', '-loglevel', 'error', '-i', l, '-af', f'atempo={min(2, max(0.5, k)):.4f}', l + '.s.wav'])
                    os.replace(l + '.s.wav', l)
            sh(['ffmpeg', '-y', '-loglevel', 'error'] + sum([['-i', l] for l in layers], []) +
               ['-filter_complex', f'amix=inputs={len(layers)}:normalize=1:duration=longest,volume=0dB', P('vo', f'{sid}_tts_mix.wav')])
            to_wav(P('vo', f'{sid}_tts_mix.wav'), P('vo', f'{sid}_tts.wav'), gain_to=-17)
            os.remove(P('vo', f'{sid}_tts_mix.wav'))
        elif layers:
            os.replace(layers[0], P('vo', f'{sid}_tts.wav'))
            pend[0]['FILE'] = P('vo', f'{sid}_tts.wav')
        for row in pend:  # ledger rows point at the files as they finally are
            f = row['FILE']
            row.update(FILE=os.path.relpath(f, OUT), SHA256=hashlib.sha256(open(f, 'rb').read()).hexdigest(),
                       BYTES=os.path.getsize(f), CREATED_UTC=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()))
            log(row)
    print('report:', report('fetch_report.csv', out))
    for r in out:
        print(r['shot'], r['voice'], r['similarity'], r['cut_s'], '|', r['heard'])


# ---------- sts: Captain's clip -> locked voice ----------
def clip_for(sid):
    for ext in ('mp4', 'mov', 'webm', 'mkv', 'wav', 'mp3', 'm4a'):
        p = P('clips', f'{sid}.{ext}')
        if os.path.exists(p):
            return p


def cmd_regen(ids):
    """New untagged Multilingual v2 take for a line (v2 reads [tags] aloud). Logged in OUT/ledger.csv."""
    cast = EL.load_cast()
    acct = EL.plan()
    for sid in ids:
        vox = LINES[sid][0]
        text = line_text(sid)
        for n, vid in enumerate(cast[vox]['VOICE_ID'].split('+')):
            data, h = EL.call(f'/v1/text-to-speech/{vid}?output_format=mp3_44100_192',
                              {'text': text, 'model_id': 'eleven_multilingual_v2',
                               'voice_settings': {'stability': 0.5, 'similarity_boost': 0.85, 'style': 0.25, 'use_speaker_boost': True}})
            f = P('cache', f'regen_{sid}_{n}.mp3')
            open(f, 'wb').write(data)
            log(dict(FILE=os.path.relpath(f, OUT), SHA256=hashlib.sha256(data).hexdigest(), BYTES=len(data),
                     CREATED_UTC=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), TOOL='ElevenLabs Text to Speech',
                     ENDPOINT='/v1/text-to-speech', MODEL='eleven_multilingual_v2', VOICE_ID='(local)',
                     VOICE_NAME=cast[vox]['LIBRARY_NAME'], ACCOUNT_PLAN=acct, ASSET=f'{vox} {sid} (untagged)', TEXT_OR_PROMPT=text,
                     REQUEST_ID=h.get('request-id', ''), HISTORY_ITEM_ID=h.get('history-item-id', ''),
                     CHARACTER_COST=h.get('character-cost', '')))
            print(sid, 'new take', h.get('history-item-id', '')[:6], 'chars', h.get('character-cost'))
    if os.path.exists(P('cache', 'history.json')):
        os.remove(P('cache', 'history.json'))
    for sid in ids:  # the new take must win in fetch
        for f in os.listdir(P('vo_src')):
            if f.startswith(sid + '_'):
                os.remove(P('vo_src', f))


def cmd_sts(ids):
    on = [r['shot'] for r in shots() if r['kind'] == 'ON']
    ids = ids or on
    os.makedirs(P('sts'), exist_ok=True)
    out = []
    for sid in ids:
        clip = clip_for(sid)
        if not clip:
            print(sid, 'no clip in', P('clips'))
            continue
        vox = LINES[sid][0]
        raw = P('sts', f'{sid}_raw.wav')
        sh(['ffmpeg', '-y', '-loglevel', 'error', '-i', clip, '-vn', '-ac', '1', '-ar', '44100', raw])
        iso = P('sts', f'{sid}_iso.mp3')  # 1. Voice Isolator: strip Vids' music / ambience before the voice changer
        data, h = post_form('/v1/audio-isolation', {}, 'audio', raw)
        open(iso, 'wb').write(data)
        log(dict(FILE=os.path.relpath(iso, OUT), SHA256=hashlib.sha256(data).hexdigest(), BYTES=len(data),
                 CREATED_UTC=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), TOOL='ElevenLabs Voice Isolator',
                 ENDPOINT='/v1/audio-isolation', ASSET=f'{sid} clip audio',
                 TEXT_OR_PROMPT=f'source {os.path.basename(clip)} sha256 {hashlib.sha256(open(clip, "rb").read()).hexdigest()}',
                 REQUEST_ID=h.get('request-id', '')))
        # 2. Voice Changer through the project tool (writes its own ledger row in OUT/sts/ledger.csv)
        r = subprocess.run([sys.executable, os.path.join(PROD, 'tools', 'el_generate.py'), 'sts', P('sts'), vox, iso],
                           capture_output=True, text=True)
        if r.returncode:
            print(sid, 'STS failed:', r.stderr[-400:] or r.stdout[-400:])
            continue
        sts = P('sts', f'{sid}_iso_{vox}_sts.mp3')
        # 3. speech-to-text check of what the locked voice now says
        ref = line_text(sid)
        d = stt(sts)
        t0, t1, sim, heard = align(d, ref)
        dclip = stt(raw) if os.path.getsize(raw) else {}
        _, _, sim_clip, heard_clip = align(dclip, ref)
        wav = P('vo', f'{sid}_sts.wav')
        os.makedirs(P('vo'), exist_ok=True)
        to_wav(sts, wav, gain_to=-17)  # keep full length: it stays in sync with the picture
        diff = word_diff(heard, ref)
        verdict = 'OK' if not diff else ('CHECK (ear)' if sim >= 0.80 else 'SPLICE TTS')
        out.append(dict(shot=sid, vox=vox, clip=os.path.basename(clip), speech_s=f'{t0}-{t1}', sim_sts=f'{sim:.2f}',
                        heard_sts=heard, sim_clip=f'{sim_clip:.2f}', heard_clip=heard_clip, word_diff='; '.join(diff), verdict=verdict))
        print(sid, verdict, f'{sim:.2f}', '|', heard, '|', '; '.join(diff))
    if out:
        print('report:', report('sts_report.csv', out))


def cmd_check(path, sid):
    d = stt(path)
    print(align(d, line_text(sid)), d.get('_model'))


# ---------- build ----------
def edits():
    p = P('edit.csv')
    return {r['shot']: r for r in csv.DictReader(open(p, encoding='utf-8'))} if os.path.exists(p) else {}


def render_cards(rows, disclaimer):
    """GFX cards and placeholder slates via Chromium (correct Devanagari shaping)."""
    os.makedirs(P('cache', 'cards'), exist_ok=True)
    need = []
    disc = open(os.path.join(PROD, 'Legal', 'DISCLAIMERS.md'), encoding='utf-8').read()
    sec = disc.split('## 1.')[1].split('## 2.')[0]
    hi = [l[2:].strip() for l in sec.split('**English**')[0].splitlines() if l.startswith('>')]
    en = [l[2:].strip() for l in sec.split('**English**')[1].splitlines() if l.startswith('>')]
    css = ('body{margin:0;width:1920px;height:1080px;background:#000;color:#eee;display:flex;flex-direction:column;'
           'align-items:center;justify-content:center;font-family:"Noto Sans Devanagari","Noto Sans",sans-serif;text-align:center}')
    if disclaimer:
        need.append(('T00', f'<style>{css} p{{margin:.35em 8%;line-height:1.5}} .h{{font-size:38px}} .e{{font-size:28px;color:#aaa}}</style>'
                     + ''.join(f'<p class=h>{t}</p>' for t in hi) + '<div style="height:40px"></div>'
                     + ''.join(f'<p class=e>{t}</p>' for t in en)))
    for r in rows:
        if r['t0'] < 0:
            continue
        sid = r['shot']
        if sid == 'T21':
            html = (f'<style>{css} h1{{font-family:"Noto Serif Devanagari";font-size:230px;margin:0;'
                    'background:linear-gradient(#fff3c4,#e0a83a 45%,#8a5a12);-webkit-background-clip:text;color:transparent}</style>'
                    '<h1>महाभारत</h1><p style="color:#776;font-size:24px">placeholder — molten-gold title (TRAILER_BIBLE §6)</p>')
        elif sid == 'T22':
            html = (f'<style>{css}</style><p style="font-size:64px;margin:0;color:#e8d9a8">भाग १ — प्रतिज्ञा और सभा</p>'
                    '<p style="font-size:44px;color:#ccc">जल्द</p><p style="font-size:28px;color:#999">समीक्षित संस्करण (Critical Edition) पर आधारित</p>')
        elif sid == 'T01':
            html = f'<style>{css}</style>'
        else:
            if clip_for(sid) or os.path.exists(P('frames', f'{sid}_start.png')):
                continue
            txt = r['text'] or ''
            html = (f'<style>{css} .id{{font-size:120px;color:#555;font-family:monospace}} .t{{font-size:44px;margin:20px 10%;color:#ccc}}'
                    f' .n{{font-size:24px;color:#666;margin:0 10%}}</style><div class=id>{sid}</div>'
                    f'<div class=t>{r["speaker_hi"] or ""} {("— " + txt) if txt else ""}</div>'
                    f'<div class=n>{r["kind"]} · {r["dur"]:.1f} s · {r["source"]} · clip awaited</div>')
        need.append((sid, html))
    chrome = os.environ.get('CHROME', '/opt/pw-browsers/chromium')
    for sid, html in need:
        f = P('cache', 'cards', f'{sid}.html')
        open(f, 'w', encoding='utf-8').write('<!doctype html><meta charset=utf-8>' + html)
        sh([chrome, '--headless', '--no-sandbox', '--disable-gpu', '--hide-scrollbars', f'--window-size={W},{H}',
            '--force-device-scale-factor=1', f'--screenshot={P("cache", "cards", sid + ".png")}', 'file://' + f])


def seg_video(r, ed, dst):
    """One shot -> exact-length 1080p24 segment (frames counted, so the cut never drifts)."""
    sid, n = r['shot'], round(r['dur'] * FPS)
    clip = clip_for(sid)
    card = P('cache', 'cards', f'{sid}.png')
    frame = P('frames', f'{sid}_start.png')
    vf = f'scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},format=yuv420p,setsar=1'
    if clip and not clip.endswith(('.wav', '.mp3', '.m4a')):
        ss = float(ed.get(sid, {}).get('in_s') or 0)
        cmd = ['-ss', f'{ss:.3f}', '-i', clip, '-vf', vf + ',tpad=stop_mode=clone:stop_duration=10']
    else:
        img = frame if os.path.exists(frame) and not os.path.exists(card) else card
        zoom = f",zoompan=z='min(1+0.0006*on,1.08)':d={n}:s={W}x{H}:fps={FPS}" if img == frame else ''
        cmd = ['-loop', '1', '-framerate', str(FPS), '-i', img, '-vf', vf + zoom]
    sh(['ffmpeg', '-y', '-loglevel', 'error'] + cmd + ['-frames:v', str(n), '-an', '-c:v', 'libx264', '-preset', 'veryfast',
                                                         '-crf', '16', '-r', str(FPS), dst])


def cmd_build(disclaimer):
    rows = [r for r in shots() if r['t0'] >= 0 or disclaimer]
    ed = edits()
    os.makedirs(P('build'), exist_ok=True)
    os.makedirs(P('cache', 'seg'), exist_ok=True)
    total = sum(r['dur'] for r in rows if r['t0'] >= 0)
    assert abs(total - 60.0) < 1e-6, f'teaser shots add to {total} s, not 60'
    pre = 5.0 if disclaimer else 0.0
    render_cards(rows, disclaimer)
    segs = []
    for r in rows:
        if r['shot'] == 'T00':
            r = dict(r, dur=5.0)
        dst = P('cache', 'seg', f"{r['shot']}.mp4")
        seg_video(r, ed, dst)
        segs.append(dst)
    lst = P('cache', 'seg', 'list.txt')
    open(lst, 'w').write(''.join(f"file '{s}'\n" for s in segs))
    vid = P('cache', 'video.mp4')
    sh(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', vid])

    # ---- audio: VO bus, SFX/ambience bus, music bus ----
    inputs, vo_f, fx_f, notes = [], [], [], []
    length = 60.0 + pre

    def add(path):
        inputs.append(path)
        return len(inputs) - 1

    by = {r['shot']: r for r in rows}
    for sid in LINES:
        r = by.get(sid)
        if not r:
            continue
        want = ed.get(sid, {}).get('vo') or ('sts' if r['kind'] == 'ON' else 'tts')
        f = P('vo', f'{sid}_{want}.wav')
        if want == 'sts' and not os.path.exists(f):
            f, want = P('vo', f'{sid}_tts.wav'), 'tts (temp: no STS yet)'
        if want == 'none' or not os.path.exists(f):
            notes.append(f'{sid}: no VO file ({want})')
            continue
        t = r['t0'] + pre
        if want == 'sts':  # the STS file is the clip's audio track: it starts at the clip's in-point
            t -= float(ed.get(sid, {}).get('in_s') or 0)
        k = add(f)
        d = dur(f)
        slot_end = r['t0'] + r['dur'] if sid not in ('T02',) else 11.0
        if r['t0'] + d > slot_end + 0.6 and want.startswith('tts'):
            notes.append(f'{sid}: VO {d:.1f} s runs {r["t0"] + d - slot_end:.1f} s past its shot')
        vo_f.append(f'[{k}:a]aresample=48000,adelay={max(0, t) * 1000:.0f}:all=1[v{k}]')
    for t, sfx, g, ln, kind in SFX:
        f = P('sfx', f'{sfx}.mp3')
        if not os.path.exists(f):
            notes.append(f'missing SFX {sfx}')
            continue
        k = add(f)
        i, _ = loud(f)
        target = -30 if kind == 'amb' else -22
        cut = f',atrim=0:{ln},afade=t=out:st={max(0, ln - 0.4)}:d=0.4' if ln else ''
        fx_f.append(f'[{k}:a]aresample=48000,aformat=channel_layouts=stereo{cut},volume={target - i + g:.2f}dB,'
                    f'adelay={(t + pre) * 1000:.0f}:all=1[f{k}]')
    mus = P('music', 'M01_teaser.wav')
    graph = []
    if vo_f:
        graph += vo_f + [''.join(f'[v{x.split("[v")[1].split("]")[0]}]' for x in vo_f) +
                         f'amix=inputs={len(vo_f)}:normalize=0:duration=longest,aformat=channel_layouts=stereo,'
                         f'apad=whole_dur={length},asplit=2[vo][key]']
    else:
        graph += [f'anullsrc=r=48000:cl=stereo,atrim=0:{length}[vo]', f'anullsrc=r=48000:cl=stereo,atrim=0:{length}[key]']
    if fx_f:
        graph += fx_f + [''.join(f'[f{x.split("[f")[1].split("]")[0]}]' for x in fx_f) +
                         f'amix=inputs={len(fx_f)}:normalize=0:duration=longest,apad=whole_dur={length}[fx]']
    else:
        graph += [f'anullsrc=r=48000:cl=stereo,atrim=0:{length}[fx]']
    if os.path.exists(mus):
        k = add(mus)
        i, _ = loud(mus)
        graph += [f'[{k}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:60,volume={-25 - i:.2f}dB,'
                  f'adelay={pre * 1000:.0f}:all=1,apad=whole_dur={length}[mraw]',
                  '[mraw][key]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[mus]']
    else:
        notes.append('no music yet (music/M01_teaser.wav)')
        graph += [f'anullsrc=r=48000:cl=stereo,atrim=0:{length}[mus]', '[key]anullsink']
    graph += [f'[vo][fx][mus]amix=inputs=3:normalize=0:duration=first,atrim=0:{length}[pre]']
    premix = P('cache', 'premix.wav')
    sh(['ffmpeg', '-y', '-loglevel', 'error'] + sum([['-i', x] for x in inputs], []) +
       ['-filter_complex', ';'.join(graph), '-map', '[pre]', '-ar', '48000', '-c:a', 'pcm_s24le', premix])
    # master: two-pass loudnorm (linear) to -14 LUFS, then a true-peak limiter at -1 dBTP
    o = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', premix, '-af',
                        'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
    m = json.loads(o[o.rindex('{'):o.rindex('}') + 1])
    master = P('cache', 'master.wav')
    sh(['ffmpeg', '-y', '-loglevel', 'error', '-i', premix, '-af',
        f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
        f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,"
        "aresample=192000,alimiter=limit=0.84:level=false:attack=1:release=50,aresample=48000",
        '-c:a', 'pcm_s24le', master])
    li, tp = loud(master)
    n = 1 + len([f for f in os.listdir(P('build')) if f.startswith('TEASER60_v') and f.endswith('.mp4')])
    name = f"TEASER60_v{n:02d}{'_disclaimer' if disclaimer else ''}.mp4"
    final = P('build', name)
    sh(['ffmpeg', '-y', '-loglevel', 'error', '-i', vid, '-i', master, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
        '-c:a', 'aac', '-b:a', '320k', '-shortest', '-movflags', '+faststart', final])
    sh(['ffmpeg', '-y', '-loglevel', 'error', '-i', master, P('build', name.replace('.mp4', '_mix.wav'))])
    vd = dur(final)
    status = []
    for r in rows:
        sid = r['shot']
        src = 'clip' if clip_for(sid) else ('frame' if os.path.exists(P('frames', f'{sid}_start.png')) else 'slate/GFX')
        status.append(f"| {sid} | {r['start']} | {r['dur']:.1f} | {r['kind']} | {src} |")
    rep = P('build', name.replace('.mp4', '_report.md'))
    open(rep, 'w', encoding='utf-8').write(
        f'# {name}\n\n* (V) duration {vd:.2f} s (teaser 60.0 s{" + 5 s disclaimer" if disclaimer else ""}), {W}x{H} @ {FPS} fps\n'
        f'* (V) master {li:.1f} LUFS integrated, true peak {tp:.1f} dBTP (target -14 / <= -1)\n\n'
        '| shot | start | s | kind | picture |\n|---|---|---|---|---|\n' + '\n'.join(status) +
        '\n\n## Notes\n' + ''.join(f'* {x}\n' for x in notes))
    print(final, f'{vd:.2f}s', f'{li:.1f} LUFS', f'{tp:.1f} dBTP')
    print(open(rep).read())


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a or a[0] not in ('fetch', 'regen', 'sts', 'check', 'build'):
        sys.exit(__doc__)
    os.makedirs(OUT, exist_ok=True)
    if a[0] == 'fetch':
        cmd_fetch()
    elif a[0] == 'regen':
        cmd_regen(a[1:])
    elif a[0] == 'sts':
        cmd_sts(a[1:])
    elif a[0] == 'check':
        cmd_check(a[1], a[2])
    else:
        cmd_build('--disclaimer' in a)
