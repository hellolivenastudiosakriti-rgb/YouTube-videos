#!/usr/bin/env python3
"""build_edit.py: build an animatic, draft or final of any Handoff-1 edit straight from the kit's CSV files.
id: HT1-TOOL-BUILD · version: 1.7 · date: 2026-12-07 · status: READY

Needs Python 3.9+, ffmpeg and ffprobe on PATH, and Chrome or Edge (Devanagari cards are typeset by headless Chrome).
No network, no keys. It only reads the kit and the media folder and writes the output file and a report.

  python build_edit.py TEASER  --kit <HANDOFF1 folder> --media <media folder> --mode animatic
  python build_edit.py TRAILER --mode draft
  python build_edit.py TZ_V45  --vertical --subs hi --mode final
  python build_edit.py TR_06   --selftest            (synthetic media: proves ffmpeg + Chrome work; 1-3 min)
  python build_edit.py TEASER  --mode final --rotate  (also writes the master turned 90° clockwise: Instagram full screen)
  python build_edit.py TZ_RQ   --mode draft           (reels are 9:16 by themselves; *V shots are native 9:16 twins)
  python build_edit.py TEASER  --mode draft --finish film --preset slow   (v1.5: the Brain's audio pack is found by itself)

Edits: TEASER TRAILER TZ_60 TZ_30 TZ_15 TZ_V45 TR_60 TR_30 TR_15 TR_06, the reels TZ_RQ TZ_RK TR_RW and the scene teasers TZ_PUKAR TZ_PRASHN
Craft v2 columns: transition = the join INTO a row: cut | flash (white frames) | whip (horizontal blur, 4 frames each side)
       | wipe (0.33 s blend; the clip before ends filled with dust, a pillar or a body) | dissolve (0.6 s blend, MB2);
       speed 1.3 or a ramp 1.0>2.2 (frames are dropped, never invented); take=cont continues the take after a cutaway;
       lcut = seconds the ON voice runs on under the next rows; over = a card typeset over the picture.
Modes: animatic = frames (stills) where clips are missing, else slates; Hindi subtitles burned in (S6 gate; never published)
       draft    = clips where present; v1.5: where a clip is missing, its frame with the shot's camera move (--fill), so the
                  whole edit plays; ON rows without an STS file: native clip audio, else the temp TTS of the line (--on-voice)
       final    = every clip, voice, sound and cue must exist, otherwise it stops and lists what is missing
Media folder, everything named by id (BUILD_SPEC.md §2):
  picks.csv           optional: shot,file,in_s[,edit,item]   (chosen take and in-point; edit/item rows override)
  voice/levels.csv    optional: shot,db   (v1.9: dB trim of one ON take against the voice level)
  clips/<shot>.mp4    chosen take when picks.csv has no row     frames/<frame_id or shot>.png|jpg  (animatic)
  voice/<line>.wav    OFF and WALLA lines (picked TTS take)     voice/<shot>.wav  ON shots: STS of the chosen take, full length
  voice_temp/<line>.mp3  temp TTS of any line (el_capped.py tts --temp): read by the animatic only, never by draft or final
  stt/<shot>.json     optional STT words (ElevenLabs or Whisper JSON): sets ON in-points automatically
  sfx/<id>.wav|mp3    sounds and ambience beds                  music/<cue>.wav|mp3  music cues
  plate/TT-GFX-01.mp4 optional ember plate (else the clip of TT-GFX-01)
Audio pack (v1.5, --pack, default <kit>/../PACK): the Brain's picked voices, temp voices, sounds, music cut to the picture and the
  plate, in the same folders. A file in the media folder always wins over the pack. PACK/README.md says what is in it.
Camera FX (v1.5, --shake): a short decaying shake on the hits (sub hits, the fist on the chest, the title hits, the bow),
  a slow rumble under the sub swell; applied under the letterbox, so the bars never move.
Sung title (v1.6, B68): a title row may carry SFX_TITLE_HITS_CHANT (four hits on the syllables of VOX_TITLE) instead of
  SFX_TITLE_HITS; the letters follow that row's own hits, and र and त appear together on the last one.
v1.7 (B70): a title row's sound may start after the row start (a beat of silence before the sung title); the letters
  follow the sound, not the row.
  The two scene teasers of the dice hall, TZ_PUKAR and TZ_PRASHN, are cut-downs like the others.
"""
import argparse, csv, glob, hashlib, io, json, math, os, re, shutil, struct, subprocess, sys, tempfile, wave
from pathlib import Path

FPS = 24
LEVELS = {'voice': -17.0, 'amb': -30.0, 'music': -25.0, 'walla': -30.0}
# v1.9 (B84): a near-silent room tone (AMB_CHAMBER is -51 LUFS) lifted 21 dB to the bed level turns into a low hum
# under a silent face; a bed is lifted at most 12 dB
AMB_LIFT_MAX = 12.0
EDITS = ['TEASER', 'TRAILER', 'TZ_60', 'TZ_30', 'TZ_15', 'TZ_V45', 'TR_60', 'TR_30', 'TR_15', 'TR_06', 'TZ_RQ', 'TZ_RK', 'TR_RW', 'TZ_PUKAR', 'TZ_PRASHN']
JOIN_FRAMES = {'wipe': 8, 'dissolve': 14}   # blends: half of the frames come from each side (handles)
FLASH_IN, FLASH_OUT = 6, 2                   # frames from white after a flash join / to white before it
WHIP = [110, 60, 30, 12]                     # horizontal blur in px (at 1920 wide) on the 4 frames nearest a whip join
AUDIO_EXT = ('.wav', '.mp3', '.m4a', '.flac')
TITLE_AKSHARAS = ['म', 'हा', 'भा', 'र', 'त']
# v1.5 camera shake per sound: (shape, amplitude as a share of the frame width, decay s, frequency Hz, delay s after the sound starts)
SHAKE = {'SFX_SUB_HIT': ('hit', 0.0110, 0.22, 11.0, 0.0), 'SFX_CHEST_HIT': ('hit', 0.0090, 0.18, 12.0, 0.0),
         'SFX_BOW_DROP': ('hit', 0.0030, 0.15, 13.0, 0.0), 'SFX_BOW_TWANG': ('hit', 0.0035, 0.12, 15.0, 0.0),
         'SFX_DICE': ('hit', 0.0015, 0.10, 16.0, 0.35), 'SFX_SUB_SWELL': ('rumble', 0.0030, 1.10, 7.0, 0.6)}
TITLE_SHAKE = [0.0040, 0.0050, 0.0060, 0.0070, 0.0110]   # one per akshara, the fifth the biggest
TITLE_N = {'SFX_TITLE_HITS': 5, 'SFX_TITLE_HITS_CHANT': 4}   # v1.6: hits in each title sound; fewer hits than letters: the last letters share the last hit
TITLE_DEFAULT = {'SFX_TITLE_HITS': [0.0, 0.45, 0.9, 1.35, 1.8], 'SFX_TITLE_HITS_CHANT': [0.1, 1.05, 2.0, 2.75]}
# v1.5 camera move on a frame that stands in for a missing clip: (zoom at start, zoom at end, x drift, y drift), drift -1..1 of the margin
MOVES = {'MV_STATIC': (1.02, 1.045, 0, 0), 'MV_CREEP': (1.0, 1.05, 0, 0), 'MV_PUSH_IN': (1.0, 1.10, 0, 0), 'MV_PULL_OUT': (1.10, 1.0, 0, 0),
         'MV_CRANE_OUT': (1.10, 1.0, 0, 0.4), 'MV_TRACK_REV': (1.08, 1.0, 0, 0), 'MV_PAN': (1.08, 1.08, 1, 0), 'MV_TRACK_SIDE': (1.08, 1.08, 1, 0),
         'MV_ARC': (1.06, 1.09, 0.8, 0), 'MV_TILT_UP': (1.08, 1.08, 0, -1), 'MV_CRANE_UP': (1.08, 1.10, 0, -1), 'MV_PED_UP': (1.08, 1.08, 0, -1),
         'MV_TILT_DOWN': (1.08, 1.08, 0, 1), 'MV_CRANE_DOWN': (1.08, 1.10, 0, 1), 'MV_AERIAL': (1.0, 1.08, 0.3, 0), 'MV_OVERHEAD_DIVE': (1.0, 1.15, 0, 0),
         'MV_FPV': (1.0, 1.15, 0, 0), 'MV_SPIRAL': (1.0, 1.08, 0.3, 0), 'MV_DRIFT': (1.05, 1.06, 0.6, 0), 'MV_HAND_SUBTLE': (1.02, 1.05, 0.2, 0),
         'MV_HAND_KINETIC': (1.04, 1.08, 0.5, 0)}
WARN = []


# ------------------------------------------------------------------ small helpers
def read_csv(path):
    with open(path, encoding='utf-8-sig') as f:
        text = f.read()
    if text.startswith('#'):
        text = text.split('\n', 1)[1]
    return list(csv.DictReader(io.StringIO(text)))


def tc(x):
    x = (x or '').strip()
    if not x or x == '-':
        return 0.0
    if ':' in x:
        m, s = x.split(':')
        return int(m) * 60 + float(s)
    return float(x)


def parse_speed(v):
    v = str(v or '1').strip()
    a, b = v.split('>', 1) if '>' in v else (v, v)
    return float(a), float(b)


def num(v, d=0.0):
    try:
        return float(v)
    except (TypeError, ValueError):
        return d


def row(r, kind, vx):
    s0, s1 = parse_speed(r.get('speed'))
    return dict(item=r['item'], src=r['src'], kind=kind, start=tc(r['start']), dur=float(r['dur']), s0=s0, s1=s1,
                trans=(r.get('transition') or 'cut'), take=(r.get('take') or 'new'), lcut=num(r.get('lcut')), over=(r.get('over') or '-'),
                rule=r.get('cut_rule') or '', lb=r['letterbox'], lines=events(r['lines']), fx=events(r['fx']), vx=vx)


