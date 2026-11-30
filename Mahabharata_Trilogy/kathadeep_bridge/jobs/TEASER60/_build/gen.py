import sys, os, csv, re
sys.path.insert(0, '/home/user/YouTube-videos/Mahabharata_Trilogy/04_Production/tools')
import mbx
from shots import S
import look_india as L
OUT = '/home/user/YouTube-videos/Mahabharata_Trilogy/kathadeep_bridge/jobs/TEASER60'
os.makedirs(OUT + '/prompts/frames', exist_ok=True); os.makedirs(OUT + '/prompts/video', exist_ok=True); os.makedirs(OUT + '/refs', exist_ok=True)
chars, looks, groups, extras, creatures = mbx.load_cast()
locs = mbx.load_locations()
for _k, _v in L.LOC.items():
    locs.setdefault(_k, {})['dna'] = _v
TAIL = ("One single continuous shot showing one moment; ultra hyper-realistic cinematic film still from a colossal-budget live-action "
        "Indian mythological epic: real skin with pores, real hair, real silk, gold, pearls, carved sandalwood and sandstone, motivated natural light, "
        "deep atmosphere and three planes of depth, anamorphic lens, subtle film grain, full-bleed 16:9, NO black bars, no split screen, no text or writing anywhere. "
        + L.INDIA + ". " + L.NOT_ROMAN + ".")
OBJ = {
 'OBJ_DICE': ('पासे', 'dark wrinkled vibhītaka-nut dice, natural nut shells polished by use, finger-sized, no dots or numbers painted on them (default design; Captain to confirm)', 'CE 2.53–58 (game); material not stated in CE'),
 'OBJ_DICE_BOARD': ('द्यूत-पट', 'a dark polished hardwood gaming board set into a low platform in the centre of the hall, carved border of vines, worn smooth in the middle', 'design (CE gives no board)'),
 'OBJ_FIRE_ALTAR': ('यज्ञ-वेदी', 'a great square fire altar of fired bricks laid in courses, waist high, ghee ladles and kuśa grass around it', 'CE 1.155'),
 'OBJ_CONCH_BHISHMA': ('भीष्म का शंख', 'a large white natural seashell conch, ridged spiral, slightly yellowed with age, a gold band at the mouth — never metal', 'CE 6.23.12'),
 'OBJ_GANDIVA': ('गांडीव', 'a very large recurved composite bow of dark horn and wood with gold inlay bands, a thick twisted string; always this exact design', 'CE 1.216; 4.38'),
}
OBJ.update(L.OBJ)
def who(cid):
    if cid in L.CHAR:
        return who0(cid)[0], L.CHAR[cid]
    return who0(cid)
def who0(cid):
    if cid in looks:
        l = looks[cid]; return f"{chars.get(l['char'],{}).get('name',l['char'])} — {l['name']} ({l['age']})", mbx.look_dna(l, chars)
    if cid in extras: return extras[cid]['type'], extras[cid]['dna']
    if cid in creatures: return creatures[cid]['name'], creatures[cid]['dna']
    if cid in OBJ: return OBJ[cid][0], OBJ[cid][1]
    return cid, ''
# shots.csv (KathaDeep columns)
rows = [dict(shot='T00', adhyay='teaser', script_lines='', kind='MU', speaker='', speaker_hi='', text='disclaimer card (Legal/DISCLAIMERS.md §1)', source='', frame='GFX', frame_status='', est_s=5, start='-0:05', music='silence', note='before 0:00; not counted in 60 s'),
        dict(shot='T01', adhyay='teaser', script_lines='', kind='MU', speaker='', speaker_hi='', text='black; first bounce of a die', source='', frame='GFX', frame_status='', est_s=1.0, start='0:00.0', music='silence', note='SFX_TRL_DICE_SLOW')]
t = 1.0
off_lines = {'T02': 'DHR_C (OFF): धर्मक्षेत्रे कुरुक्षेत्रे समवेता युयुत्सवः। मामकाः पाण्डवाश्चैव किमकुर्वत संजय॥ (CE 6.23.1) — runs over T02–T05'}
def fix(t):
    for a, b in L.FRAME_FIX:
        t = t.replace(a, b)
    return t
for (sid, row, tclip, kind, spk, spk_hi, text, src, refs, loc, gen, scr, mus, frame, motion, sound) in S:
    note = off_lines.get(sid, '')
    rows.append(dict(shot=sid, adhyay='teaser', script_lines=tclip, kind=kind, speaker=spk, speaker_hi=spk_hi, text=text, source=src,
                     frame=f'prompts/frames/{sid}.txt', frame_status='todo', est_s=scr, start=f'{int(t//60)}:{t%60:04.1f}', music=mus,
                     note=(f'Vids {gen} s; refs: ' + ', '.join(refs + [loc]) + (('; ' + note) if note else ''))))
    t += scr
    reflist = refs + [loc]
    order = ', '.join(f'{["first","second","third","fourth"][i]} attached picture = {r}' for i, r in enumerate(reflist[:4]))
    names = [who(r)[0] for r in refs]
    fr = (f"refs: {', '.join(reflist)}\n\n"
          f"Use the attached pictures only for the faces, skin tones, hair, costumes, objects and the place ({order}); compose a NEW shot. "
          f"{fix(frame)} {TAIL}\n")
    open(f'{OUT}/prompts/frames/{sid}.txt', 'w', encoding='utf-8').write(fr)
    say = ''
    if kind == 'ON':
        say = f' He says exactly, once, in Hindi: "{text}" Everyone else stays silent.' if spk not in ('DRP_C',) else f' She says exactly, once, in Hindi: "{text}" Everyone else stays silent.'
    vi = (f"duration: {gen} s · 1080p · Vids Omni (Animate) · start frame = frames/{sid}_start.png\n\n"
          f"Start from this exact picture; faces, skin tones, costumes, objects and the place stay exactly as in it. One continuous shot, no cuts. "
          f"{motion}{say} Sound: {sound}; no bells, no music, no narrator, no subtitles, no text on screen.\n")
    open(f'{OUT}/prompts/video/{sid}.txt', 'w', encoding='utf-8').write(vi)
