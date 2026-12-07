#!/usr/bin/env python3
"""listen.py: the Brain's ears. Measures how a voice take sounds, so takes can be picked by numbers before the owner's ear.
id: HT1-TOOL-LISTEN · version: 1.0 · date: 2026-12-07 · status: READY

The Brain cannot hear. It measures (B71):
  speech   seconds from the first to the last loud frame
  peak     the loudest 50 ms, dB below full scale
  f0       pitch median and top (95th percentile) in Hz; range in semitones (5th to 95th percentile)
  voiced   share of speech frames with a pitch: a whisper has almost none
  hnr      harmonics-to-noise ratio in dB: breathy or whispered is low, a clear full voice is high
  cpps     cepstral peak prominence (smoothed), dB: breathiness; low = breathy or whispered
  effort   alpha ratio, dB: energy 1-5 kHz against 50 Hz-1 kHz; a shout is near 0 or above, a soft voice far below
  low      energy below 250 Hz against the whole, dB: a heavy chest voice is high
  jitter   cycle-to-cycle pitch wobble (%): a crying, breaking voice is high
  verdict  WHISPERY, SOFT, FULL, SHOUT; + BREAKING (crying) and HEAVY when they apply
Thresholds are first guesses [E], to be checked against takes the owner hears; anchors made in the same voice with
[whispers] and [shouting] tags show where a voice's own whisper and shout fall.

  python tools/listen.py take1.mp3 take2.mp3 ...        one row per take
  python tools/listen.py --csv out.csv *.mp3            the same, also into a csv
Needs: pip install praat-parselmouth numpy; ffmpeg on the path.
"""
import argparse, csv, subprocess, sys
import numpy as np
import parselmouth
from parselmouth.praat import call

SR = 22050


def load(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(path), '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).astype(np.float64)


def band_db(x, lo, hi):
    sp = np.abs(np.fft.rfft(x * np.hanning(len(x)))) ** 2
    f = np.fft.rfftfreq(len(x), 1 / SR)
    return 10 * np.log10(np.sum(sp[(f >= lo) & (f < hi)]) + 1e-12)


def measure(path):
    x = load(path)
    hop = int(0.01 * SR); win = int(0.05 * SR)
    rms = np.array([np.sqrt(np.mean(x[i:i + win] ** 2)) for i in range(0, max(1, len(x) - win), hop)])
    db = 20 * np.log10(rms + 1e-9)
    loud = np.where(db > db.max() - 35)[0]
    a, b = loud[0] * hop, min(len(x), loud[-1] * hop + win)
    seg = x[a:b]
    snd = parselmouth.Sound(seg, SR)
    pitch = snd.to_pitch_ac(time_step=0.01, pitch_floor=60, pitch_ceiling=900)
    f0 = pitch.selected_array['frequency']
    # speech frames: loud enough to count
    seg_db = db[loud[0]:loud[-1] + 1]
    nfr = min(len(f0), len(seg_db))
    speechy = seg_db[:nfr] > db.max() - 30
    voiced = f0[:nfr][speechy] > 0
    fv = f0[f0 > 0]
    hnr = call(snd.to_harmonicity_cc(time_step=0.01, minimum_pitch=60), 'Get mean', 0, 0)
    try:
        pc = call(snd, 'To PowerCepstrogram', 60, 0.002, 5000, 50)
        cpps = call(pc, 'Get CPPS', 'yes', 0.02, 0.0005, 60, 330, 0.05, 'parabolic', 0.001, 0.05, 'Straight', 'Robust')
    except Exception:
        cpps = float('nan')
    try:
        pp = call(snd, 'To PointProcess (periodic, cc)', 60, 900)
        jit = 100 * call(pp, 'Get jitter (local)', 0, 0, 0.0001, 0.02, 1.3)
    except Exception:
        jit = float('nan')
    effort = band_db(seg, 1000, 5000) - band_db(seg, 50, 1000)
    low = band_db(seg, 40, 250) - band_db(seg, 40, 8000)
    r = dict(file=str(path).replace('\\', '/').split('/')[-1], speech=round((b - a) / SR, 2), peak=round(float(db.max()), 1),
             f0_med=round(float(np.median(fv)), 0) if len(fv) else 0, f0_top=round(float(np.percentile(fv, 95)), 0) if len(fv) else 0,
             range_st=round(float(12 * np.log2(np.percentile(fv, 95) / np.percentile(fv, 5))), 1) if len(fv) > 5 else 0,
             voiced=round(100 * float(np.mean(voiced)), 0) if len(voiced) else 0, hnr=round(float(hnr), 1), cpps=round(float(cpps), 1),
             effort=round(float(effort), 1), low=round(float(low), 1), jitter=round(float(jit), 2))
    v = []
    if r['voiced'] < 55 or r['cpps'] < 9:
        v.append('WHISPERY')
    elif r['effort'] > -6 and r['peak'] > -8:
        v.append('SHOUT')
    elif r['effort'] < -16:
        v.append('SOFT')
    else:
        v.append('FULL')
    if r['jitter'] > 2.0:
        v.append('BREAKING')
    if r['low'] > -9 and r['f0_med'] and r['f0_med'] < 140:
        v.append('HEAVY')
    r['verdict'] = '+'.join(v)
    return r


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('files', nargs='+')
    ap.add_argument('--csv', default=None)
    a = ap.parse_args()
    rows = [measure(f) for f in a.files]
    cols = list(rows[0].keys())
    w = max(len(r['file']) for r in rows)
    print('%-*s ' % (w, 'file') + ' '.join('%7s' % c[:7] for c in cols[1:]))
    for r in rows:
        print('%-*s ' % (w, r['file']) + ' '.join('%7s' % r[c] for c in cols[1:]))
    if a.csv:
        with open(a.csv, 'w', newline='', encoding='utf-8') as f:
            wr = csv.DictWriter(f, fieldnames=cols); wr.writeheader(); wr.writerows(rows)


if __name__ == '__main__':
    sys.exit(main())