def events(cell):
    out = []
    for tok in (cell or '').split():
        if '@' in tok:
            i, t = tok.split('@')
            out.append((i, tc(t)))
    return out


def run(cmd, cwd=None, quiet=True):
    p = subprocess.run(cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, encoding='utf-8', errors='replace')
    if p.returncode != 0:
        sys.stderr.write('\nCOMMAND FAILED:\n%s\n%s\n' % (' '.join(map(str, cmd)), p.stderr[-3000:]))
        raise SystemExit(2)
    return p.stderr if quiet else p.stdout


_FC = None


def fc_args(graph_file):
    """v1.4: the option that reads a filter graph from a file. FFmpeg 7 and later read any option's value from a file as
    -/<option>; -filter_complex_script is gone in newer builds (the laptop's 9.0.2). Older builds know only the old name.
    If neither works, the graph goes inline (fine below about 30,000 characters on Windows)."""
    global _FC
    if _FC is None:
        probe = Path(tempfile.mkdtemp(prefix='ht1_fc_')) / 'probe.txt'
        probe.write_text('anullsrc=r=48000:cl=mono,atrim=duration=0.05[o]', encoding='utf-8')
        _FC = 'inline'
        for opt in ('-/filter_complex', '-filter_complex_script'):
            r = subprocess.run(['ffmpeg', '-hide_banner', '-v', 'error', opt, str(probe), '-map', '[o]', '-f', 'null', '-'],
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            if r.returncode == 0:
                _FC = opt
                break
    if _FC == 'inline':
        return ['-filter_complex', Path(graph_file).read_text(encoding='utf-8')]
    return [_FC, str(graph_file)]


def probe_dur(path):
    out = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(path)],
                         stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    try:
        return float(out.stdout.strip())
    except ValueError:
        return 0.0


def has_audio(path):
    out = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'a', '-show_entries', 'stream=index', '-of', 'csv=p=0', str(path)],
                         stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    return bool(out.stdout.strip())


def find(folder, stem, exts):
    for e in exts:
        p = Path(folder) / (stem + e)
        if p.exists():
            return p
    return None


def norm_tok(w):
    return re.sub(r'[\s\.,;:!?\'"“”‘’।॥—–…\-\u200c\u200d]', '', w).lower()


# ------------------------------------------------------------------ chrome typesetting
def find_chrome(arg):
    cands = [arg, os.environ.get('CHROME_PATH')]
    if os.name == 'nt':
        for base in (os.environ.get('PROGRAMFILES', r'C:\Program Files'), os.environ.get('PROGRAMFILES(X86)', r'C:\Program Files (x86)'),
                     os.environ.get('LOCALAPPDATA', '')):
            cands += [os.path.join(base, r'Google\Chrome\Application\chrome.exe'), os.path.join(base, r'Microsoft\Edge\Application\msedge.exe')]
    else:
        cands += sorted(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux64/chrome'), reverse=True)
        cands += [shutil.which(x) for x in ('google-chrome', 'google-chrome-stable', 'chromium', 'chromium-browser', 'microsoft-edge')]
        cands += ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome']
    for c in cands:
        if c and os.path.exists(c):
            return c
    raise SystemExit('Chrome or Edge not found: pass --chrome PATH (it typesets the Devanagari cards).')


FONTS = ("@import url('https://fonts.googleapis.com/css2?family=Rozha+One&family=Tiro+Devanagari+Hindi&family=Noto+Sans+Devanagari:wght@400;600&display=block');")


def page(body, css, w, h, bg='transparent'):
    return ('<!doctype html><html><head><meta charset="utf-8"><style>%s html,body{margin:0;width:%dpx;height:%dpx;overflow:hidden;background:%s}'
            '.c{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}%s</style></head>'
            '<body><div class="c">%s</div></body></html>') % (FONTS, w, h, bg, css, body)


class Typesetter:
    def __init__(self, chrome, tmp, w, h):
        self.chrome, self.dir, self.w, self.h = chrome, Path(tmp) / 'type', w, h
        self.dir.mkdir(parents=True, exist_ok=True)
        self.prof = Path(tmp) / 'chrome-profile'

    def png(self, html):
        key = hashlib.sha1(html.encode('utf-8')).hexdigest()[:16]
        out = self.dir / (key + '.png')
        if out.exists():
            return out
        src = self.dir / (key + '.html')
        src.write_text(html, encoding='utf-8')
        cmd = [self.chrome, '--headless=new', '--disable-gpu', '--no-sandbox', '--hide-scrollbars', '--no-first-run', '--mute-audio',
               '--force-device-scale-factor=1', '--window-size=%d,%d' % (self.w, self.h), '--default-background-color=00000000',
               '--virtual-time-budget=6000', '--user-data-dir=%s' % self.prof, '--screenshot=%s' % out, src.resolve().as_uri()]
        env = dict(os.environ)
        if os.name != 'nt' and len(env.get('TMPDIR', '')) > 60:
            env['TMPDIR'] = '/tmp'   # Linux: Chrome's socket path must stay under 108 characters
        subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=120, env=env)
        if not out.exists():
            raise SystemExit('Chrome did not write %s; try --chrome with another browser path.' % out)
        return out

    def sub(self, text, vertical):
        size, bottom = (58, 470) if vertical else (40, 30)
        css = ('.c{justify-content:flex-end;padding-bottom:%dpx;box-sizing:border-box}.s{font:500 %dpx "Noto Sans Devanagari","Nirmala UI","Mangal",sans-serif;'
               'color:#f4f4f4;width:%s;line-height:1.3;text-shadow:0 0 3px #000,0 0 3px #000,0 2px 6px rgba(0,0,0,.9)}') % (bottom, size, '88%' if vertical else '80%')
        return self.png(page('<div class="s">%s</div>' % text.replace('\n', '<br>'), css, self.w, self.h))

    def card(self, cid, text, vertical):
        big = 1.0 if not vertical else 0.8
        if cid == 'DISC':
            hi, en = (text.split('\n\n', 1) + [''])[:2]
            body = '<div class="d hi">%s</div><div class="d en">%s</div>' % (hi.replace('\n', '<br>'), en.replace('\n', '<br>'))
            css = ('.d{color:#f2f2f2;width:78%%;line-height:1.55}.hi{font:400 %dpx "Noto Sans Devanagari","Nirmala UI","Mangal",sans-serif;margin-bottom:34px}'
                   '.en{font:400 %dpx "Noto Sans","Segoe UI",sans-serif;color:#cfcfcf}') % (int(36 * big), int(30 * big))
            return [self.png(page(body, css, self.w, self.h, '#000'))]
        gold = ('background:linear-gradient(180deg,#FFE3A6 0%,#FFB23F 45%,#C9741E 75%,#8A4B12 100%);-webkit-background-clip:text;'
                'background-clip:text;color:transparent;filter:drop-shadow(0 0 18px rgba(255,150,40,.45)) drop-shadow(0 0 2px rgba(255,190,90,.9));')
        if cid == 'TITLE':
            pngs = []
            for k in range(1, len(TITLE_AKSHARAS) + 1):
                # the gradient sits on each akshara: background-clip:text on the parent would paint hidden letters too
                spans = ''.join('<span class="g"%s>%s</span>' % ('' if i < k else ' style="visibility:hidden"', a) for i, a in enumerate(TITLE_AKSHARAS))
                css = ('.t{font:400 %dpx "Rozha One","Tiro Devanagari Hindi","Nirmala UI",serif;letter-spacing:2px;'
                       'filter:drop-shadow(0 0 18px rgba(255,150,40,.45)) drop-shadow(0 0 2px rgba(255,190,90,.9))}.g{%s}') % (int(250 * big), gold.split('filter:')[0])
                pngs.append(self.png(page('<div class="t">%s</div>' % spans, css, self.w, self.h)))
            return pngs
        size = 104 if len(text) < 22 else 80
        if cid in ('CARD-5', 'CARD-R'):
            size = 70
        lines = text.replace('\n', '<br>')
        css = '.t{font:400 %dpx "Tiro Devanagari Hindi","Noto Serif Devanagari","Nirmala UI",serif;%s width:84%%;line-height:1.35}' % (int(size * big), gold)
        extra = ''
        if cid == 'CARD-5':
            extra = '<div class="s">महाभारत के समीक्षित संस्करण (BORI) पर आधारित</div>'
            css += '.s{margin-top:28px;font:400 %dpx "Noto Sans Devanagari","Nirmala UI",sans-serif;color:#c9a36a}' % int(26 * big)
        if cid == 'DISC-S':
            css = '.t{font:400 %dpx "Noto Sans Devanagari","Nirmala UI",sans-serif;color:#eee;width:86%%;line-height:1.5}' % int(40 * big)
            return [self.png(page('<div class="t">%s</div>' % lines, css, self.w, self.h, '#000'))]
        return [self.png(page('<div class="t">%s</div>%s' % (lines, extra), css, self.w, self.h))]

    def over(self, text, vertical):
        css = ('.c{justify-content:flex-end;padding-bottom:%dpx;box-sizing:border-box}.o{font:400 %dpx "Tiro Devanagari Hindi","Noto Serif Devanagari","Nirmala UI",serif;'
               'color:#EBC57A;letter-spacing:4px;text-shadow:0 0 4px #000,0 2px 10px rgba(0,0,0,.9)}') % ((560, 54) if vertical else (190, 46))
        return self.png(page('<div class="o">%s</div>' % text.replace('\n', '<br>'), css, self.w, self.h))

    def slate(self, r, line_text, why):
        css = ('.k{font:600 64px "Noto Sans","Segoe UI",sans-serif;color:#e8e8e8}.i{font:400 34px "Noto Sans",sans-serif;color:#9aa;margin-top:10px}'
               '.l{font:400 40px "Noto Sans Devanagari","Nirmala UI",sans-serif;color:#f5d48a;margin-top:36px;width:80%}'
               '.w{font:600 26px "Noto Sans",sans-serif;color:#ff9b3d;margin-top:30px;letter-spacing:3px}')
        body = '<div class="k">%s</div><div class="i">%s · %.1f s</div><div class="l">%s</div><div class="w">%s</div>' % (
            r['src'], r['item'], r['dur'], line_text or '', why)
        return self.png(page(body, css, self.w, self.h, '#161616'))