for sid, text, s_, n in [('T21', 'GFX: महाभारत — molten-gold title (TRAILER_BIBLE §6) + Flow Music choir', 4.0, ''), ('T22', 'GFX: भाग १ — प्रतिज्ञा और सभा · जल्द · समीक्षित संस्करण (Critical Edition) पर आधारित', 2.5, 'VAI_A (OFF): जो यहाँ है, वही अन्यत्र है; जो यहाँ नहीं, वह कहीं नहीं। (CE 1.56.33)')]:
    rows.append(dict(shot=sid, adhyay='teaser', script_lines='', kind='MU' if not n else 'OFF', speaker='VAI_A' if n else '', speaker_hi='वैशंपायन' if n else '', text=text, source='CE 1.56.33' if n else '', frame='GFX', frame_status='', est_s=s_, start=f'{int(t//60)}:{t%60:04.1f}', music='title', note=n))
    t += s_
assert abs(t - 60) < 0.01, t
with open(f'{OUT}/shots.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.DictWriter(f, list(rows[0].keys())); w.writeheader(); w.writerows(rows)
# character / assets lists
used = []
for s in S:
    for r in s[8]:
        if r not in used: used.append(r)
cb = ['# TEASER60 — character bible (Captain: Kathadeep mein pehle se bana ho to bataiye)\n',
      'Har pātra: pehle **portrait** (chehra, chest-up) → Captain OK → `characters/LOCKED/<ID>_portrait.png`; phir **full-body costume** → OK → `<ID>_full.png`. Har frame mein portrait attach. Chehra hamesha ke liye locked.\n',
      '| ID | Kaun | Teaser shots | Kathadeep mein? |', '|---|---|---|---|']
shots_of = lambda r: ', '.join(s[0] for s in S if r in s[8])
for r in used:
    if r in looks or r in extras or r in creatures:
        cb.append(f'| `{r}` | {who(r)[0]} | {shots_of(r)} | ? |')
cb.append('\n*Kṛṣṇa ka chehra (Viṣṇu / Rāma ka locked chehra, Kathadeep) is teaser mein nahi dikhta — T19 mein sirf aakaash. Trailer mein `KRS_C` ke liye wahi chehra.*\n')
for r in used:
    if r in looks:
        n, dna = who(r)
        cb.append(f'\n## `{r}` — {n}\n**Portrait prompt**\n```text\nUltra hyper-realistic portrait of {dna}. Chest-up, three-quarter view, eyes to camera, neutral dark warm-grey background, soft motivated key light from one side, real skin with pores and fine lines, real hair, real silk and gold; photorealistic still from a colossal-budget live-action Indian mythological epic. {L.INDIA}. {L.NOT_ROMAN}; full-bleed, no text.\n```\n**Full-body costume prompt** (portrait attach karke)\n```text\nUse the attached picture only for the face; full-body standing view, front, of the same person: {dna}. Plain dark warm-grey studio background, even soft light, every costume detail, ornament and weapon clearly visible; photorealistic. {L.INDIA}. {L.NOT_ROMAN}; no text.\n```')
    elif r in extras or r in creatures:
        n, dna = who(r)
        cb.append(f'\n## `{r}` — {n}\n```text\nUltra hyper-realistic reference: {dna}; several varied individuals, full body, real Indian faces and materials, plain dark background. {L.INDIA}. {L.NOT_ROMAN}; no text.\n```')
open(f'{OUT}/character_bible.md', 'w', encoding='utf-8').write('\n'.join(cb) + '\n')
ab = ['# TEASER60 — assets & places bible (ek baar lock, hamesha wahi)\n',
      '**Niyam:** jo jagah ek baar ban gayi, wahi har baar — har frame mein us jagah ka **master plate** attach. Pehle har jagah ke 3 plate: wide master, reverse angle, aur ek detail (pillar / khidki / farsh). Saare `refs/places/<LOC>_<a|b|c>.png`. Vastu bhi ek baar lock: `refs/objects/<OBJ>.png`.\n',
      '## Jagahen\n']
for r in []: pass
places = []
for s in S:
    if s[9] not in places: places.append(s[9])
for p in places:
    l = locs[p]
    ab.append(f"### `{p}` — {l.get('name', '')}\nTeaser: {', '.join(s[0] for s in S if s[9] == p)}\n```text\nUltra hyper-realistic establishing plate, no people in the foreground: {l['dna']}. Grand, larger than life, colossal-budget Indian production design, unmistakably ancient Indian architecture. {L.NOT_ROMAN}; motivated natural light; three planes of depth; full-bleed 16:9, NO black bars, no text, no modern objects.\n```\n*Reverse angle (b) aur detail (c): wahi prompt + \"reverse angle of the same place\" / \"close detail of the same place\", plate (a) attach.*\n")
ab.append('## Vastuen\n')
for r in used:
    if r in OBJ:
        ab.append(f"### `{r}` — {OBJ[r][0]} · {OBJ[r][2]}\n```text\nUltra hyper-realistic product-style reference of {OBJ[r][1]}; on a dark cloth, soft studio light, every detail sharp, no text.\n```\n")
open(f'{OUT}/assets_bible.md', 'w', encoding='utf-8').write('\n'.join(ab) + '\n')
print(len(S), 'shots;', len(used), 'refs;', len(places), 'places; total', t)
