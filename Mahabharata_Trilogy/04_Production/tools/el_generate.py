#!/usr/bin/env python3
"""ElevenLabs generation with a rights ledger (Python standard library only).

  python3 tools/el_generate.py vo  OUT_DIR [--model eleven_v4] [--lines build/TRL01_vo_pull.csv]
  python3 tools/el_generate.py sfx OUT_DIR SFX_ID [SFX_ID ...]
  python3 tools/el_generate.py sts OUT_DIR VOX_ID CLIP_OR_AUDIO [...]   # Method A: Veo's spoken take -> the character's locked voice

Key: export ELEVENLABS_API_KEY=... (or let a proxy inject the xi-api-key header).
Every file written gets one row in OUT_DIR/ledger.csv: what was asked, which voice / model,
which plan the account was on, ElevenLabs request and history IDs, time (UTC) and SHA-256 of the file.
That ledger is the proof of origin for copyright / platform disputes - keep it with the masters.
"""
import csv, hashlib, json, os, re, subprocess, sys, time, urllib.request, urllib.error
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
API = 'https://api.elevenlabs.io'
KEY = os.environ.get('ELEVENLABS_API_KEY', 'proxy-injected')
LEDGER_COLS = ['FILE', 'SHA256', 'BYTES', 'CREATED_UTC', 'TOOL', 'ENDPOINT', 'MODEL', 'VOICE_ID', 'VOICE_NAME',
               'ACCOUNT_PLAN', 'ASSET', 'TEXT_OR_PROMPT', 'SETTINGS', 'REQUEST_ID', 'HISTORY_ITEM_ID', 'CHARACTER_COST']


def call(path, body=None):
    req = urllib.request.Request(API + path, data=json.dumps(body).encode() if body is not None else None,
                                 headers={'xi-api-key': KEY, 'Content-Type': 'application/json'},
                                 method='POST' if body is not None else 'GET')
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                return r.read(), {k.lower(): v for k, v in r.headers.items()}
        except urllib.error.HTTPError as e:
            msg = e.read()[:300]
            if e.code in (429, 500, 502, 503) and attempt < 3:
                time.sleep(2 ** attempt * 3)
                continue
            raise SystemExit(f'{path}: HTTP {e.code} {msg!r}')


def plan():
    d = json.loads(call('/v1/user/subscription')[0])
    return f"{d.get('tier')} ({d.get('status')}); used {d.get('character_count')}/{d.get('character_limit')}"


def load_cast():
    # names live in the repo; voice IDs only in the private, git-ignored Audio/voice_ids.local.csv (never zipped)
    cast = {r['VOX']: r for r in csv.DictReader(open(os.path.join(ROOT, 'Audio', 'VOICE_CASTING_LIBRARY.csv'), encoding='utf-8'))}
    loc = os.path.join(ROOT, 'Audio', 'voice_ids.local.csv')
    if not os.path.exists(loc):
        return cast_from_history(cast)
    for r in csv.DictReader(open(loc, encoding='utf-8')):
        if r['VOX'] in cast:
            cast[r['VOX']]['VOICE_ID'] = r['VOICE_ID']
    return cast


def cast_from_history(cast):
    """No local ID file (fresh machine): take each VOX's voice from the ElevenLabs history item its ledger row
    points to - the voice that line was actually generated with. Held in memory only, never written to disk."""
    seen = {}
    for r in csv.DictReader(open(os.path.join(ROOT, 'Audio', 'ledgers', 'TRL01_vo_ledger.csv'), encoding='utf-8')):
        vox, hid = r['ASSET'].split()[0], r['HISTORY_ITEM_ID']
        if vox in cast and hid and '_layer' not in r['FILE'] and 'amix' not in r['TOOL']:
            seen.setdefault(vox, hid)
        elif vox in cast and hid and '_layer' in r['FILE']:
            seen.setdefault(vox + '#layers', []).append(hid)
    for vox, c in cast.items():
        hids = seen.get(vox + '#layers') or ([seen[vox]] if vox in seen else [])
        vids = []
        for hid in hids:
            h = json.loads(call(f'/v1/history/{hid}')[0])
            vid = h.get('voice_id') or ((h.get('dialogue') or [{}])[0].get('voice_id'))
            if vid:
                vids.append(vid)
        if vids:
            c['VOICE_ID'] = '+'.join(vids)
    missing = [v for v, c in cast.items() if not c.get('VOICE_ID')]
    if missing:
        print('no voice for (no ledger history):', ' '.join(missing), file=sys.stderr)
    return cast