# ------------------------------------------------------------------ kit loading
class Kit:
    def __init__(self, root):
        self.root = Path(root)
        self.lines = {r['id']: r for r in read_csv(self.root / 'lines.csv')}
        self.cards = {r['id']: r for r in read_csv(self.root / 'cards.csv')}
        self.shots, self.sounds = {}, {}
        for p in sorted(self.root.glob('SEQ_*/shots.csv')):
            for r in read_csv(p):
                self.shots[r['shot']] = r
        self.sounds = {r['id']: r for r in read_csv(self.root / 'sounds.csv')}
        dp = self.root / 'DUBS' / 'dub_script.csv'
        self.dubs = {r['id']: r for r in read_csv(dp)} if dp.exists() else {}
        gp = self.root / 'CINEMA_CRAFT' / 'grades.csv'
        g = read_csv(gp) if gp.exists() else []
        self.grades = {r['grade']: ('' if r['ffmpeg_vf'] == '-' else r['ffmpeg_vf']) for r in g}
        self.finish = g[0]['finish'] if g else 'noise=c0s=6:c0f=t,vignette=angle=PI/5'

    def kept(self, lid):
        # Sanskrit lines stay Sanskrit in every dub (U5): the Hindi master audio is reused
        return (self.dubs.get(lid, {}).get('en', '') or '').startswith('[Sanskrit kept')

    def plan(self, edit):
        if edit in ('TEASER', 'TRAILER'):
            rows = read_csv(self.root / ('EDIT_%s' % edit) / 'edit_plan.csv')
            plan = [row(r, r['kind'], 0.5) for r in rows]
            cues = []
            for c in read_csv(self.root / ('EDIT_%s' % edit) / 'music.csv'):
                hard = bool(re.search(r'hard stop|stops dead', c['notes'], re.I))
                cues.append(dict(id=c['cue'], t_in=tc(c['t_in']), t_out=tc(c['t_out']), src_in=0.0, fi=2.0, fo=0.05 if hard else 2.5))
            return plan, cues
        rows = [r for r in read_csv(self.root / 'CUTDOWNS' / 'cutdowns.csv') if r['cut'] == edit]
        if not rows:
            raise SystemExit('No rows for %s in CUTDOWNS/cutdowns.csv' % edit)
        plan = []
        for r in rows:
            kind = 'shot' if r['src'] in self.shots else ('black' if r['src'] == 'BLACK' else 'card')
            plan.append(row(r, kind, float(r.get('v_crop_x') or 0.5)))
        main_plan, main_cues = self.plan('TEASER' if edit.startswith('TZ') else 'TRAILER')
        return plan, conform(plan, main_plan, main_cues)

    def vertical(self, edit):
        if edit in ('TEASER', 'TRAILER'):
            return False
        return any((r.get('vertical') or '').lower() == 'yes' for r in read_csv(self.root / 'CUTDOWNS' / 'cutdowns.csv') if r['cut'] == edit)


def conform(plan, main_plan, main_cues):
    """Cut-down music: each row borrows the music that plays under the same item in the main edit (draft music edit)."""
    by = {r['item']: r for r in main_plan}
    pieces = []
    for r in plan:
        m = by.get(r['item'])
        if not m:
            continue
        ms, me = m['start'], m['start'] + r['dur']
        for c in main_cues:
            a, b = max(ms, c['t_in']), min(me, c['t_out'])
            if b - a > 0.05:
                src_in = c['src_in'] + a - c['t_in']
                at_end = abs(b - c['t_out']) < 0.05
                pieces.append(dict(id=c['id'], t_in=r['start'] + a - ms, t_out=r['start'] + b - ms, src_in=src_in,
                                   fi=2.0 if src_in < 0.01 else 0.15, fo=(c['fo'] if at_end else 0.3)))
    merged = []
    for p in pieces:
        q = merged[-1] if merged else None
        if q and q['id'] == p['id'] and abs(q['t_out'] - p['t_in']) < 0.02 and abs(q['src_in'] + q['t_out'] - q['t_in'] - p['src_in']) < 0.02:
            q['t_out'], q['fo'] = p['t_out'], p['fo']
        else:
            merged.append(dict(p))
    return merged


# ------------------------------------------------------------------ media
class Media:
    def __init__(self, root, edit, pack=None):
        self.root = Path(root)
        self.pack = Path(pack) if pack else None
        self.from_pack = set()
        self.picks = {}
        pk = self.root / 'picks.csv'
        if pk.exists():
            for r in read_csv(pk):
                key = (r.get('edit') or '*', r.get('item') or '*', r['shot'])
                self.picks[key] = (self.root / r['file'] if not os.path.isabs(r['file']) else Path(r['file']), float(r.get('in_s') or 0.3))
        self.edit = edit
        # v1.9 (B84): voice/levels.csv (shot,db) lifts or lowers one ON take against the -17 LUFS voice level (her cry)
        self.vtrim = {}
        vl = self.root / 'voice' / 'levels.csv'
        if vl.exists():
            for r in read_csv(vl):
                self.vtrim[r['shot']] = float(r.get('db') or 0)

    def clip(self, shot, item):
        for key in ((self.edit, item, shot), ('*', '*', shot)):
            if key in self.picks and self.picks[key][0].exists():
                return self.picks[key]
        p = find(self.root / 'clips', shot, ('.mp4', '.mov', '.webm'))
        return (p, None) if p else (None, None)

    def frame(self, shot, frame_id):
        for stem in (frame_id, shot):
            p = find(self.root / 'frames', stem, ('.png', '.jpg', '.jpeg', '.webp')) if stem else None
            if p:
                return p
        return None

    def audio(self, folder, stem):
        p = find(self.root / folder, stem, AUDIO_EXT)
        if not p and self.pack:
            p = find(self.pack / folder, stem, AUDIO_EXT)
            if p:
                self.from_pack.add('%s/%s' % (folder, p.name))
        return p

    def plate(self):
        p = find(self.root / 'plate', 'TT-GFX-01', ('.mp4', '.mov'))
        if not p and self.pack:
            p = find(self.pack / 'plate', 'TT-GFX-01', ('.mp4', '.mov'))
            if p:
                self.from_pack.add('plate/%s' % p.name)
        return p or self.clip('TT-GFX-01', '-')[0]

    def stt_in(self, shot, line_text, offset):
        p = self.root / 'stt' / (shot + '.json')
        if not p.exists():
            return None
        try:
            data = json.loads(p.read_text(encoding='utf-8'))
        except ValueError:
            return None
        words = data.get('words') or [w for s in data.get('segments', []) for w in s.get('words', [])]
        toks = [t for t in (norm_tok(x) for x in re.split(r'\s+', line_text)) if t]
        if not toks:
            return None
        ws = [(norm_tok(w.get('text') or w.get('word') or ''), float(w.get('start', 0))) for w in words if (w.get('type', 'word') == 'word')]
        for i, (t, st) in enumerate(ws):
            if t == toks[0] and (len(toks) < 2 or (i + 1 < len(ws) and ws[i + 1][0] == toks[1])):
                return max(0.0, st - offset)
        return None


# ------------------------------------------------------------------ loudness
class Loud:
    def __init__(self, cache):
        self.path = Path(cache)
        try:
            self.db = json.loads(self.path.read_text(encoding='utf-8'))
        except (OSError, ValueError):
            self.db = {}

    def lufs(self, f):
        st = os.stat(f)
        key = '%s|%d|%d' % (f, st.st_size, int(st.st_mtime))
        if key not in self.db:
            err = run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(f), '-filter_complex', 'ebur128=framelog=quiet', '-f', 'null', '-'])
            m = re.findall(r'I:\s+(-?[\d\.]+|-inf) LUFS', err)
            v = float(m[-1]) if m and m[-1] != '-inf' else -70.0
            self.db[key] = v
            try:
                self.path.write_text(json.dumps(self.db), encoding='utf-8')
            except OSError:
                pass
        return self.db[key]

    def gain(self, f, target):
        i = self.lufs(f)
        return 0.0 if i <= -69 else max(-30.0, min(30.0, target - i))


def onsets(f, n=5, tmp=None):
    """Times of the n strongest separated hits in an audio file (for the title reveal).
    v1.5: a hit is a sharp rise in level (dB over 30 ms), so a quiet first hit counts as much as a loud last one and the
    ringing tail of a big hit is never taken for a new hit."""
    w = Path(tmp) / 'hits.wav'
    run(['ffmpeg', '-y', '-v', 'error', '-i', str(f), '-ac', '1', '-ar', '8000', '-sample_fmt', 's16', str(w)])
    with wave.open(str(w)) as wf:
        data = wf.readframes(wf.getnframes())
    s = struct.unpack('<%dh' % (len(data) // 2), data)
    hop = 80
    env = [math.sqrt(sum(x * x for x in s[i:i + hop]) / hop) for i in range(0, len(s) - hop, hop)]
    db = [20 * math.log10(e + 1.0) for e in env]
    top = max(db) if db else 0.0
    rise = [0.0] * len(db)
    for i in range(3, len(db)):
        if db[i] > top - 30:
            rise[i] = max(0.0, db[i] - min(db[i - 3:i]))
    order = sorted(range(len(rise)), key=lambda i: -rise[i])
    picks = []
    for i in order:
        if rise[i] < 6:
            break
        t = max(0.0, (i - 2) * hop / 8000.0)
        if all(abs(t - p) > 0.25 for p in picks):
            picks.append(t)
        if len(picks) == n:
            break
    return sorted(picks) if len(picks) == n else None


# ------------------------------------------------------------------ builder
class Builder:
    def __init__(self, a):
        self.a = a
        self.kit = Kit(a.kit)
        self.edit = a.edit
        self.W, self.H = (1080, 1920) if a.vertical else (1920, 1080)
        self.tmp = Path(tempfile.mkdtemp(prefix='build_%s_' % self.edit))
        self.media = Media(a.media, self.edit, a.pack)
        self.shake_on = a.shake == 'on' or (a.shake == 'auto' and a.mode in ('draft', 'final'))
        self.title_hits, self.n_shake = None, 0
        self.type = Typesetter(find_chrome(a.chrome), self.tmp, self.W, self.H)
        self.loud = Loud(Path(a.media) / '.loudness.json')
        self.trims = {}
        tp = Path(a.media) / 'grade_trims.csv'   # written by seam_check.py, approved by EDITORIAL_POST
        if tp.exists():
            for t in read_csv(tp):
                if (t.get('approved') or '').strip().lower() in ('y', 'yes', '1', 'ok'):
                    self.trims[t['shot']] = t
        self.plan, self.cues = self.kit.plan(self.edit)
        self.report, self.missing = [], []
        self.add_disc()
        self.T = max(r['start'] + r['dur'] for r in self.plan)

    def add_disc(self):
        has = [r for r in self.plan if r['src'] in ('DISC', 'DISC-S')]
        mode = self.a.disc
        runtime = sum(r['dur'] for r in self.plan if r['src'] not in ('DISC', 'DISC-S'))
        if mode == 'none':
            self.plan = [r for r in self.plan if r not in has]
            return
        if not has and mode in ('auto', 'last', 'first'):
            cid = 'DISC' if runtime >= 44.5 else ('DISC-S' if runtime >= 14.5 else None)
            if cid is None:
                return
            has = [dict(item='disclaimer', src=cid, kind='card', start=runtime, dur=5.0 if cid == 'DISC' else 2.0, s0=1.0, s1=1.0, trans='cut',
                        take='new', lcut=0.0, over='-', rule='', lb='-', lines=[], fx=[], vx=0.5)]
            self.plan.append(has[0])
        if mode == 'first':
            d = has[0]
            self.plan = [r for r in self.plan if r is not d]
            for r in self.plan:
                r['start'] += d['dur']
                r['lines'] = [(i, t + d['dur']) for i, t in r['lines']]
                r['fx'] = [(i, t + d['dur']) for i, t in r['fx']]
            for c in self.cues:
                c['t_in'] += d['dur']; c['t_out'] += d['dur']
            d['start'] = 0.0
            self.plan.insert(0, d)

    # ---------- picture
    def look(self, src):
        """Scene grade + approved seam trim + shared film finish for one shot (the glue between AI clips)."""
        f = []
        grade_on = self.a.grade == 'on' or (self.a.grade == 'auto' and self.a.mode in ('draft', 'final'))
        if grade_on:
            g = self.kit.grades.get(self.kit.shots.get(src, {}).get('grade_tag', ''), '')
            if g:
                f.append(g)
            t = self.trims.get(src)
            if t:
                num = lambda k, d: float(t.get(k) or d)
                f.append('eq=brightness=%.3f:contrast=%.3f:saturation=%.3f:gamma=%.3f' % (num('brightness', 0), num('contrast', 1), num('saturation', 1), num('gamma', 1)))
                w = num('warmth', 0)
                if abs(w) > 1e-4:
                    f.append('colorbalance=rm=%.3f:bm=%.3f' % (w, -w))
        if self.a.finish == 'film' or (self.a.finish == 'auto' and self.a.mode == 'final'):
            f.append(self.kit.finish)
        return f

    def vf_base(self, vx=0.5, lb='-', look=(), move=None, shake=None):
        f = []
        if self.a.vertical:
            f.append("crop='min(iw,ih*9/16)':ih:'max(0,min(iw-ih*9/16,iw*%.3f-ih*9/32))':0" % vx)
        if move:   # a still with a slow camera move: zoompan on a 2x frame (no jitter)
            z0, z1, dx, dy, n = move
            k = '(on/%d)' % max(1, n - 1)
            z = '(%.4f+%.4f*%s)' % (z0, z1 - z0, k)
            f.append('scale=%d:%d:force_original_aspect_ratio=increase:flags=lanczos,crop=%d:%d,setsar=1' % (2 * self.W, 2 * self.H, 2 * self.W, 2 * self.H))
            f.append("zoompan=z='%s':x='(iw-iw/zoom)/2*(1+%.3f*(2*%s-1))':y='(ih-ih/zoom)/2*(1+%.3f*(2*%s-1))':d=1:s=%dx%d:fps=%d" % (
                z, dx, k, dy, k, self.W, self.H, FPS))
        else:
            f.append('scale=%d:%d:force_original_aspect_ratio=increase:flags=lanczos,crop=%d:%d,setsar=1' % (self.W, self.H, self.W, self.H))
            f.append('fps=%d' % FPS)
        f += list(look)
        if shake:
            f.append(shake)
        if lb == '2.39' and not self.a.vertical:
            bar = int(round((self.H - self.W / 2.39) / 2))
            f.append('drawbox=x=0:y=0:w=iw:h=%d:color=black:t=fill,drawbox=x=0:y=ih-%d:w=iw:h=%d:color=black:t=fill' % (bar, bar, bar))
        return f

    def enc(self, n):
        return ['-an', '-c:v', 'libx264', '-preset', self.a.preset, '-crf', '18', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-frames:v', str(n)]

    def seg_still(self, img, dur, out, vx=0.5, lb='-', look=(), n=None, move=None, shake=None):
        n = n or int(round(dur * FPS))
        vf = ','.join(self.vf_base(vx, lb, look, (move + (n,)) if move else None, shake) + ['format=yuv420p'])
        run(['ffmpeg', '-y', '-v', 'error', '-loop', '1', '-framerate', str(FPS), '-i', str(img), '-vf', vf] + self.enc(n) + [str(out)])

    def move(self, src):
        """The camera move of a shot (camera column, MV_* code) as a slow zoom and drift for its frame."""
        cam = self.kit.shots.get(src, {}).get('camera', '')
        code = next((c for c in re.findall(r'MV_[A-Z_]+', cam) if c in MOVES), 'MV_STATIC')
        return MOVES[code]

    def hits(self):
        """Absolute times of the shake events: (time, shape, amplitude px, decay, frequency)."""
        if hasattr(self, '_hits'):
            return self._hits
        out = []
        for r in self.plan:
            for i, t in r['fx']:
                if i in SHAKE:
                    sh, a, tau, fq, d = SHAKE[i]
                    out.append((t + d, sh, a * self.W, tau, fq))
                elif i.startswith('SFX_TITLE_HITS'):
                    hs = sorted(set(self.title_times(i)))
                    for k, h in enumerate(hs):   # the last hit of a title sound is always the biggest
                        out.append((t + h, 'hit', TITLE_SHAKE[4 if k == len(hs) - 1 else min(k, 3)] * self.W, 0.16, 12.0))
        self._hits = out
        return out

    def title_times(self, sid='SFX_TITLE_HITS'):
        """The times of the five letters म हा भा र त, from the hits of the row's title sound (v1.6: per sound id)."""
        if self.title_hits is None:
            self.title_hits = {}
        if sid not in self.title_hits:
            fx = self.media.audio('sfx', sid)
            n = TITLE_N.get(sid, 5)
            t = (onsets(fx, n, self.tmp) if fx else None) or list(TITLE_DEFAULT.get(sid, TITLE_DEFAULT['SFX_TITLE_HITS']))
            self.title_hits[sid] = t + [t[-1]] * (5 - len(t))
        return self.title_hits[sid]

    def title_id(self, r):
        return next((i for i, t in r['fx'] if i.startswith('SFX_TITLE_HITS')), 'SFX_TITLE_HITS')

    def shake(self, t0, t1):
        """A crop that moves the picture on the hits between absolute times t0 and t1 (t = seconds since the segment's first frame)."""
        if not self.shake_on:
            return None
        hs = [h for h in self.hits() if t0 - (3.0 if h[1] == 'rumble' else 1.2) <= h[0] < t1]
        if not hs:
            return None
        A = int(math.ceil(max(h[2] for h in hs) * 1.15)) + 1
        tx, ty = [], []
        for T, sh, a, tau, fq in hs:
            u = '(t+%.4f)' % (t0 - T)
            env = ('exp(-max(%s,0)/%.3f)' % (u, tau)) if sh == 'hit' else ('(1-exp(-max(%s,0)/0.35))*exp(-max(%s,0)/%.3f)' % (u, u, tau))
            tx.append('%.2f*%s*sin(%.4f*%s)*gte(%s,0)' % (a, env, 2 * math.pi * fq, u, u))
            ty.append('%.2f*%s*sin(%.4f*%s+1.7)*gte(%s,0)' % (a * 0.75, env, 2 * math.pi * fq * 1.31, u, u))
        self.n_shake += len(hs)
        return ("crop=w=iw-%d:h=ih-%d:x='%d+clip(%s,-%d,%d)':y='%d+clip(%s,-%d,%d)',scale=%d:%d:flags=bicubic,setsar=1" % (
            2 * A, 2 * A, A, '+'.join(tx), A, A, A, '+'.join(ty), A, A, self.W, self.H))

    def seg_clip(self, clip, in_s, r, out, head=0, tail=0):
        """Row r from in_s, plus head/tail handle frames for blends. Speed: constant (setpts) or a linear ramp s0 -> s1 over the row;
        fps=24 then drops frames (never invents them)."""
        n = r.get('nf') or int(round(r['dur'] * FPS))
        n += head + tail
        s0, s1, D = r['s0'], r['s1'], r['dur']
        h_src = head / FPS * s0
        start = in_s - h_src
        if start < 0:
            WARN.append('%s: %.2f s of head handle missing (in %.2f); the blend starts early' % (r['src'], -start, in_s))
            start = 0.0
        need = in_s + D * (s0 + s1) / 2 + tail / FPS * s1
        have = probe_dur(clip)
        if need > have - 0.04:
            WARN.append('%s: needs %.2f-%.2f s but the clip has %.2f s (end padded)' % (r['src'], in_s, need, have))
        f = []
        if abs(s1 - s0) > 1e-6:
            k = (s1 - s0) / (2 * D)
            U = '(T-%.4f)' % (in_s - start)
            f.append("setpts='(if(lt(%s,0),%s/%.4f,(-%.4f+sqrt(%.6f+%.6f*%s))/%.6f)+%.4f)/TB'" % (U, U, s0, s0, s0 * s0, 4 * k, U, 2 * k, (in_s - start) / s0))
        elif abs(s0 - 1.0) > 1e-3:
            f.append('setpts=PTS/%s' % s0)
        f += self.vf_base(r['vx'], r['lb'], self.look(r['src']), None, self.shake(r['start'] - head / FPS, r['start'] + r['dur'] + tail / FPS)) + [
            'tpad=stop_mode=clone:stop_duration=1', 'format=yuv420p']
        run(['ffmpeg', '-y', '-v', 'error', '-ss', '%.3f' % start, '-i', str(clip), '-vf', ','.join(f)] + self.enc(n) + [str(out)])

    def join_fx(self, i, frames):
        """Filters for the joins that live inside one piece: flash (white frames) and whip (blur), at its start and its end."""
        P, f = self.plan, []
        tin = P[i].get('trans', 'cut') if i > 0 else 'cut'
        tout = P[i + 1].get('trans', 'cut') if i + 1 < len(P) else 'cut'
        sc = self.W / 1920.0
        if tin == 'flash':
            f.append('fade=t=in:start_frame=0:nb_frames=%d:color=white' % min(FLASH_IN, frames))
        if tout == 'flash':
            f.append('fade=t=out:start_frame=%d:nb_frames=%d:color=white' % (max(0, frames - FLASH_OUT), FLASH_OUT))
        if tin == 'whip':
            f += ["avgblur=sizeX=%d:sizeY=1:enable='eq(n,%d)'" % (max(1, int(px * sc)), k) for k, px in enumerate(WHIP)]
        if tout == 'whip':
            f += ["avgblur=sizeX=%d:sizeY=1:enable='eq(n,%d)'" % (max(1, int(px * sc)), frames - len(WHIP) + k) for k, px in enumerate(reversed(WHIP))]
        return f

    def cut_piece(self, seg, first, frames, fx, over, out):
        trim = 'trim=start_frame=%d:end_frame=%d,setpts=PTS-STARTPTS' % (first, first + frames)
        if over and over != '-':
            c = self.kit.cards.get(over, {})
            png = self.type.over(c.get('text', over), self.a.vertical)
            end = max(0.6, min(frames / FPS - 0.3, 2.6))
            g = ('[0:v]%s[b];[1:v]format=rgba,fade=t=in:st=0.25:d=0.3:alpha=1,fade=t=out:st=%.2f:d=0.3:alpha=1[o];'
                 '[b][o]overlay=0:0:shortest=1,format=yuv420p[v]') % (','.join([trim] + fx), end)
            run(['ffmpeg', '-y', '-v', 'error', '-i', str(seg), '-loop', '1', '-framerate', str(FPS), '-i', str(png), '-filter_complex', g, '-map', '[v]']
                + self.enc(frames) + [str(out)])
        else:
            run(['ffmpeg', '-y', '-v', 'error', '-i', str(seg), '-vf', ','.join([trim] + fx + ['format=yuv420p'])] + self.enc(frames) + [str(out)])

    def blend(self, sa, a0, sb, b0, frames, out):
        g = ('[0:v]trim=start_frame=%d:end_frame=%d,setpts=PTS-STARTPTS[a];[1:v]trim=start_frame=%d:end_frame=%d,setpts=PTS-STARTPTS[b];'
             '[a][b]xfade=transition=fade:duration=%.4f:offset=0,format=yuv420p[v]') % (a0, a0 + frames, b0, b0 + frames, frames / FPS)
        run(['ffmpeg', '-y', '-v', 'error', '-i', str(sa), '-i', str(sb), '-filter_complex', g, '-map', '[v]'] + self.enc(frames) + [str(out)])

    def seg_card(self, r, out, idx):
        n = r.get('nf') or int(round(r['dur'] * FPS))
        c = self.kit.cards.get(r['src'], {})
        pngs = self.type.card(r['src'], c.get('text', r['src']), self.a.vertical)
        plate = None if r['src'] in ('DISC', 'DISC-S') else self.media.plate()
        cmd = ['ffmpeg', '-y', '-v', 'error']
        if plate:
            pd = probe_dur(plate)
            off = (idx * 1.7) % max(0.1, pd - r['dur'] - 0.1) if pd > r['dur'] + 0.2 else 0
            cmd += ['-stream_loop', '-1', '-ss', '%.2f' % off, '-i', str(plate)]
        else:
            cmd += ['-f', 'lavfi', '-i', 'color=c=0x050505:s=%dx%d:r=%d' % (self.W, self.H, FPS)]
            if r['src'] not in ('DISC', 'DISC-S'):
                self.missing.append('plate TT-GFX-01 (cards on black)') if 'plate TT-GFX-01 (cards on black)' not in self.missing else None
        for p in pngs:
            cmd += ['-loop', '1', '-framerate', str(FPS), '-i', str(p)]
        g = ['[0:v]%s[b0]' % ','.join(self.vf_base(r['vx'], '-'))]
        times = [0.0] * len(pngs)
        if r['src'] == 'TITLE':
            times = self.title_times(self.title_id(r))
            # v1.7 (B70): the title sound may start after the row start (a beat of silence first); the letters follow it
            off = next((ft for fi, ft in r['fx'] if fi.startswith('SFX_TITLE_HITS')), r['start']) - r['start']
            times = [x + max(0.0, off) for x in times]
            times = times + [times[-1]] * (len(pngs) - len(times))
        # v1.9 (B84, owner): a story card slams in on its boom: the words punch in from 160 % to full size in ~0.3 s,
        # a white flash, then a slow push-in until the cut (cinematic "zoom boom")
        hit = next((ft - r['start'] for fi, ft in r['fx'] if fi == 'SFX_SUB_HIT' and 0 <= ft - r['start'] < r['dur']), None)
        slam = r['src'] not in ('TITLE', 'DISC', 'DISC-S') and hit is not None
        last = 'b0'
        for k, p in enumerate(pngs):
            if slam:
                T = hit
                sc = "(1+0.6*exp(-max(t-%.3f,0)*9)+0.035*max(t-%.3f,0))" % (T, T)
                g.append("[%d:v]format=rgba,scale=w='2*trunc(iw*%s/2)':h='2*trunc(ih*%s/2)':eval=frame,fade=in:st=%.3f:d=0.05:alpha=1[t%d]" % (k + 1, sc, sc, T, k))
                g.append("[%s][t%d]overlay=x='(main_w-overlay_w)/2':y='(main_h-overlay_h)/2':eval=frame:enable='gte(t,%.3f)'[b%d]" % (last, k, T, k + 1))
            else:
                fade = 'fade=in:st=%.2f:d=%.2f:alpha=1' % (times[k], 0.12 if r['src'] == 'TITLE' else 0.25)
                g.append('[%d:v]format=rgba,%s[t%d]' % (k + 1, fade, k))
                en = ":enable='gte(t,%.3f)'" % times[k] if times[k] > 0 else ''
                g.append('[%s][t%d]overlay=0:0%s[b%d]' % (last, k, en, k + 1))
            last = 'b%d' % (k + 1)
        sk = self.shake(r['start'], r['start'] + r['dur'])
        fl = ("eq=brightness='0.55*exp(-max(t-%.3f,0)*16)*gte(t,%.3f)':eval=frame," % (hit, hit)) if slam else ''
        g.append('[%s]%s%sformat=yuv420p[v]' % (last, fl, (sk + ',') if sk else ''))
        run(cmd + ['-filter_complex', ';'.join(g), '-map', '[v]'] + self.enc(n) + [str(out)])

    def line_text(self, r):
        return ' / '.join(self.kit.lines[i]['text_hi'] for i, t in r['lines'] if i in self.kit.lines)

    def picture(self):
        P, N = self.plan, len(self.plan)
        half = [0] * (N + 1)   # half the frames of the blend INTO row i (wipe, dissolve); only between two shots
        for i, r in enumerate(P):
            fr = JOIN_FRAMES.get(r.get('trans', 'cut'), 0)
            if fr and i > 0 and r['kind'] == 'shot' and P[i - 1]['kind'] == 'shot':
                half[i] = fr // 2
            elif fr:
                WARN.append('%s: a %s needs two shots; cut instead' % (r['item'], r['trans']))
        for r in P:
            r['nf'] = int(round((r['start'] + r['dur']) * FPS)) - int(round(r['start'] * FPS))
        segs, last = [], {}
        for i, r in enumerate(P):
            out = self.tmp / ('seg_%03d.mp4' % i)
            head, tail = half[i], half[i + 1]
            n = r['nf']
            used = ''
            if r['kind'] == 'black' or r['src'] == 'BLACK':
                run(['ffmpeg', '-y', '-v', 'error', '-f', 'lavfi', '-i', 'color=c=black:s=%dx%d:r=%d' % (self.W, self.H, FPS)] + self.enc(n + head + tail) + [str(out)])
                used = 'black'
            elif r['kind'] == 'card':
                self.seg_card(r, out, i); used = 'card'
                head = tail = 0
            else:
                clip, in_s = self.media.clip(r['src'], r['item'])
                if clip and self.a.mode != 'animatic' or (clip and self.a.mode == 'animatic' and self.a.clips_in_animatic):
                    # v1.9 (B84): a continued take always runs on from its first row; a picks.csv in-point used to restart the
                    # take at its pick (22.7 s and 31.7 s of the teaser showed the line again with no voice)
                    if r.get('take') == 'cont' and r['src'] in last:
                        p_in, p_start = last[r['src']]
                        in_s = p_in + (r['start'] - p_start)
                    if in_s is None:
                        on = [l for l, t in r['lines'] if self.kit.lines.get(l, {}).get('kind') == 'ON']
                        if on:
                            off = on and next(t for l, t in r['lines'] if l == on[0]) - r['start']
                            in_s = self.media.stt_in(r['src'], self.kit.lines[on[0]]['text_hi'], off)
                    if in_s is None and r.get('rule', '').startswith('end on the join'):
                        in_s = max(0.0, probe_dur(clip) - r['dur'] * (r['s0'] + r['s1']) / 2 - 0.25)
                    in_s = 0.3 if in_s is None else in_s
                    r['in_s'] = in_s
                    last[r['src']] = (in_s, r['start'])
                    self.seg_clip(clip, in_s, r, out, head, tail); used = 'clip %s @%.2f' % (clip.name, in_s)
                else:
                    sh = self.kit.shots.get(r['src'], {})
                    fr = self.media.frame(r['src'], sh.get('frame_id'))
                    fill = self.a.mode == 'animatic' or (self.a.mode == 'draft' and self.a.fill == 'frames')
                    if fr and fill:
                        mv = self.move(r['src']) if self.a.moves == 'on' or (self.a.moves == 'auto' and self.a.mode == 'draft') else None
                        sk = self.shake(r['start'] - head / FPS, r['start'] + r['dur'] + tail / FPS)
                        self.seg_still(fr, r['dur'], out, r['vx'], r['lb'], self.look(r['src']), n=n + head + tail, move=mv, shake=sk)
                        used = 'frame %s' % fr.name
                        if self.a.mode == 'draft':
                            used += ' (no clip yet)'
                            self.missing.append('clip %s (its frame stands in)' % r['src'])
                    else:
                        if self.a.mode == 'final':
                            self.missing.append('clip %s' % r['src'])
                        why = 'MISSING CLIP' if self.a.mode != 'animatic' else 'NO FRAME YET'
                        self.seg_still(self.type.slate(r, self.line_text(r), why), r['dur'], out, n=n + head + tail); used = 'slate'
                        if self.a.mode != 'final':
                            self.missing.append('%s %s' % ('frame' if self.a.mode == 'animatic' else 'clip', r['src']))
            if r.get('trans', 'cut') != 'cut' and i > 0:
                used += ' · join in: %s' % r['trans']
            if abs(r['s0'] - 1) > 1e-6 or abs(r['s1'] - 1) > 1e-6:
                used += ' · speed %s' % (r['s0'] if r['s0'] == r['s1'] else '%s>%s' % (r['s0'], r['s1']))
            self.report.append((r, used))
            segs.append((out, head, n))
        pieces = []
        for i, (f, head, n) in enumerate(segs):
            a, b = half[i], half[i + 1]
            fx = self.join_fx(i, n - a - b)
            ov = P[i].get('over', '-')
            if head or a or b or fx or ov != '-':
                p = self.tmp / ('piece_%03d.mp4' % i)
                self.cut_piece(f, head + a, n - a - b, fx, ov, p)
            else:
                p = f
            pieces.append(p)
            if b:
                x = self.tmp / ('blend_%03d.mp4' % i)
                self.blend(f, head + n - b, segs[i + 1][0], segs[i + 1][1] - b, 2 * b, x)
                pieces.append(x)
        lst = self.tmp / 'segs.txt'
        lst.write_text(''.join("file '%s'\n" % p.name for p in pieces), encoding='utf-8')
        video = self.tmp / 'video.mp4'
        run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst.name, '-c', 'copy', video.name], cwd=str(self.tmp))
        return video

    # ---------- sound
    def bus(self, name, ev):
        out = self.tmp / ('bus_%s.wav' % name)
        if not ev:
            run(['ffmpeg', '-y', '-v', 'error', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo', '-t', '%.3f' % self.T, str(out)])
            return out
        # v1.5: a silent anchor is the first mix input. ffmpeg 6.1 ends amix at once when its first input was trimmed
        # (start > 0) and then delayed: the ambience bus came out 0.35 s long and every bed was lost.
        cmd = ['ffmpeg', '-y', '-v', 'error', '-f', 'lavfi', '-t', '%.3f' % self.T, '-i', 'anullsrc=r=48000:cl=stereo']
        g = ['[0:a]atrim=duration=%.3f[z]' % self.T]
        for k, e in enumerate(ev):
            if e.get('loop'):
                cmd += ['-stream_loop', '-1']
            cmd += ['-i', str(e['file'])]
            ln = max(0.05, e['len'])
            fi, fo = min(e['fi'], ln / 2), min(e['fo'], ln / 2)
            ms = int(round(e['at'] * 1000))
            g.append('[%d:a]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,atrim=start=%.3f:duration=%.3f,asetpts=PTS-STARTPTS,'
                     'volume=%.2fdB,afade=t=in:st=0:d=%.3f,afade=t=out:st=%.3f:d=%.3f,adelay=%d:all=1[a%d]' % (
                         k + 1, e['src_in'], ln, e['gain'], max(0.01, fi), max(0.0, ln - fo), max(0.01, fo), ms, k))
        g.append('[z]%samix=inputs=%d:normalize=0:dropout_transition=0,apad=whole_dur=%.3f,atrim=duration=%.3f[o]' % (
            ''.join('[a%d]' % k for k in range(len(ev))), len(ev) + 1, self.T, self.T))
        script = self.tmp / ('bus_%s.txt' % name)
        script.write_text(';\n'.join(g), encoding='utf-8')
        run(cmd + fc_args(script) + ['-map', '[o]', '-ar', '48000', '-c:a', 'pcm_s16le', str(out)])
        return out

    def sound(self):
        V, A, S, M = [], [], [], []
        take_v = {}   # src -> the voice piece of its take, so a continued take extends it (no seam)
        for r in self.plan:
            # ON rows: the STS file of the chosen take, cut with the picture; an L-cut runs it on under the next rows
            on = [l for l, t in r['lines'] if self.kit.lines.get(l, {}).get('kind') == 'ON']
            dub = self.a.lang != 'hi'
            if dub and on and not all(self.kit.kept(l) for l in on):
                on = []   # a dubbed ON line is placed like an OFF line from voice_<lang>/
            if self.a.mode == 'animatic' and on and r['kind'] == 'shot' and not self.media.audio('voice', r['src']):
                on = []   # animatic before STS: the ON line is placed at its time like an OFF line (voice_temp/ allowed)
            temp_on = False
            if self.a.mode == 'draft' and on and r['kind'] == 'shot' and not (r.get('take') == 'cont' and r['src'] in take_v):
                sts = self.media.audio('voice', r['src']) if self.a.on_voice in ('auto', 'sts') else None
                clip = self.media.clip(r['src'], r['item'])[0]
                native = self.a.on_voice in ('auto', 'native') and clip and has_audio(clip)
                if not sts and not native and self.a.on_voice in ('auto', 'tts'):
                    on, temp_on = [], True   # v1.5: no STS and no clip sound: the temp TTS of the line, in the locked voice, at its time
            cont = r.get('take') == 'cont' and r['src'] in take_v
            if cont:
                p = take_v[r['src']]
                if abs(p['at'] + p['len'] - r['start']) < 0.02:
                    p['len'] += r['dur'] + r.get('lcut', 0.0)
                else:
                    V.append(dict(p, src_in=r.get('in_s', p['src_in']), len=r['dur'] + r.get('lcut', 0.0), at=r['start']))
                    take_v[r['src']] = V[-1]
            elif r['kind'] == 'shot' and on:
                f = self.media.audio('voice', r['src']) if self.a.on_voice in ('auto', 'sts') else None
                in_s = r.get('in_s', 0.3)
                ln = r['dur'] + r.get('lcut', 0.0)
                if f:
                    V.append(dict(file=f, src_in=in_s, len=ln, at=r['start'], gain=self.loud.gain(f, LEVELS['voice']) + self.media.vtrim.get(r['src'], 0.0), fi=0.02, fo=0.05))
                    take_v[r['src']] = V[-1]
                else:
                    clip = self.media.clip(r['src'], r['item'])[0]
                    if clip and self.a.mode == 'draft' and self.a.on_voice in ('auto', 'native') and has_audio(clip):
                        V.append(dict(file=clip, src_in=in_s, len=ln, at=r['start'], gain=self.loud.gain(clip, LEVELS['voice']), fi=0.02, fo=0.05))
                        take_v[r['src']] = V[-1]
                        WARN.append('%s: TEMP native clip audio (no voice/%s.wav yet)' % (r['src'], r['src']))
                    else:
                        self.missing.append('voice/%s (STS of the take)' % r['src'])
            for l, t in r['lines']:
                x = self.kit.lines.get(l)
                if not x or (x['kind'] == 'ON' and on):
                    continue
                f = self.media.audio('voice_%s' % self.a.lang, l) if dub and not self.kit.kept(l) else self.media.audio('voice', l)
                if not f and (self.a.mode == 'animatic' or (temp_on and x['kind'] == 'ON')):
                    f = self.media.audio('voice_temp', l)   # temp TTS (el_capped.py tts --temp): animatic, or a draft ON line (v1.5); never final
                    if f and temp_on:
                        WARN.append('%s: TEMP TTS for %s (no STS, no clip sound; lips will not match)' % (r['src'], l))
                if f:
                    d = probe_dur(f)
                    V.append(dict(file=f, src_in=0.0, len=min(d, self.T - t), at=t, gain=self.loud.gain(f, LEVELS['voice']), fi=0.01, fo=0.08))
                else:
                    self.missing.append('%s/%s' % ('voice_' + self.a.lang if dub and not self.kit.kept(l) else 'voice', l))
            for i, t in r['fx']:
                lvl = LEVELS['walla'] if i in self.kit.lines else float((self.kit.sounds.get(i, {}).get('level_lufs') or '-24').replace('+', ''))
                f = self.media.audio('voice' if i in self.kit.lines else 'sfx', i)
                if f:
                    d = probe_dur(f)
                    S.append(dict(file=f, src_in=0.0, len=min(d, self.T - t), at=t, gain=self.loud.gain(f, lvl), fi=0.005, fo=min(0.5, d / 3)))
                else:
                    self.missing.append(('voice/%s' if i in self.kit.lines else 'sfx/%s') % i)
            if r['kind'] == 'shot':
                amb = self.kit.shots.get(r['src'], {}).get('sound_amb', '-')
                if amb and amb != '-':
                    f = self.media.audio('sfx', amb)
                    if f:
                        A.append(dict(file=f, src_in=(r['start'] * 0.37) % max(0.1, probe_dur(f) - 0.1), len=r['dur'] + 0.3, at=max(0.0, r['start'] - 0.15),
                                      gain=min(AMB_LIFT_MAX, self.loud.gain(f, LEVELS['amb'])), fi=0.3, fo=0.3, loop=True))
                    else:
                        self.missing.append('sfx/%s' % amb)
        for c in self.cues:
            f = self.media.audio('music', c['id'])
            if f:
                M.append(dict(file=f, src_in=c['src_in'], len=c['t_out'] - c['t_in'], at=c['t_in'], gain=self.loud.gain(f, LEVELS['music']), fi=c['fi'], fo=c['fo']))
            else:
                self.missing.append('music/%s' % c['id'])
        buses = {k: self.bus(k, v) for k, v in (('voice', V), ('amb', A), ('sfx', S), ('music', M))}
        self.buses = buses
        mix = self.tmp / 'mix.wav'
        g = ('[0:a]asplit=2[v][sc];[3:a][sc]sidechaincompress=threshold=0.02:ratio=8:attack=15:release=350:makeup=1[md];'
             '[v][1:a][2:a][md]amix=inputs=4:normalize=0:dropout_transition=0[o]')
        run(['ffmpeg', '-y', '-v', 'error', '-i', str(buses['voice']), '-i', str(buses['amb']), '-i', str(buses['sfx']), '-i', str(buses['music']),
             '-filter_complex', g, '-map', '[o]', '-ar', '48000', '-c:a', 'pcm_s24le', str(mix)])
        err = run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(mix), '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'])
        js = json.loads(err[err.rfind('{'):err.rfind('}') + 1])
        final = self.tmp / 'final.wav'
        if js['input_i'] in ('-inf', 'inf') or float(js['input_i']) < -60:
            shutil.copy(mix, final)
            self.loudness = 'silent mix (no audio files yet)'
        else:
            ln = ('loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s:offset=%s:linear=true:print_format=json' % (
                js['input_i'], js['input_tp'], js['input_lra'], js['input_thresh'], js['target_offset']))
            err = run(['ffmpeg', '-y', '-hide_banner', '-nostats', '-i', str(mix), '-af', ln, '-ar', '48000', '-c:a', 'pcm_s16le', str(final)])
            j2 = json.loads(err[err.rfind('{'):err.rfind('}') + 1])
            self.loudness = 'output %s LUFS, true peak %s dBTP (target -14 / -1.5)' % (j2['output_i'], j2['output_tp'])
            # loudnorm's own meter and the EBU R128 meter (ebur128, used by qc_clip and close to what platforms measure) can
            # disagree by up to 1 LU on short cuts; trim the gain until the R128 meter reads -14 +/- 0.2 with true peak <= -1.5
            for _ in range(2):
                e = run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(final), '-filter_complex', 'ebur128=peak=true:framelog=quiet', '-f', 'null', '-'])
                mi, mp = re.findall(r'I:\s+(-?[\d\.]+) LUFS', e), re.findall(r'Peak:\s+(-?[\d\.]+) dBFS', e)
                if not mi or abs(float(mi[-1]) + 14) <= 0.2:
                    break
                gain = -14 - float(mi[-1])
                af = 'volume=%.2fdB' % gain
                if mp and float(mp[-1]) + gain > -1.5:
                    af += ',alimiter=limit=%.4f:level=disabled' % (10 ** (-2.0 / 20))
                trimmed = self.tmp / 'final_r128.wav'
                run(['ffmpeg', '-y', '-v', 'error', '-i', str(final), '-af', af, '-ar', '48000', '-c:a', 'pcm_s16le', str(trimmed)])
                shutil.move(str(trimmed), str(final))
                self.loudness = 'R128 trimmed by %+.2f dB (loudnorm read %s LUFS)' % (gain, j2['output_i'])
        return final

    # ---------- subtitles and mux
    def srt(self, lang, entries=None):
        rows, n = [], 0
        for r in self.plan:
            for l, t in r['lines']:
                x = self.kit.lines.get(l)
                if not x:
                    continue
                if lang == 'hi':
                    text = x['subtitle'] or x['text_hi']
                elif lang == 'en':
                    text = x.get('subtitle_en') or ''
                else:
                    d = self.kit.dubs.get(l, {}).get(lang, '')
                    text = d.split(':', 1)[1].strip() if d.startswith('[') and ':' in d else ('' if d.startswith('[') else d)
                    text = text or x.get('subtitle_en') or ''
                if not text:
                    continue
                n += 1
                b = min(self.T, t + max(1.0, float(x['est_s'] or 1)))
                rows.append('%d\n%s --> %s\n%s\n' % (n, srt_tc(t), srt_tc(b), text))
                if entries is not None:
                    entries.append((t, b, text))
        p = self.tmp / ('subs_%s.srt' % lang)
        p.write_text('\n'.join(rows), encoding='utf-8')
        return p

    def mux(self, video, audio):
        out = Path(self.a.out or ('%s_%s%s%s.mp4' % (self.edit, self.a.mode, '_9x16' if self.a.vertical else '', '' if self.a.lang == 'hi' else '_' + self.a.lang))).resolve()
        subs = self.a.subs or ('hi' if self.a.mode == 'animatic' else 'none')
        cmd = ['ffmpeg', '-y', '-v', 'error', '-i', video.name, '-i', audio.name]
        if subs != 'none':
            # burned subtitles are typeset by Chrome like the cards (libass may not shape Devanagari matras correctly)
            ent = []
            self.srt(subs, ent)
            g, last = [], '0:v'
            for k, (ta, tb, text) in enumerate(ent):
                cmd += ['-i', str(self.type.sub(text, self.a.vertical))]
                g.append("[%s][%d:v]overlay=0:0:enable='between(t,%.3f,%.3f)'[s%d]" % (last, k + 2, ta, tb, k))
                last = 's%d' % k
            if g:
                g.append('[%s]format=yuv420p[v]' % last)
                cmd += ['-filter_complex', ';'.join(g), '-map', '[v]', '-map', '1:a', '-c:v', 'libx264', '-preset', self.a.preset, '-crf', '18']
            else:
                cmd += ['-map', '0:v', '-map', '1:a', '-c:v', 'copy']
        else:
            cmd += ['-map', '0:v', '-map', '1:a', '-c:v', 'copy']
        cmd += ['-c:a', 'aac', '-b:a', '320k', '-movflags', '+faststart', '-shortest', str(out)]
        run(cmd, cwd=str(self.tmp))
        for lang in sorted({'hi', 'en', self.a.lang}):
            shutil.copy(self.srt(lang), str(out)[:-4] + '.%s.srt' % lang)
        if self.a.stems:
            d = Path(str(out)[:-4] + '_stems'); d.mkdir(exist_ok=True)
            for k, f in self.buses.items():
                shutil.copy(f, d / ('%s.wav' % k))
        return out

    def build(self):
        print('building %s (%s%s) %.1f s, %d rows' % (self.edit, self.a.mode, ', 9:16' if self.a.vertical else '', self.T, len(self.plan)))
        v = self.picture()
        a = self.sound()
        out = self.mux(v, a)
        if self.a.rotate:
            if self.a.vertical:
                WARN.append('--rotate ignored: this master is already 9:16')
            else:
                rot = Path(str(out)[:-4] + '_rot9x16.mp4')
                # turned 90 degrees clockwise: the viewer turns the phone to the left (as in the reference reels)
                run(['ffmpeg', '-y', '-v', 'error', '-i', str(out), '-vf', 'transpose=1,format=yuv420p', '-c:v', 'libx264', '-preset', self.a.preset,
                     '-crf', '18', '-c:a', 'copy', '-movflags', '+faststart', str(rot)])
                print('wrote %s (Instagram full screen, 1080x1920)' % rot.name)
        d = probe_dur(out)
        rep = ['# Build report: %s %s' % (self.edit, self.a.mode), '', 'file: %s' % out.name, 'duration: %.2f s (plan %.2f s)' % (d, self.T),
               'loudness: %s' % self.loudness, 'audio pack: %s (%d files used)' % (self.a.pack or 'none', len(self.media.from_pack)),
               'ON voices: %s · camera shake: %s (%d hits) · frame moves: %s' % (self.a.on_voice, 'on' if self.shake_on else 'off', self.n_shake, self.a.moves),
               '', '| row | src | dur | used |', '|---|---|---|---|']
        rep += ['| %s | %s | %.2f | %s |' % (r['item'], r['src'], r['dur'], u) for r, u in self.report]
        miss = sorted(set(self.missing))
        rep += ['', '## Missing (%d)' % len(miss), ''] + ['- ' + m for m in miss] + ['', '## Warnings (%d)' % len(WARN), ''] + ['- ' + w for w in WARN]
        Path(str(out)[:-4] + '.report.md').write_text('\n'.join(rep) + '\n', encoding='utf-8')
        if not self.a.keep_temp:
            shutil.rmtree(self.tmp, ignore_errors=True)
        print('wrote %s (%.2f s); %d missing, %d warnings; report next to it' % (out, d, len(miss), len(WARN)))
        if self.a.mode == 'final' and miss:
            print('FINAL IS INCOMPLETE: see the report.')
            return 1
        return 0