def ledger(out, row):
    path = os.path.join(out, 'ledger.csv')
    new = not os.path.exists(path)
    with open(path, 'a', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, LEDGER_COLS)
        if new:
            w.writeheader()
        w.writerow(row)


def save(out, name, data, meta):
    p = os.path.join(out, name)
    with open(p, 'wb') as f:
        f.write(data)
    meta.update(FILE=name, SHA256=hashlib.sha256(data).hexdigest(), BYTES=len(data),
                CREATED_UTC=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'))
    ledger(out, meta)
    return p


def cmd_vo(out, model, lines_csv):
    cast = load_cast()
    vo = {(r['SCENE'], r['LINE']): r for r in csv.DictReader(open(os.path.join(ROOT, 'build', 'vo_all.csv'), encoding='utf-8'))}
    want, seen = [], set()
    for r in csv.DictReader(open(os.path.join(ROOT, lines_csv), encoding='utf-8')):
        k = (r['FILM_SCENE'], r['FILM_LINE'])
        if k not in seen:
            seen.add(k)
            want.append(k)
    acct = plan()
    settings = {'stability': 0.5, 'similarity_boost': 0.85, 'style': 0.25, 'use_speaker_boost': True}
    for k in want:
        ln = vo[k]
        c = cast.get(ln['VOX'])
        if not c:
            print('no casting for', ln['VOX'], k)
            continue
        # [audio tags] work only on v3 / v4; Multilingual v2 reads them aloud ("Whispers slowly..."), so drop them there
        text = (ln['TAGS'] + ' ' + ln['TEXT']).strip() if re.match(r'eleven_v[34]', model) else ln['TEXT'].strip()
        ids = c['VOICE_ID'].split('+')
        layers = []
        for i, vid in enumerate(ids):
            name = f"{k[0]}_{k[1]}_{ln['VOX']}" + (f"_layer{i+1}" if len(ids) > 1 else '') + f"_{model}.mp3"
            if os.path.exists(os.path.join(out, name)):
                layers.append(os.path.join(out, name))
                continue
            data, h = call(f'/v1/text-to-speech/{vid}?output_format=mp3_44100_192',
                           {'text': text, 'model_id': model, 'voice_settings': settings})
            layers.append(save(out, name, data, dict(
                TOOL='ElevenLabs Text to Speech', ENDPOINT='/v1/text-to-speech', MODEL=model, VOICE_ID='(local)',
                VOICE_NAME=c['LIBRARY_NAME'], ACCOUNT_PLAN=acct, ASSET=f"{ln['VOX']} {k[0]} {k[1]}",
                TEXT_OR_PROMPT=text, SETTINGS=json.dumps(settings), REQUEST_ID=h.get('request-id', ''),
                HISTORY_ITEM_ID=h.get('history-item-id', ''), CHARACTER_COST=h.get('character-cost', ''))))
            print('ok', name)
        if len(layers) > 1:   # sky chorus: the layers in unison, mixed down
            mix = f"{k[0]}_{k[1]}_{ln['VOX']}_{model}.mp3"
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error'] + sum([['-i', l] for l in layers], [])
                           + ['-filter_complex', f'amix=inputs={len(layers)}:normalize=1', os.path.join(out, mix)], check=True)
            data = open(os.path.join(out, mix), 'rb').read()
            os.remove(os.path.join(out, mix))
            save(out, mix, data, dict(TOOL='ffmpeg amix (own edit)', ENDPOINT='—', MODEL=model, VOICE_ID='(local)',
                                      VOICE_NAME=c['LIBRARY_NAME'], ACCOUNT_PLAN=acct, ASSET=f"{ln['VOX']} {k[0]} {k[1]}",
                                      TEXT_OR_PROMPT=text, SETTINGS='layers: ' + ' '.join(os.path.basename(l) for l in layers),
                                      REQUEST_ID='', HISTORY_ITEM_ID='', CHARACTER_COST='0'))