def srt_tc(s):
    ms = int(round(s * 1000))
    h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); sec, ms = divmod(ms, 1000)
    return '%02d:%02d:%02d,%03d' % (h, m, sec, ms)


def selftest_media(kit_root, edit, folder):
    """Synthetic clips, voices, sounds and cues for every id the edit needs (proves the toolchain; never real media)."""
    kit = Kit(kit_root)
    plan, cues = kit.plan(edit)
    root = Path(folder)
    for d in ('clips', 'voice', 'sfx', 'music', 'plate'):
        (root / d).mkdir(parents=True, exist_ok=True)
    def tone(path, sec, freq):
        run(['ffmpeg', '-y', '-v', 'error', '-f', 'lavfi', '-i', 'sine=frequency=%d:sample_rate=48000:duration=%.2f' % (freq, sec), '-af', 'volume=0.3', str(path)])
    for r in plan:
        if r['kind'] == 'shot' and not (root / 'clips' / (r['src'] + '.mp4')).exists():
            sec = float(kit.shots[r['src']]['sec'])
            size = '720x1280' if r['src'].endswith('V') else '1280x720'
            run(['ffmpeg', '-y', '-v', 'error', '-f', 'lavfi', '-i', 'testsrc2=s=%s:r=24:d=%.1f' % (size, sec), '-f', 'lavfi', '-i', 'sine=frequency=220:duration=%.1f' % sec,
                 '-c:v', 'libx264', '-preset', 'ultrafast', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-shortest', str(root / 'clips' / (r['src'] + '.mp4'))])
            amb = kit.shots[r['src']].get('sound_amb', '-')
            if amb and amb != '-' and not (root / 'sfx' / (amb + '.wav')).exists():
                run(['ffmpeg', '-y', '-v', 'error', '-f', 'lavfi', '-i', 'anoisesrc=d=6:c=pink:a=0.05', str(root / 'sfx' / (amb + '.wav'))])
        for l, t in r['lines']:
            x = kit.lines[l]
            if x['kind'] == 'ON':
                tone(root / 'voice' / (r['src'] + '.wav'), float(kit.shots[r['src']]['sec']), 440)
            else:
                tone(root / 'voice' / (l + '.wav'), float(x['est_s']), 330)
        for i, t in r['fx']:
            p = root / ('voice' if i in kit.lines else 'sfx') / (i + '.wav')
            if not p.exists():
                if i == 'SFX_TITLE_HITS':
                    run(['ffmpeg', '-y', '-v', 'error', '-f', 'lavfi', '-i', "aevalsrc='0.9*sin(2*PI*60*t)*exp(-12*mod(t,0.5))*lt(t,2.5)':s=48000:d=4", str(p)])
                elif i == 'SFX_TITLE_HITS_CHANT':   # four hits on 0.1, 1.05, 2.0 and 2.75 s, like the sung title
                    run(['ffmpeg', '-y', '-v', 'error', '-f', 'lavfi', '-i', "aevalsrc='0.9*sin(2*PI*60*t)*(exp(-12*abs(t-0.1))*gte(t,0.1)+exp(-12*abs(t-1.05))*gte(t,1.05)"
                         "+exp(-12*abs(t-2.0))*gte(t,2.0)+exp(-6*abs(t-2.75))*gte(t,2.75))':s=48000:d=5", str(p)])
                else:
                    tone(p, 1.5, 880)
    for c in cues:
        p = root / 'music' / (c['id'] + '.wav')
        if not p.exists():
            tone(p, c['t_out'] - c['t_in'] + 1, 110)
    if not (root / 'plate' / 'TT-GFX-01.mp4').exists():
        run(['ffmpeg', '-y', '-v', 'error', '-f', 'lavfi', '-i', 'mandelbrot=s=1280x720:r=24', '-t', '8', '-vf', 'hue=s=0.4,eq=brightness=-0.25',
             '-c:v', 'libx264', '-preset', 'ultrafast', '-pix_fmt', 'yuv420p', str(root / 'plate' / 'TT-GFX-01.mp4')])


def main():
    here = Path(__file__).resolve().parent
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('edit', choices=EDITS)
    ap.add_argument('--kit', default=str(here.parent), help='the HANDOFF1_TEASER_TRAILER folder (default: parent of tools/)')
    ap.add_argument('--media', default=None, help='media folder (default: <kit>/../media)')
    ap.add_argument('--mode', choices=['animatic', 'draft', 'final'], default='draft')
    ap.add_argument('--vertical', action='store_true', help='9:16 master (uses v_crop_x of the cut-down rows); the reels are 9:16 by themselves')
    ap.add_argument('--rotate', action='store_true', help='also write <out>_rot9x16.mp4: the 16:9 master turned 90 degrees clockwise (Instagram full screen)')
    ap.add_argument('--lang', default='hi', help='dub language (en, te, ta, bn, mr, kn, ml, id): voices from <media>/voice_<lang>/; Sanskrit lines reuse the Hindi audio')
    ap.add_argument('--stems', action='store_true', help='also write the voice, ambience, sfx and music buses (the M&E bed for dubs)')
    ap.add_argument('--subs', default=None, help='burn subtitles (default: hi in animatic, none otherwise; .srt files are always written)')
    ap.add_argument('--disc', choices=['auto', 'last', 'first', 'none'], default='auto', help='disclaimer card: auto = as planned (5 s at 45 s+, 2 s at 15-30 s, none for the 6 s bumper)')
    ap.add_argument('--clips-in-animatic', action='store_true', help='use clips that already exist inside an animatic')
    ap.add_argument('--grade', choices=['auto', 'on', 'off'], default='auto', help='scene grade from CINEMA_CRAFT/grades.csv + approved trims from <media>/grade_trims.csv (auto = draft and final)')
    ap.add_argument('--finish', choices=['auto', 'film', 'none'], default='auto', help='shared film grain + vignette over every shot (auto = final only)')
    ap.add_argument('--pack', default=None, help="the Brain's audio pack (default <kit>/../PACK if it exists; 'none' = off); media files win")
    ap.add_argument('--on-voice', choices=['auto', 'sts', 'native', 'tts'], default='auto',
                    help='draft ON lines: auto = STS file, else the clip sound, else the temp TTS; tts = always the temp TTS (locked voices, no lip sync)')
    ap.add_argument('--fill', choices=['frames', 'slates'], default='frames', help='draft: a missing clip shows its frame with the camera move (frames) or a slate')
    ap.add_argument('--moves', choices=['auto', 'on', 'off'], default='auto', help='slow camera move on frames that stand in for clips (auto = draft)')
    ap.add_argument('--shake', choices=['auto', 'on', 'off'], default='auto', help='camera shake on the hits (auto = draft and final)')
    ap.add_argument('--chrome', default=None)
    ap.add_argument('--preset', default='veryfast', help='x264 preset (veryfast on the 2-core laptop; slow for the final master)')
    ap.add_argument('--out', default=None)
    ap.add_argument('--keep-temp', action='store_true')
    ap.add_argument('--selftest', action='store_true', help='make synthetic media in <tmp>/selftest_media and build from it')
    a = ap.parse_args()
    if a.selftest:
        a.media = str(Path(tempfile.gettempdir()) / 'ht1_selftest_media')
        selftest_media(a.kit, a.edit, a.media)
        a.out = a.out or str(Path(a.media) / ('%s_selftest.mp4' % a.edit))
    a.media = a.media or str(Path(a.kit).resolve().parent / 'media')
    if a.pack == 'none' or (a.selftest and a.pack is None):
        a.pack = None
    elif a.pack is None:
        d = Path(a.kit).resolve().parent / 'PACK'
        a.pack = str(d) if d.is_dir() else None
    if a.pack:
        print('audio pack: %s (files in the media folder win)' % a.pack)
    if not a.vertical and Kit(a.kit).vertical(a.edit):
        a.vertical = True
        print('%s is a 9:16 cut: building vertical' % a.edit)
    if not shutil.which('ffmpeg') or not shutil.which('ffprobe'):
        raise SystemExit('ffmpeg and ffprobe must be on PATH.')
    return Builder(a).build()


if __name__ == '__main__':
    sys.exit(main())