def cmd_sfx(out, ids):
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    import mbx
    _, sfx, _ = mbx.load_audio()
    acct = plan()
    for sid in ids:
        s = sfx[sid]
        m = re.match(r'(\d+)\s*s', s['len'])
        dur = min(30, int(m.group(1))) if m else None
        body = {'text': s['prompt'], 'prompt_influence': 0.5}
        if dur:
            body['duration_seconds'] = dur
        if 'LOOP' in s['len']:
            body['loop'] = True
        name = f'{sid}.mp3'
        if os.path.exists(os.path.join(out, name)):
            continue
        data, h = call('/v1/sound-generation?output_format=mp3_44100_192', body)
        save(out, name, data, dict(TOOL='ElevenLabs Sound Effects', ENDPOINT='/v1/sound-generation', MODEL='sound-effects',
                                   VOICE_ID='', VOICE_NAME='', ACCOUNT_PLAN=acct, ASSET=sid, TEXT_OR_PROMPT=s['prompt'],
                                   SETTINGS=json.dumps(body | {'text': '…'}), REQUEST_ID=h.get('request-id', ''),
                                   HISTORY_ITEM_ID=h.get('history-item-id', ''), CHARACTER_COST=h.get('character-cost', '')))
        print('ok', name)


def cmd_sts(out, vox_id, files):
    cast = load_cast()
    c = cast[vox_id]
    vid = c['VOICE_ID'].split('+')[0]
    acct = plan()
    for src in files:
        base = os.path.splitext(os.path.basename(src))[0]
        wav = os.path.join(out, base + '_src.wav')
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-vn', '-ac', '1', '-ar', '44100', wav], check=True)
        audio = open(wav, 'rb').read()
        os.remove(wav)
        b = '----mbx' + hashlib.md5(audio).hexdigest()
        body = (f'--{b}\r\nContent-Disposition: form-data; name="model_id"\r\n\r\neleven_multilingual_sts_v2\r\n'
                f'--{b}\r\nContent-Disposition: form-data; name="audio"; filename="{base}.wav"\r\n'
                f'Content-Type: audio/wav\r\n\r\n').encode() + audio + f'\r\n--{b}--\r\n'.encode()
        req = urllib.request.Request(f'{API}/v1/speech-to-speech/{vid}?output_format=mp3_44100_192', data=body, method='POST',
                                     headers={'xi-api-key': KEY, 'Content-Type': f'multipart/form-data; boundary={b}'})
        with urllib.request.urlopen(req, timeout=300) as r:
            data, h = r.read(), {k.lower(): v for k, v in r.headers.items()}
        save(out, f'{base}_{vox_id}_sts.mp3', data, dict(
            TOOL='ElevenLabs Voice Changer (speech to speech)', ENDPOINT='/v1/speech-to-speech',
            MODEL='eleven_multilingual_sts_v2', VOICE_ID='(local)', VOICE_NAME=c['LIBRARY_NAME'], ACCOUNT_PLAN=acct,
            ASSET=f'{vox_id} {base}', TEXT_OR_PROMPT=f'source: {os.path.basename(src)} sha256 {hashlib.sha256(audio).hexdigest()}',
            SETTINGS='{}', REQUEST_ID=h.get('request-id', ''), HISTORY_ITEM_ID=h.get('history-item-id', ''),
            CHARACTER_COST=h.get('character-cost', '')))
        print('ok', base)


if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) < 2 or a[0] not in ('vo', 'sfx', 'sts'):
        sys.exit(__doc__)
    out = os.path.abspath(a[1])
    os.makedirs(out, exist_ok=True)
    if a[0] == 'vo':
        model = a[a.index('--model') + 1] if '--model' in a else 'eleven_v4'
        lines = a[a.index('--lines') + 1] if '--lines' in a else 'build/TRL01_vo_pull.csv'
        cmd_vo(out, model, lines)
    elif a[0] == 'sfx':
        cmd_sfx(out, a[2:])
    else:
        cmd_sts(out, a[2], a[3:])
