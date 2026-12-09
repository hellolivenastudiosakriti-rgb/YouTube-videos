# Edits (teaser, trailer, cut-downs), sound, music, voices, lexicon, continuity and Day-0 tests for Handoff 1.
# An edit row: (item, src, dur, lines, fx, note)  src = shot id | CARD id | BLACK | GFX ; lines = [(line_id, offset_s)]
# Offsets are from the start of that row; a line may run on over the next rows (OFF only). The checker proves the timing.

def R(item, src, dur, lines=(), fx=(), note='', trans='cut', speed='1.0', lb='2.39', vx=0.5, take='new', lcut=0.0, over='-'):
    # trans: how this row is joined FROM the previous row: cut | flash | whip | wipe | dissolve (Craft v2; no dips to black, MB2 rule 8)
    # speed: 1.0, a constant (1.3) or a ramp (1.0>2.2); never below 0.87 and never on an ON row
    # take: 'cont' = the same take as the last row with this src, continued in time (a cutaway sits between them)
    # lcut: seconds the ON voice of this row runs on under the next rows (L-cut); the timing check counts it
    # over: a card id typeset over the picture (chapter or credit line)
    # vx: centre of the 9:16 crop as a share of the frame width (vertical masters only); EDITORIAL corrects it from the chosen take
    return dict(item=item, src=src, dur=dur, lines=list(lines), fx=list(fx), note=note, trans=trans, speed=speed, lb=lb, vx=vx,
                take=take, lcut=lcut, over=over)

# ---------------- TEASER "प्रश्न" 90.0 s + 5 s disclaimer (Craft v2, 5 Dec night) ----------------
TEASER = [
    R('OPEN', 'BLACK', 0.5, fx=[('SFX_DICE_RATTLE', 0.0)], note='Hear first: two dice rattle in a closed hand on black.', lb='-'),
    R('the hand', 'TT-HALL-13', 2.0, note='Slow motion: the hand opens and the dice fly at the lens. Match cut on the dice.'),
    R('dice', 'TT-HALL-01', 2.5, fx=[('SFX_DICE', 2.1)], note='Slow-motion fall; land on the cut.'),
    R('early win', 'TT-HALL-02', 2.0, [('L01', 0.4)]),
    R('the hall', 'TT-HALL-12', 1.5, note='Scale: the whole sabha watches.'),
    R('the stake', 'TT-HALL-03', 3.4, [('L02', 0.3)], lcut=2.85, note='L-cut: his last words run on under the elders.'),
    R('elders', 'TT-HALL-04', 3.0, fx=[('W01', 2.5)], note='The kings half rise; the pillar wipe hands over to Shakuni.'),
    R('won', 'TT-HALL-05', 2.0, [('L03', 0.3)], trans='wipe', note='Music stops dead on the word.'),
    R('the question', 'TT-HALL-06', 3.6, [('L04', 0.4)], lcut=2.2, note='HERO. L-cut: her words run on over the five.'),
    R('the five', 'TT-HALL-11', 2.2, note='Her question lands on the five brothers.'),
    R('yourself or me', 'TT-HALL-06', 3.8, take='cont', note='Back on her, the same take: "स्वयं को, या मुझे?" Silence under her: only the lattice wind.'),
    R('no answer', 'TT-HALL-07', 3.0, [('L05', 0.3)], lcut=2.2, note='L-cut: his answer runs on over her.'),
    R('alone', 'TT-HALL-10', 2.2, note='She stands alone in the hall while he answers.'),
    R('cannot answer', 'TT-HALL-07', 2.6, take='cont', note='Back on him, the same take: he lifts his eyes on the last words.'),
    R('the pull', 'TT-HALL-14', 1.3, fx=[('SFX_CLOTH_PULL', 0.0)], note='B69: the pull, only a hand and the taut cloth (CANON_POLICY 4.1).'),
    R('stripped', 'TT-HALL-15', 1.2, note='B69: the five have thrown off their upper garments (CE 2.61.39) and cannot move.'),
    R('govinda', 'TT-HALL-16', 1.8, [('L12', 0.15)], note='B69: her cry, fully covered, both hands on her garment (CE 5.58.21); hard cut right after the cry (the take: 1.54 s, its last vowel held). No Krishna and no miracle on screen.'),
    R('card 1', 'CARD-1', 1.9, fx=[('SFX_SUB_HIT', 0.6)], lb='-', note='B69: 0.6 s of silence after her cry, then the boom; no black frame (MB2).'),
    R('the vow', 'TT-HALL-08', 7.4, [('L06', 0.3)], fx=[('SFX_CHEST_HIT', 6.6)], note='Hold. Fist to chest on the last word; smash to the card.'),
    R('card 2', 'CARD-2', 1.5, fx=[('SFX_SUB_HIT', 0.0)], lb='-'),
    R('armies', 'TT-FLD-01', 2.5, note='Letterbox opens to full 16:9 (scale). The camera dives into the dust.', lb='16:9'),
    R('grandsire', 'TT-FLD-02', 2.0, fx=[('SFX_CONCH_BHISHMA', 0.3)], trans='wipe', note='He rises out of the dust.'),
    R('the conch', 'TT-FLD-10', 1.5, note='Slow motion: the blast moves the dust.'),
    R('conches', 'TT-FLD-03', 2.0, fx=[('SFX_CONCH_PANCAJANYA', 0.1), ('SFX_CONCH_DEVADATTA', 0.5)]),
    R('card 3', 'CARD-3', 1.5, fx=[('SFX_SUB_HIT', 0.0)], lb='-'),
    R('bow slips', 'TT-FLD-04', 2.5, fx=[('SFX_HEARTBEAT', 0.0), ('SFX_BOW_DROP', 1.8)], note='Slow motion. Music drops to one drone.'),
    R('why fight', 'TT-FLD-05', 3.6, [('L07', 0.3)], lcut=3.4, note='L-cut: his question lands on Krishna.'),
    R('the answer', 'TT-FLD-06', 3.4, note='Krishna listens; the calm smile is the answer.'),
    R('light', 'TT-FLD-07', 3.5, [('L08', 0.3)], fx=[('SFX_RISER_LIGHT', 0.0)], note='The light flares white at the end.'),
    R('I am Time', 'TT-FLD-08', 3.5, [('L09', 0.2)], fx=[('SFX_SUB_SWELL', 0.5)], lb='16:9', trans='flash'),
    R('he rises', 'TT-FLD-09', 2.0, note='He lifts Gandiva; no release here.'),
    R('the draw', 'TT-FLD-11', 1.7, fx=[('SFX_BOW_DRAW', 0.0), ('SFX_BOW_TWANG', 1.4)], note='Slow motion: the string comes back; release into the flare.'),
    R('arrow', 'TT-WAR-14', 1.5, fx=[('SFX_ARROW_WHISTLE', 0.0)], trans='flash', speed='1.0>2.2', lb='16:9', note='The Mahendra arrow (B56): slow, then the ramp; cut on the white flash, before anything lands.'),
    R('title', 'TITLE', 4.0, [('L10', 3.05)], fx=[('SFX_TITLE_HITS_CHANT', 0.0), ('VOX_TITLE', 0.0)], lb='16:9', note='The title sung, drawn out (B68): मा… हा… भा… रत on silence, one drum hit and one letter on each syllable (र and त together). L10 starts as the word ends, over the held title, and runs on over the card (B44).'),
    R('release', 'CARD-5', 2.7, lb='-'),
    R('stinger', 'TT-NGT-03', 2.7, note='L10 ends over his eyes; the tear runs on "संजय?" and the teaser ends on the question (B69: no spoken meaning, L10 has it in the subtitle).'),
    R('disclaimer', 'DISC', 5.0, lb='-', note='Not counted in the 90 s.'),
]

# ---------------- TRAILER "यदाश्रौषम्" ~170 s + 5 s disclaimer (Craft v2, 5 Dec night) ----------------
TRAILER = [
    R('OPEN', 'BLACK', 1.0, fx=[('AMB_NIGHT_ROOM', 0.0), ('SFX_JACKAL', 0.4)], note='Hear first: lamp hiss and a far jackal on black.', lb='-'),
    R('the king', 'TT-NGT-02', 3.5, [('TL01', 0.4)]),
    R('his eyes', 'TT-NGT-03', 3.0, [('TL02', 0.2)], note='TL02 runs into Act I (L-cut).'),
    # ACT I - rise
    R('arena', 'TT-RISE-01', 3.0, [('TL03', 1.6)], lb='16:9'),
    R('the bow', 'TT-RISE-02', 3.0, fx=[('SFX_BOW_STRING', 0.5)]),
    R('the target', 'TT-RISE-03', 2.5, fx=[('SFX_ARROW_WHISTLE', 0.2), ('SFX_TARGET_HIT', 0.9)], note='Music hit on the strike; the target falls in slow motion.'),
    R('the bride', 'TT-RISE-04', 3.0),
    R('the empress', 'TT-RISE-07', 3.0, [('TL05', 0.3)], note='R1 quiet; it runs on over the hall.'),
    # ACT II - the dice
    R('the hall', 'TT-HALL-12', 2.5, lb='16:9', note='Scale first: the whole sabha; R1 ends over it.'),
    R('the hand', 'TT-HALL-13', 1.5, fx=[('SFX_DICE_RATTLE', 0.0)], note='Slow motion.'),
    R('dice', 'TT-HALL-01', 2.0, fx=[('SFX_DICE', 1.5)]),
    R('elders', 'TT-HALL-04', 2.0, fx=[('W01', 0.0)], note='The pillar wipe hands over to Shakuni.'),
    R('won', 'TT-HALL-05', 2.0, [('L03', 0.3)], trans='wipe', note='Music stops dead.'),
    R('alone', 'TT-HALL-10', 4.0, [('TL07', 0.3)], lb='16:9'),
    R('the five', 'TT-HALL-11', 2.7),
    R('the question', 'TT-HALL-06', 5.5, [('L04b', 0.3)], note='Hold. Start the take at the first dash.'),
    R('laughter', 'TT-HALL-09', 2.0, fx=[('WALLA_LAUGH', 0.2)], note='A courtier crosses the lens: body wipe into the vow.'),
    R('the vow', 'TT-HALL-08', 7.4, [('L06', 0.3)], fx=[('SFX_CHEST_HIT', 6.6)], trans='wipe', note='Hold.'),
    R('exile', 'TT-EXL-01', 3.0, note='Dust sweeps the lens at the end.'),
    R('arms', 'TT-EXL-03', 2.0, trans='wipe'),
    R('sand', 'TT-EXL-04', 2.0, [('TL09', 1.0)], note='R2 pre-laps under the sand.'),
    R('her eyes', 'TT-EXL-02', 4.5),
    # ACT III - gods and riddles
    R('the boar', 'TT-EXL-05', 2.5, [('TL10', 0.6)], fx=[('SFX_BOAR_CHARGE', 0.0)]),
    R('the hunter', 'TT-EXL-06', 2.5, fx=[('SFX_ARROWS_RAPID', 0.2)]),
    R('the gift', 'TT-EXL-07', 2.5, fx=[('SFX_RISER_LIGHT', 0.0)]),
    R('the lake', 'TT-EXL-08', 3.0, [('TL11', 0.5)]),
    R('he listens', 'TT-EXL-09', 2.0, [('TL12', 1.5)], note='TL12 pre-laps (hear, then see).'),
    R('the embassy', 'TT-EXL-12', 7.2, fx=[('SFX_SUB_SWELL', 0.5)], lb='16:9'),
    # ACT IV - Kurukshetra
    R('card A', 'CARD-A', 2.0, fx=[('SFX_SUB_HIT', 0.0)], lb='-'),
    R('armies', 'TT-FLD-01', 2.5, lb='16:9', note='The camera dives into the dust.'),
    R('grandsire', 'TT-FLD-02', 2.0, fx=[('SFX_CONCH_BHISHMA', 0.3)], trans='wipe'),
    R('the conch', 'TT-FLD-10', 1.5, note='Slow motion: the blast moves the dust.'),
    R('conches', 'TT-FLD-03', 1.5, fx=[('SFX_CONCH_PANCAJANYA', 0.1), ('SFX_CONCH_DEVADATTA', 0.4)]),
    R('bow slips', 'TT-FLD-04', 2.5, fx=[('SFX_HEARTBEAT', 0.0), ('SFX_BOW_DROP', 1.8)]),
    R('the answer', 'TT-FLD-06', 3.0),
    R('light', 'TT-FLD-07', 3.5, [('L08', 0.3)], fx=[('SFX_RISER_LIGHT', 0.0)]),
    R('I am Time', 'TT-FLD-08', 3.5, [('L09', 0.2)], lb='16:9', trans='flash'),
    R('he rises', 'TT-FLD-09', 2.0),
    R('the draw', 'TT-FLD-11', 2.0, fx=[('SFX_BOW_DRAW', 0.0), ('SFX_BOW_TWANG', 1.7)], note='Release into the flare.'),
    # WAR montage (music and sound only)
    R('arrow', 'TT-WAR-14', 1.5, fx=[('SFX_ARROW_WHISTLE', 0.0)], trans='flash', speed='1.0>2.2', lb='16:9', note='The Mahendra arrow (B56); cut on the white flash, before anything lands.'),
    R('volley', 'TT-WAR-12', 1.5, fx=[('SFX_VOLLEY', 0.0)], note='Day-0 V5 clip if it passes.'),
    R('arrow storm', 'TT-WAR-02', 1.5, fx=[('SFX_ARROW_CLOUD', 0.0)], trans='whip'),
    R('grandsire fights', 'TT-WAR-01', 1.5, fx=[('SFX_ARROWS_RAPID', 0.0)], speed='1.2'),
    R('elephants', 'TT-WAR-11', 2.0, fx=[('SFX_ELEPHANT_CHARGE', 0.0)], note='Slow motion.'),
    R('the wheel', 'TT-WAR-03', 2.0, lb='16:9', trans='whip'),
    R('wheel dash', 'TT-WAR-13', 1.0, fx=[('SFX_CHARIOT_RUN', 0.0)], speed='1.3', note='Wheel to wheel.'),
    R('the boy', 'TT-WAR-04', 1.5, speed='1.0>1.6'),
    R('night battle', 'TT-WAR-05', 1.5, lb='16:9', trans='whip'),
    R('the giant', 'TT-WAR-06', 2.0, fx=[('SFX_STONE_RAIN', 0.0)]),
    R('Karna draws', 'TT-WAR-08', 1.5, fx=[('SFX_BOW_DRAW', 0.0)]),
    R('Arjuna draws', 'TT-WAR-09', 1.5),
    R('maces', 'TT-WAR-10', 1.5, fx=[('SFX_MACE_CLASH', 0.6)], note='Slow-motion sparks; cut on the spark into total silence.'),
    # FINALE
    R('ten', 'TT-NGT-05', 5.2, [('TL15', 0.3)]),
    R('time', 'TT-NGT-06', 3.6, [('TL16', 0.3)], lcut=3.7, note='L-cut: "काल प्रजाओं का संहार करता है" runs on over the sunset.'),
    R('sunset', 'TT-WAR-07', 3.7, note='The lone chariot against the blood-orange sun.'),
    R('no hope', 'TT-NGT-04', 7.0, [('TL17', 0.3)], note='Hold. R3 broken, on screen.'),
    R('lamp out', 'TT-NGT-07', 2.5, fx=[('SFX_LAMP_OUT', 0.6)]),
    R('title', 'TITLE', 4.0, fx=[('SFX_TITLE_HITS', 0.0)], lb='16:9'),
    R('release', 'CARD-R', 2.0, lb='-'),
    R('stinger', 'TT-EXL-14', 8.5, [('TL19', 0.3)]),
    R('conch on black', 'BLACK', 1.5, fx=[('SFX_CONCH_FINAL', 0.0)], lb='-', note='After the last frame: black + one conch.'),
    R('disclaimer', 'DISC', 5.0, lb='-', note='Not counted in the runtime.'),
]

TRAILER_ALT = [
    ('TT-RISE-05 + TT-RISE-06 + TL04', 'Khandava: insert after the bride (adds about 7 s) if Day-0 C9 passes.'),
    ('TT-EXL-10 (+ TT-EXL-11)', 'Virata charge, music only, before the embassy (adds 3.5-6 s).'),
    ('TT-NGT-01 + TL20', 'Alternative prologue: the king pleads "मुझमें दोष मत ढूँढो" (replaces NGT-02).'),
    ('TT-EXL-13', 'Kunti before the chariot, under TL12 (1.1.120).'),
    ('TL18 over TT-NGT-07 + ember plate', 'Narrator line before the title (adds about 4 s).'),
    ('TL13 / TL14', 'Lament lines for the Gita and the war if the owner wants more of the king.'),
]

# ---------------- CUT-DOWNS ----------------
CUTS = {
    'TZ_60': ('Teaser 60 s (16:9)', [
        R('OPEN', 'BLACK', 0.5, fx=[('SFX_DICE', 0.1)], lb='-'),
        R('dice', 'TT-HALL-01', 2.4),
        R('the stake', 'TT-HALL-03', 6.5, [('L02', 0.3)]),
        R('won', 'TT-HALL-05', 2.0, [('L03', 0.3)]),
        R('the question', 'TT-HALL-06', 5.5, [('L04b', 0.3)]),
        R('no answer', 'TT-HALL-07', 7.5, [('L05', 0.3)]),
        R('the pull', 'TT-HALL-14', 1.3, fx=[('SFX_CLOTH_PULL', 0.0)]),
        R('stripped', 'TT-HALL-15', 1.2),
        R('govinda', 'TT-HALL-16', 1.8, [('L12', 0.15)]),
        R('the vow', 'TT-HALL-08', 7.8, [('L06', 0.3)]),
        R('armies', 'TT-FLD-01', 1.5, lb='16:9'),
        R('grandsire', 'TT-FLD-02', 2.0, fx=[('SFX_CONCH_BHISHMA', 0.1)]),
        R('bow slips', 'TT-FLD-04', 2.0, fx=[('SFX_HEARTBEAT', 0.0)]),
        R('light', 'TT-FLD-07', 3.5, [('L08', 0.3)]),
        R('I am Time', 'TT-FLD-08', 3.5, [('L09', 0.2)], lb='16:9'),
        R('he rises', 'TT-FLD-09', 1.5),
        R('title', 'TITLE', 3.5, [('L10', 2.5)], fx=[('SFX_TITLE_HITS', 0.0)], lb='16:9'),
        R('release', 'CARD-5', 3.2, lb='-'),
        R('stinger', 'TT-NGT-03', 2.8),
    ]),
    'TZ_30': ('Teaser 30 s (16:9)', [
        R('OPEN', 'BLACK', 1.0, fx=[('SFX_DICE', 0.3)], lb='-'),
        R('won', 'TT-HALL-05', 1.5, [('L03', 0.2)]),
        R('the question', 'TT-HALL-06', 5.5, [('L04b', 0.3)]),
        R('no answer', 'TT-HALL-07', 7.5, [('L05', 0.3)]),
        R('grandsire', 'TT-FLD-02', 1.5, fx=[('SFX_CONCH_BHISHMA', 0.0)]),
        R('light', 'TT-FLD-07', 4.0, [('L08', 0.3)]),
        R('I am Time', 'TT-FLD-08', 3.5, [('L09', 0.2)], lb='16:9'),
        R('he rises', 'TT-FLD-09', 2.0),
        R('title + soon', 'TITLE', 3.5, fx=[('SFX_TITLE_HITS', 0.0)], note='"जल्द" small under the title.', lb='16:9'),
    ]),
    'TZ_15': ('Teaser 15 s (16:9 and 9:16)', [
        R('the question', 'TT-HALL-06', 5.5, [('L04b', 0.3)], vx=0.6),
        R('I am Time', 'TT-FLD-08', 4.0, [('L09', 0.2)], lb='16:9'),
        R('he rises', 'TT-FLD-09', 2.0, vx=0.42),
        R('title + soon', 'TITLE', 3.5, fx=[('SFX_TITLE_HITS', 0.0)], lb='16:9'),
    ]),
    'TZ_V45': ('Teaser 45 s vertical 9:16 (Shorts, Reels)', [
        R('OPEN', 'BLACK', 0.5, fx=[('SFX_DICE', 0.1)], lb='-'),
        R('dice', 'TT-HALL-01', 2.5),
        R('won', 'TT-HALL-05', 2.0, [('L03', 0.3)], vx=0.58),
        R('the question', 'TT-HALL-06', 10.0, [('L04', 0.4)], vx=0.6),
        R('no answer', 'TT-HALL-07', 7.5, [('L05', 0.3)], vx=0.58),
        R('the vow', 'TT-HALL-08', 7.5, [('L06', 0.3)], vx=0.38),
        R('grandsire', 'TT-FLD-02', 2.0, fx=[('SFX_CONCH_BHISHMA', 0.0)], vx=0.6),
        R('bow slips', 'TT-FLD-04', 2.0, fx=[('SFX_HEARTBEAT', 0.0)]),
        R('I am Time', 'TT-FLD-08', 4.0, [('L09', 0.2)]),
        R('he rises', 'TT-FLD-09', 2.0, vx=0.42),
        R('title', 'TITLE', 3.0, fx=[('SFX_TITLE_HITS', 0.0)]),
        R('release', 'CARD-5', 2.0),
    ]),
    'TR_60': ('Trailer 60 s (16:9)', [
        R('the king', 'TT-NGT-02', 3.5, [('TL01', 0.4)]),
        R('the target', 'TT-RISE-03', 2.0, fx=[('SFX_TARGET_HIT', 0.6)]),
        R('won', 'TT-HALL-05', 2.0, [('L03', 0.3)]),
        R('the question', 'TT-HALL-06', 5.5, [('L04b', 0.3)]),
        R('the vow', 'TT-HALL-08', 7.5, [('L06', 0.3)]),
        R('the hunter', 'TT-EXL-06', 2.0),
        R('the embassy', 'TT-EXL-12', 2.5, lb='16:9'),
        R('card A', 'CARD-A', 1.5, fx=[('SFX_SUB_HIT', 0.0)], lb='-'),
        R('armies', 'TT-FLD-01', 2.5, lb='16:9'),
        R('light', 'TT-FLD-07', 4.0, [('L08', 0.3)]),
        R('I am Time', 'TT-FLD-08', 3.5, [('L09', 0.2)], lb='16:9'),
        R('arrow storm', 'TT-WAR-02', 2.0, fx=[('SFX_ARROW_CLOUD', 0.0)]),
        R('elephants', 'TT-WAR-11', 2.0),
        R('the wheel', 'TT-WAR-03', 2.0),
        R('the giant', 'TT-WAR-06', 2.0),
        R('Karna draws', 'TT-WAR-08', 1.5),
        R('Arjuna draws', 'TT-WAR-09', 1.5),
        R('maces', 'TT-WAR-10', 1.0, fx=[('SFX_MACE_CLASH', 0.6)]),
        R('ten', 'TT-NGT-05', 5.5, [('TL15', 0.3)]),
        R('title', 'TITLE', 4.0, fx=[('SFX_TITLE_HITS', 0.0)], lb='16:9'),
        R('release', 'CARD-R', 2.0, lb='-'),
    ]),
    'TR_30': ('Trailer 30 s (16:9)', [
        R('the question', 'TT-HALL-06', 5.5, [('L04b', 0.3)]),
        R('the vow', 'TT-HALL-08', 7.5, [('L06', 0.3)]),
        R('I am Time', 'TT-FLD-08', 3.5, [('L09', 0.2)], lb='16:9'),
        R('arrow storm', 'TT-WAR-02', 2.0),
        R('the giant', 'TT-WAR-06', 1.5),
        R('maces', 'TT-WAR-10', 1.0, fx=[('SFX_MACE_CLASH', 0.6)]),
        R('ten', 'TT-NGT-05', 5.5, [('TL15', 0.3)]),
        R('title', 'TITLE', 3.5, fx=[('SFX_TITLE_HITS', 0.0)], lb='16:9'),
    ]),
    'TR_15': ('Trailer 15 s (16:9 and 9:16)', [
        R('ten', 'TT-NGT-05', 5.5, [('TL15', 0.3)], vx=0.38),
        R('arrow storm', 'TT-WAR-02', 1.5),
        R('the giant', 'TT-WAR-06', 1.5),
        R('the wheel', 'TT-WAR-03', 1.5),
        R('maces', 'TT-WAR-10', 1.0, fx=[('SFX_MACE_CLASH', 0.6)]),
        R('title', 'TITLE', 3.0, fx=[('SFX_TITLE_HITS', 0.0)]),
        R('release', 'CARD-R', 1.0),
    ]),
    'TR_06': ('Bumper 6 s (YouTube ads)', [
        R('the question', 'TT-HALL-06', 3.5, [('L04c', 0.3)]),
        R('title', 'TITLE', 2.5, fx=[('SFX_TITLE_HITS', 0.0)]),
    ]),
    # B70 (the owner, 7 Dec): two scene teasers from the dice hall, every shot already in the teaser (W1 only)
    'TZ_PUKAR': ('Scene teaser "पुकार" 27.3 s (16:9): the dice, the loss, the pull, her cry', [
        R('OPEN', 'BLACK', 0.5, fx=[('SFX_DICE_RATTLE', 0.0)], lb='-'),
        R('the hand', 'TT-HALL-13', 2.0),
        R('dice', 'TT-HALL-01', 2.5, fx=[('SFX_DICE', 2.1)]),
        R('the stake', 'TT-HALL-03', 3.4, [('L02', 0.3)], lcut=2.85, note='He stakes her; his last words run on under the elders.'),
        R('elders', 'TT-HALL-04', 3.0, fx=[('W01', 2.5)]),
        R('won', 'TT-HALL-05', 2.0, [('L03', 0.3)], trans='wipe', note='The music stops dead on the word.'),
        R('alone', 'TT-HALL-10', 2.2, note='Dragged into the hall: she stands alone; the lament begins.'),
        R('the pull', 'TT-HALL-14', 1.3, fx=[('SFX_CLOTH_PULL', 0.0)], note='Only a hand and the taut cloth (CANON_POLICY 4.1).'),
        R('stripped', 'TT-HALL-15', 1.2),
        R('govinda', 'TT-HALL-16', 1.8, [('L12', 0.15)], note='Her cry; hard cut right after it. No Krishna and no miracle on screen.'),
        R('title', 'TITLE', 4.7, fx=[('SFX_TITLE_HITS_CHANT', 0.7), ('VOX_TITLE', 0.7)], lb='16:9', note='0.7 s of silence after her cry on the dark title card, then the sung title on its four hits (build_edit 1.7).'),
        R('release', 'CARD-5', 2.7, lb='-'),
    ]),
    'TZ_PRASHN': ('Scene teaser "प्रश्न" 38.9 s (16:9): her question, the elders\' silence, the vow', [
        R('OPEN', 'BLACK', 0.5, fx=[('SFX_DICE_RATTLE', 0.0)], lb='-'),
        R('dice', 'TT-HALL-01', 2.5, fx=[('SFX_DICE', 2.1)]),
        R('won', 'TT-HALL-05', 2.0, [('L03', 0.3)], trans='wipe', note='The music stops dead on the word.'),
        R('the question', 'TT-HALL-06', 3.6, [('L04', 0.4)], lcut=2.2, note='HERO, in silence: her shout lands on the five.'),
        R('the five', 'TT-HALL-11', 2.2),
        R('yourself or me', 'TT-HALL-06', 3.8, take='cont', note='Back on her: "स्वयं को… या… मुझे?", slow and separate.'),
        R('no answer', 'TT-HALL-07', 3.0, [('L05', 0.3)], lcut=2.2, note='The lament begins under his answer.'),
        R('alone', 'TT-HALL-10', 2.2),
        R('cannot answer', 'TT-HALL-07', 2.6, take='cont'),
        R('card 4', 'CARD-4', 2.4, fx=[('SFX_SUB_HIT', 0.6)], lb='-', note='"हर युद्ध एक प्रश्न से शुरू होता है।" 0.6 s of silence, then the boom.'),
        R('the vow', 'TT-HALL-08', 7.4, [('L06', 0.3)], fx=[('SFX_CHEST_HIT', 6.6)], note='The drums enter with him and hit on the fist.'),
        R('title', 'TITLE', 4.0, fx=[('SFX_TITLE_HITS_CHANT', 0.0), ('VOX_TITLE', 0.0)], lb='16:9', note='Smash from the fist to the sung title.'),
        R('release', 'CARD-5', 2.7, lb='-'),
    ]),
    # Instagram reels (Craft v2): built with --vertical; *V shots are native 9:16 twins, the rest are 9:16 crops at vx
    'TZ_RQ': ('Reel "प्रश्न" 30 s (9:16)', [
        R('OPEN', 'BLACK', 0.3, fx=[('SFX_DICE_RATTLE', 0.0)], lb='-'),
        R('the hand', 'TT-HALL-13V', 2.5, lb='-'),
        R('dice', 'TT-HALL-01', 2.5, fx=[('SFX_DICE', 2.1)], lb='-'),
        R('won', 'TT-HALL-05V', 2.0, [('L03', 0.3)], lb='-'),
        R('the question', 'TT-HALL-06V', 3.6, [('L04', 0.4)], lcut=2.2, lb='-'),
        R('the five', 'TT-HALL-11', 2.2, lb='-', vx=0.45),
        R('yourself or me', 'TT-HALL-06V', 3.8, take='cont', lb='-'),
        R('the vow', 'TT-HALL-08V', 7.4, [('L06', 0.3)], fx=[('SFX_CHEST_HIT', 6.6)], lb='-'),
        R('title', 'TITLE', 3.7, fx=[('SFX_TITLE_HITS', 0.0)], lb='-'),
        R('release', 'CARD-5', 2.0, lb='-'),
    ]),
    'TZ_RK': ('Reel "काल" 25 s (9:16)', [
        R('OPEN', 'BLACK', 0.3, fx=[('SFX_HEARTBEAT', 0.0)], lb='-'),
        R('bow slips', 'TT-FLD-04', 2.5, fx=[('SFX_BOW_DROP', 1.8)], lb='-', vx=0.55),
        R('why fight', 'TT-FLD-05', 3.6, [('L07', 0.3)], lcut=3.4, lb='-', vx=0.45),
        R('the answer', 'TT-FLD-06', 3.4, lb='-', vx=0.5),
        R('light', 'TT-FLD-07V', 3.5, [('L08', 0.3)], fx=[('SFX_RISER_LIGHT', 0.0)], lb='-'),
        R('I am Time', 'TT-FLD-08', 3.5, [('L09', 0.2)], trans='flash', lb='-', vx=0.5),
        R('the draw', 'TT-FLD-11V', 2.0, fx=[('SFX_BOW_DRAW', 0.0), ('SFX_BOW_TWANG', 1.7)], lb='-'),
        R('arrow', 'TT-WAR-14V', 1.5, trans='flash', speed='1.0>2.2', lb='-'),
        R('title', 'TITLE', 3.2, fx=[('SFX_TITLE_HITS', 0.0)], lb='-'),
        R('release', 'CARD-5', 1.5, lb='-'),
    ]),
    'TR_RW': ('Reel "युद्ध" 20 s (9:16)', [
        R('the conch', 'TT-FLD-10V', 1.6, fx=[('SFX_CONCH_BHISHMA', 0.0)], lb='-'),
        R('conches', 'TT-FLD-03', 1.5, fx=[('SFX_CONCH_PANCAJANYA', 0.1)], lb='-', vx=0.5),
        R('the draw', 'TT-FLD-11V', 2.0, fx=[('SFX_BOW_DRAW', 0.0), ('SFX_BOW_TWANG', 1.7)], lb='-'),
        R('arrow', 'TT-WAR-14V', 1.5, fx=[('SFX_ARROW_WHISTLE', 0.0)], trans='flash', speed='1.0>2.2', lb='-'),
        R('volley', 'TT-WAR-12', 1.5, fx=[('SFX_VOLLEY', 0.0)], lb='-', vx=0.5),
        R('elephants', 'TT-WAR-11', 1.6, fx=[('SFX_ELEPHANT_CHARGE', 0.0)], trans='whip', lb='-', vx=0.5),
        R('wheel dash', 'TT-WAR-13', 1.0, fx=[('SFX_CHARIOT_RUN', 0.0)], speed='1.3', lb='-', vx=0.6),
        R('the giant', 'TT-WAR-06', 1.5, fx=[('SFX_STONE_RAIN', 0.0)], trans='whip', lb='-', vx=0.5),
        R('Karna draws', 'TT-WAR-08', 1.3, lb='-', vx=0.55),
        R('Arjuna draws', 'TT-WAR-09', 1.3, lb='-', vx=0.45),
        R('maces', 'TT-WAR-10', 1.4, fx=[('SFX_MACE_CLASH', 0.6)], lb='-', vx=0.5),
        R('title', 'TITLE', 2.8, fx=[('SFX_TITLE_HITS', 0.0)], lb='-'),
        R('release', 'CARD-R', 1.0, lb='-'),
    ]),
}
CUT_TARGET = {'TZ_60': 60, 'TZ_30': 30, 'TZ_15': 15, 'TZ_V45': 45, 'TR_60': 60, 'TR_30': 30, 'TR_15': 15, 'TR_06': 6,
              'TZ_RQ': 30, 'TZ_RK': 25, 'TR_RW': 20, 'TZ_PUKAR': 27.3, 'TZ_PRASHN': 38.9}
VERTICAL_CUTS = ('TZ_V45', 'TZ_RQ', 'TZ_RK', 'TR_RW')

# ---------------- SOUND (ElevenLabs sound generation; reuse = file already made on 30 Nov, in the owner's SFX zip) ----------------
SFX_TAIL = 'High-end cinema sound design, clean, wide stereo, no music, no voices.'
SND = []
def snd(id_, typ, prompt, sec, reuse='NEW', loop=False, level='-24', seqs='', note=''):
    tail = SFX_TAIL if typ != 'WALLA' else 'High-end cinema sound design, clean, wide stereo, no music, indistinct, no clear words.'
    if typ == 'VOX':   # B68: a sung title, made with Eleven Music (el_capped.py music <id>), not a sound effect
        tail = 'Studio quality, clean, wide stereo, no other words.'
    SND.append(dict(id=id_, type=typ, prompt=prompt.rstrip('.') + '. ' + tail, sec=sec, loop='yes' if loop else 'no',
                    reuse=reuse, level_lufs=level, seqs=seqs, notes=note))
snd('AMB_HALL', 'AMB', 'Vast royal stone hall in the late afternoon: a soft airy room tone, faint rustle of silk, an occasional creak of a wooden seat, the soft hiss of distant oil lamps, nobody speaking', 20, 'SFX_AMB_ROOM_TONE (check)', True, '-30', 'SQ_HALL')
snd('AMB_CHAMBER', 'AMB', 'Quiet palace chamber: a soft wind through a carved wooden lattice window, faint distant birds, an intimate calm room tone', 20, 'NEW', True, '-30', 'SQ_HALL')
snd('AMB_PLAIN_DAWN', 'AMB', 'Vast open plain at dawn before a battle: steady wind, thousands of cloth banners flapping, distant horses snorting and harness jingling, a deep low hush', 20, 'SFX_AMB_KURU_DAWN', True, '-30', 'SQ_FIELD')
snd('AMB_NIGHT_ROOM', 'AMB', 'Small stone room at night: the soft hiss and flutter of one oil lamp flame, crickets outside, very quiet', 20, 'SFX_AMB_PALACE_NIGHT', True, '-32', 'SQ_NIGHT')
snd('AMB_ARENA', 'AMB', 'Huge open-air arena at noon: wind, banners flapping, the vast distant hush of a crowd holding its breath', 20, 'NEW', True, '-30', 'SQ_RISE')
snd('AMB_FIRE_RAIN', 'AMB', 'An enormous forest fire roaring in a heavy rainstorm, rain hissing into steam, deep rolling thunder, crackling wood', 20, 'SFX_FOREST_FIRE + new rain', True, '-28', 'SQ_RISE')
snd('AMB_MAYA', 'AMB', 'A grand crystal hall: soft lamp flames, gentle ripples in still pools, a faint shimmering airy tone', 20, 'NEW', True, '-32', 'SQ_RISE')
snd('AMB_ROAD_GREY', 'AMB', 'A dusty road outside an ancient city on a grey morning: low wind, shuffling footsteps on dust, distant birds', 20, 'NEW', True, '-30', 'SQ_EXILE')
snd('AMB_SNOW_WIND', 'AMB', 'High Himalayan slope: cold whistling wind through pines, fine snow hiss, vast silence', 20, 'SFX_AMB_HIMALAYA', True, '-30', 'SQ_EXILE')
snd('AMB_LAKE_DUSK', 'AMB', 'A still forest lake at dusk: gentle water lapping, crickets, frogs, a soft breeze in reeds', 20, 'NEW', True, '-32', 'SQ_EXILE')
snd('AMB_PLAIN_NOON', 'AMB', 'Open grazing plain at noon: dry wind, cattle lowing far away, insects', 20, 'NEW', True, '-30', 'SQ_EXILE')
snd('AMB_BATTLE_DAY', 'AMB', 'Ancient battlefield bed: distant clashing metal, far war drums, hooves, wind full of dust', 20, 'NEW', True, '-28', 'SQ_WAR')
snd('AMB_BATTLE_NIGHT', 'AMB', 'Night battle bed: crackling torches, distant clashing metal, elephants far away, wind', 20, 'SFX_TORCH + new', True, '-28', 'SQ_WAR')
snd('AMB_PLAIN_DUSK', 'AMB', 'Evening wind over a wide plain with distant hooves', 20, 'NEW', True, '-30', 'SQ_WAR (ALT)')
snd('SFX_DICE', 'SFX', 'Two small hard wooden nuts used as dice striking a polished hardwood board, one bounce and a short roll to rest, close and crisp, in a large stone hall with a long reverb tail', 3, 'SFX_DICE_CLACK / SFX_TRL_DICE_SLOW', seqs='SQ_HALL')
snd('SFX_DICE_RATTLE', 'SFX', 'Two small hard wooden nut dice rattled slowly in a closed hand, close and intimate, then released with a soft whoosh', 2, seqs='SQ_HALL')
snd('SFX_DICE_SWEEP', 'SFX', 'Long fingers sweeping two small wooden dice across polished wood: a soft dry slide and a click', 2, 'SFX_DICE_RATTLE (check)', seqs='SQ_HALL')
snd('SFX_DICE_CLICK', 'SFX', 'Two small wooden dice clicking together in a palm, intimate and close', 1.5, 'SFX_DICE_RATTLE (check)', seqs='SQ_HALL')
snd('SFX_CHEST_HIT', 'SFX', "A huge man's fist striking his own broad chest: a deep heavy thump with a short boom in a stone hall", 1.5, seqs='SQ_HALL')
snd('SFX_CLOTH_PULL', 'SFX', 'A long coarse cotton garment yanked hard through a big fist: one harsh fabric rasp and a fast swish of cloth sliding, close and dry, in a vast stone hall', 2, seqs='SQ_HALL', note='B69: under the hand insert HALL-14.')
snd('SFX_CONCH_BHISHMA', 'SFX', 'A huge natural seashell conch blown long and loud on an open battlefield at dawn: a deep, rough, powerful horn tone rising and holding, long open-air echo', 6, 'SFX_CONCH_BHISHMA', seqs='SQ_FIELD')
snd('SFX_CONCH_PANCAJANYA', 'SFX', 'A large milk-white seashell conch blown by a master: a clear, pure, ringing horn tone that swells majestically, long open-air echo', 6, 'SFX_CONCH_PANCAJANYA', seqs='SQ_FIELD')
snd('SFX_CONCH_DEVADATTA', 'SFX', 'A large seashell conch with a bright, brassy, piercing horn tone, blown hard, long open-air echo', 5, 'SFX_CONCH_DEVADATTA', seqs='SQ_FIELD')
snd('SFX_HEARTBEAT', 'SFX', 'A slow, deep, muffled human heartbeat, very low, as if heard from inside the chest', 6, 'SFX_HEARTBEAT', seqs='SQ_FIELD')
snd('SFX_BOW_DROP', 'SFX', 'A long heavy wooden bow falling onto wooden chariot floorboards: a hollow knock and one bounce', 2, seqs='SQ_FIELD')
snd('SFX_RISER_LIGHT', 'SFX', 'A slow cinematic riser of air and shimmering high harmonics growing into a vast bright roar, like a dawn exploding', 6, 'SFX_SUN_BLAZE / SFX_VISHVARUPA', seqs='SQ_FIELD;SQ_EXILE')
snd('SFX_SUB_SWELL', 'SFX', 'A deep sub-bass swell rising and blooming, felt more than heard', 4, 'SFX_PRESSURE_BOOM', seqs='SQ_FIELD;SQ_EXILE')
snd('SFX_BOW_DRAW', 'SFX', 'A great horn-and-wood bow drawn slowly to full tension: deep creaking wood and a stretching twisted string', 3, 'SFX_BOW_DRAW', seqs='SQ_FIELD;SQ_RISE;SQ_WAR')
snd('SFX_BOW_TWANG', 'SFX', 'A powerful longbow releasing: a deep string twang and the fast whoosh of a heavy arrow leaving', 2, 'SFX_GANDIVA_TWANG', seqs='SQ_FIELD')
snd('SFX_BOW_STRING', 'SFX', 'A huge stiff bow bent and strung in one swift motion: a groan of wood and the sharp snap of the string seating', 2, seqs='SQ_RISE')
snd('SFX_ARROW_WHISTLE', 'SFX', 'A single arrow whistling upward, fast and away', 1.5, seqs='SQ_RISE')
snd('SFX_TARGET_HIT', 'SFX', 'An arrow striking a small golden metal target: a bright ringing clink, then the target falling and spinning through the air', 2.5, seqs='SQ_RISE')
snd('SFX_THUNDER', 'SFX', 'A massive close thunderclap and rolling thunder over a burning forest in heavy rain', 5, 'SFX_THUNDER_CLEAR', seqs='SQ_RISE')
snd('SFX_ARROWS_RAPID', 'SFX', 'A master archer shooting in rapid succession: a fast rhythm of bowstring twangs and arrow whooshes', 4, seqs='SQ_RISE;SQ_EXILE;SQ_WAR')
snd('SFX_JACKAL', 'SFX', 'A single jackal howling far away in the night, lonely', 3, seqs='SQ_NIGHT')
snd('SFX_LAMP_OUT', 'SFX', 'A small oil-lamp flame guttering and going out with a tiny soft puff, then silence', 2, seqs='SQ_NIGHT')
snd('SFX_BOAR_CHARGE', 'SFX', 'A huge wild boar charging through deep snow: heavy thundering hooves, snorting breath, crunching snow', 3, seqs='SQ_EXILE')
snd('SFX_TWO_ARROWS', 'SFX', 'Two arrows striking a heavy animal at the same instant, a double thud, then a heavy body falling into deep snow', 2, seqs='SQ_EXILE')
snd('SFX_CHARIOT_RUN', 'SFX', 'An ancient war chariot racing past: galloping horses, rattling wooden wheels with bronze rims, creaking harness', 5, 'SFX_CHARIOT_ROLL', seqs='SQ_EXILE;SQ_WAR')
snd('SFX_ARROW_CLOUD', 'SFX', 'Thousands of arrows in the air at once: a rising, swelling whistle like a storm wind', 4, 'SFX_ARROW_VOLLEY', seqs='SQ_WAR')
snd('SFX_SHIELD_HAIL', 'SFX', 'Thousands of arrows striking raised wooden and hide shields like heavy hail, a dense drumming patter', 3, seqs='SQ_WAR')
snd('SFX_WAR_DRUMS_FAR', 'SFX', 'Huge ancient war drums beating a slow heavy rhythm far across a battlefield', 6, seqs='SQ_WAR')
snd('SFX_STONE_RAIN', 'SFX', 'A shower of heavy stones falling from the sky onto armour and earth, thudding and clattering', 4, seqs='SQ_WAR')
snd('SFX_MACE_CLASH', 'SFX', 'Two huge iron maces colliding at full force: a massive deep metallic clang with a ringing tail and a burst of grinding sparks', 2.5, 'SFX_MACE_CLASH', seqs='SQ_WAR')
snd('SFX_ELEPHANT_CHARGE', 'SFX', 'A line of war elephants charging: heavy footfalls shaking the ground and one loud trumpet call', 5, 'SFX_ELEPHANT_TRUMPET + new', seqs='SQ_WAR')
snd('SFX_VOLLEY', 'SFX', 'Hundreds of bows drawn together creaking, then all released at once in one huge snap and whoosh of arrows', 4, 'SFX_ARROW_VOLLEY (check)', seqs='SQ_WAR')
snd('SFX_EMBER_CRACKLE', 'SFX', 'A soft crackle of glowing embers and a low warm wind, intimate and quiet', 8, seqs='SQ_GFX')
snd('SFX_SUB_HIT', 'SFX', 'A huge deep cinematic impact boom with a long dark tail', 3, 'SFX_TRL_BRAAM / SFX_TRL_SUBDROP', seqs='EDIT')
snd('SFX_TITLE_HITS', 'SFX', 'Five massive ceremonial drum hits, evenly spaced about half a second apart and all within the first 2.5 seconds, each deeper and bigger than the last, the fifth with a long thunderous tail', 6, seqs='EDIT', note='One hit per syllable म-हा-भा-र-त; the title letters appear on the hits.')
snd('VOX_TITLE', 'VOX', 'One deep, powerful male voice sings a single word, Mahabharat, slowly and grandly, every syllable stretched long (Maa, haa, bhaa, raat), like an ancient Indian temple chant on three notes in the manner of a Vedic recitation: it rises on bhaa, holds the last syllable long and lets it fall away. Only a low tanpura drone under the voice and a vast stone temple reverb; no drums, no other instruments, no choir', 7, level='-16', seqs='EDIT', note='B68: the title sung, drawn out, in the spirit of the old films the owner showed; our own tune (three Vedic tones), no melody, words or recording taken from any film or serial. Made by el_capped.py music VOX_TITLE --plan (the word in the plan lines).')
snd('SFX_TITLE_HITS_CHANT', 'SFX', 'Four massive ceremonial drum hits on the four syllables of the sung title, about a second apart, each deeper and bigger than the last, the fourth with a long thunderous tail', 6, seqs='EDIT', note='B68: rebuilt by the Brain from the first hit of SFX_TITLE_HITS, on the syllables of VOX_TITLE (0.10, 1.05, 2.00, 2.75 s); the letters म, हा, भा, then र and त together, appear on the hits.')
snd('SFX_CONCH_FINAL', 'SFX', 'One single colossal seashell conch blast in total silence, raw and close, with a vast echo', 4, 'SFX_CONCH_FAR (check)', seqs='EDIT')
snd('SFX_REVERSE_WHOOSH', 'SFX', 'A soft reverse whoosh that sucks into a hard cut', 1.5, 'SFX_TRL_WHOOSH', seqs='EDIT')
snd('WALLA_LAUGH', 'WALLA', 'Two deep male voices laughing loudly and mockingly in a large stone hall, one booming, one cold', 3, 'NEW', level='-26', seqs='SQ_HALL', note='Exception to the SFX tail: voices wanted, no words.')
SND.append(dict(id='W01', type='WALLA', prompt='TTS chorus (see lines.csv W01): three or four elder voices say "धिक्… धिक्…" softly and overlapping; pan them apart; -30 LUFS.',
                sec=2.5, loop='no', reuse='NEW (TTS)', level_lufs='-30', seqs='SQ_HALL', notes='CE 2.58.38 dhig dhig.'))

# ---------------- MUSIC (our own AI music: Flow Music first, ElevenLabs Music by hand as the option; instrumental only) ----------------
# The reference reels taught craft only; no music, sample or track of any other creator is ever used.
MUS_TAIL = 'instrumental, no vocals, no lyrics'
MUS = []
def cue(id_, edit, a_item, a_off, b_item, b_off, prompt, note=''):
    MUS.append(dict(id=id_, edit=edit, in_item=a_item, in_off=a_off, out_item=b_item, out_off=b_off, prompt=prompt, notes=note))
cue('TZ-M1', 'TEASER', 'the hand', 0.0, 'won', 2.0,
    'Dark, tense Indian cinematic underscore: a low tanpura drone, one deep frame drum beating like a slow heartbeat, sparse plucked rudra veena notes and a creeping low string ostinato that tightens and climbs over 17 seconds, then stops dead; 17 seconds; ' + MUS_TAIL, 'Hard stop on "जितम्!". Then 10 s of silence under Draupadi.')
cue('TZ-M2', 'TEASER', 'no answer', 0.0, 'card 2', 1.5,
    'Grave, aching Indian cinematic cue: a solo sarangi lament over a low drone for 12 seconds, rising in tension and stopping dead; 2 seconds of silence; then deep dhol and nagara drums enter and build in power for 7 seconds into one massive hit with a long tail; 24 seconds; ' + MUS_TAIL,
    'B69: the lament runs on under the pull and stops dead on her cry; silence on card 1 until its boom; the drums enter with the vow and hit on the fist.')
cue('TZ-M3', 'TEASER', 'armies', 0.0, 'title', 4.0,
    'Epic Indian war anthem: thunderous dhol, nagara and pakhawaj, low brass and a driving string ostinato rising for 9 seconds; a sudden drop to a single drone for 10 seconds; then a vast swell of strings, brass and shimmering cymbals rising to a blinding peak for 12 seconds; ending on five huge separate drum hits with a long tail; 36 seconds; ' + MUS_TAIL,
    'Drop on "bow slips"; the swell peaks on the release flash (arrow) and is cut clean there: the title is sung after it on its own four hits (VOX_TITLE, SFX_TITLE_HITS_CHANT; B68), so the take\'s end hits are not used.')
cue('TZ-M4', 'TEASER', 'release', 0.0, 'stinger', 2.7,
    'A single low tanpura drone with a faint high bowed shimmer, still and ominous, fading to nothing; 6 seconds; ' + MUS_TAIL,
    'B69: under the release card and the stinger (5.4 s); the pack cut of the 10 s take is trimmed to it.')
cue('TR-M1', 'TRAILER', 'OPEN', 0.0, 'his eyes', 3.0,
    'Hushed dark Indian underscore: a low tanpura drone, a faint bansuri breath and a deep soft frame-drum pulse; 8 seconds; ' + MUS_TAIL)
cue('TR-M2', 'TRAILER', 'arena', 0.0, 'the hall', 1.0,
    'Bright, rising Indian heroic cue: a sitar arpeggio and a soaring bansuri melody over warm strings and tabla, building to a joyful peak at 7 seconds, then settling into a soft wistful sarangi line with strings for the last 8 seconds; 15 seconds; ' + MUS_TAIL, 'Peak on the target strike.')
cue('TR-M3', 'TRAILER', 'the hall', 0.0, 'won', 2.0,
    'Tense percussive Indian cue: a deep low drone with one slow frame-drum heartbeat for 3 seconds, then tabla and pakhawaj ticking like rolling dice over tightening strings, stopping dead at 10 seconds; 10 seconds; ' + MUS_TAIL, 'Hard stop on "जितम्!".')
cue('TR-M4', 'TRAILER', 'laughter', 0.0, 'her eyes', 4.5,
    'Anguished Indian cue: a low drone, then a crying shehnai over slow heavy dhol for 10 seconds, falling into a lonely sarangi lament for 11 seconds; 21 seconds; ' + MUS_TAIL, 'Under the vow, the exile and R2.')
cue('TR-M5', 'TRAILER', 'the boar', 0.0, 'the embassy', 7.2,
    'Mystical Indian cue: rudra veena and santoor shimmer over a deep drone, a slow rising pulse, a sudden hush at 8 seconds for a riddle, then a vast luminous swell of strings and low brass for the last 9 seconds; 20 seconds; ' + MUS_TAIL)
cue('TR-M6', 'TRAILER', 'card A', 0.0, 'maces', 0.6,
    'Epic Indian war cue: a huge hit, then thunderous dhol, nagara and pakhawaj with low brass rising for 9 seconds; a drop to a single heartbeat drone for 6 seconds; a blinding swell of strings and brass for 11 seconds; then a relentless driving battle rhythm with brass stabs and string runs for 20 seconds that stops dead; 46 seconds; ' + MUS_TAIL, 'Stops dead on the mace spark.')
cue('TR-M7', 'TRAILER', 'ten', 0.5, 'release', 2.0,
    'Elegy: a solo sarangi lament over a tanpura drone for 20 seconds, the lament breaking, then silence, then five huge drum hits and a long dark tail; 28 seconds; ' + MUS_TAIL, 'Silence under the stinger; one conch on black ends it.')

# ---------------- VOICES (library names only; no voice_id anywhere) ----------------
VOX = [
    # id, character, age, timbre, pace, range, divine/human, family, processing, candidates, status, settings
    ('VAI', 'Vaishampayana (narrator)', '60s', 'warm, clear, calm baritone', 'measured', 'calm to grave', 'human', 'narrators', 'none', 'Aakash Aryan - Calm and Professional', 'LOCKED', 'stability 0.35, style 0.35, speed 0.90'),
    ('KRISHNA', 'Krishna', 'ageless (40s)', 'deep, vast, calm, terrifying', 'slow', 'serene to vast', 'divine', 'divine', 'divine echo: three soft echoes (60, 110, 170 ms) and a light low lift; no pitch change', 'Rudra - Intense Documentary Narrator', 'LOCKED', 'owner 7 Dec (B74): K-2 on the audition page; for Handoff 1 it replaces the 1 Dec #3 voice (Arjun - Soothing Audiobook Narration, kept in the account); model eleven_v3, stability 0.50, similarity 0.80, with a direction tag; pauses tightened to the slots; a local cast row wins'),
    ('DHR_C', 'Dhritarashtra (old)', '90', 'deep, rasping, trembling, cracked', 'slow, breaking', 'self-pity, dread, grief', 'human', 'elders', 'close mic; small dry room; no reverb', 'Old Blind King B - Designed', 'LOCKED', 'model eleven_v3; stability 0.50, similarity 0.80 (as auditioned: take 5, owner 5 Dec, B44). Voice Design from a text description, no real person. Not picked, kept in the account: Old Blind King A and C - Designed, Nazir Qureshi - Senior Matured Narrator, Dr. Sahni'),
    ('SNJ_B', 'Sanjaya', '63', 'calm, low, steady, clear', 'measured', 'compassion, gravity', 'human', 'narrators', 'small room', 'Brain pick B87: Sanjay - Mature Hindi Storyteller (alt Dr. Sahni); owner to confirm', 'AUDITION', 'B87 take S2-2: eleven_v3, stability 0.50, similarity 0.80, a direction tag; small-room echo; 5.3 s'),
    ('SHK_B', 'Shakuni', '60', 'soft, silky, nasal edge, amused', 'slow, playful', 'amusement, triumph', 'human', 'sly', 'dry, close', 'Kabir R - Thriller & Suspenseful Narrator', 'LOCKED', 'stability 0.40, similarity 0.80, style 0.30 (as auditioned)'),
    ('YUD_D', 'Yudhishthira', '36', 'warm, gentle, noble baritone', 'measured', 'composure to hollow shame', 'human', 'royals', 'hall reverb light', 'Viraj - Calm Devotional Narrator', 'LOCKED', 'stability 0.40, similarity 0.80, style 0.30 (as auditioned)'),
    ('DRP_C', 'Draupadi', '35', 'low, rich, steady alto with steel', 'measured', 'controlled fury, dignity', 'human', 'women', 'chamber, dry', 'Riya Rao – Epic Mythology Narration', 'LOCKED', 'stability 0.40, similarity 0.80, style 0.30 (as auditioned); L12 temp take: the owner\'s pick D-A (B74), eleven_v3 with a direction tag, a scream with tears'),
    ('BHS_C', 'Bhishma', '85+', 'deep, slow, grave, aged but strong', 'slow', 'gravity, shame', 'human', 'elders', 'hall reverb light; heavy treatment on L05 (B74): a semitone and a half down with formants, chest bass, light echo', 'Shardul K – Hindu Mythology Storyteller', 'LOCKED', 'stability 0.40, similarity 0.80, style 0.30 (as auditioned); L05 temp take: the owner\'s pick S-A (B74), eleven_v3 with a direction tag'),
    ('BHM_D', 'Bhima', '35', 'huge, booming, rough bass', 'fast when angry', 'laughter to fury', 'human', 'warriors', 'hall reverb; heavy treatment on L06 (B74): two semitones down with formants, chest bass, soft clip, light echo', 'Taksh - Powerful & Commanding Voice', 'LOCKED', 'stability 0.40, similarity 0.80, style 0.30 (as auditioned); L06 temp take: the owner\'s pick B-A (B74), eleven_v3 with a direction tag, a roar then thunder'),
    ('ARJ_H', 'Arjuna', '48', 'strong, clear, emotional baritone', 'medium', 'grief to resolve', 'human', 'warriors', 'open air, light', 'Vikram - Gripping Documentary Host', 'LOCKED', 'stability 0.40, similarity 0.80, style 0.30 (as auditioned)'),
    ('DUR_D', 'Duryodhana', '48', 'proud, cold, rich baritone', 'slow, certain', 'contempt, certainty', 'human', 'royals', 'hall reverb light', 'Brain pick B87: Shivank S - Dramatic Documentary Voice (alt Devrath - Mature & Deep Mythology); owner to confirm', 'AUDITION', 'B87 take D1-2: eleven_v3, stability 0.50, similarity 0.80, a direction tag; light hall; 5.0 s'),
    ('DHA_A', 'The Yaksha (Dharma)', 'ageless', 'deep, cavernous, slow', 'very slow', 'riddling calm', 'divine', 'divine', 'cave reverb, -2 semitones, slight doubling', 'Brain pick B87: Guru - Rich, Bass Hindi Voice (alt Neel - Deep & Dramatic Mythology Voice); owner to confirm', 'AUDITION', 'B87 take Y1-2: eleven_v3, stability 0.50, similarity 0.80, a direction tag; then -2 semitones (formants kept), tempo 0.82, 18 ms doubling, cave echo; 4.0 s'),
    ('X_KINGS', 'Elders walla (dhig dhig)', '60-80', 'two or three old male voices', '-', 'disgust, shame', 'human', 'elders', 'pan apart, -30 LUFS', 'Old Blind King A - Designed; Old Blind King C - Designed', 'LOCKED', 'model eleven_v3; stability 0.50, similarity 0.80 (B66: the two Voice Design takes not picked for Dhritarashtra, no real person; one take each, panned apart)'),
]

# ---------------- LEXICON (respelling that makes TTS / STT behave) ----------------
LEX = [
    ('jitam', 'जितम्', 'जि-तम्', 'Sanskrit "won"; short final m; subtitle "जीत लिया!"'),
    ('kalo asmi', 'कालोऽस्मि', 'कालोस्मि', 'avagraha silent; "kaalo-smi"'),
    ('lokaksayakrt', 'लोकक्षयकृत्', 'लोक-क्षय-कृत्', 'three parts; final t short'),
    ('lokon', 'लोकों', 'लो-कों', 'worlds, never "लोगों" (people): all three L09 takes of 6 Dec were heard as लोगों'),
    ('pravrddhah', 'प्रवृद्धः', 'प्रवृद्-धह', 'visarga as a soft h'),
    ('dharmaksetre', 'धर्मक्षेत्रे', 'धर्म-क्षेत्रे', '-'),
    ('kuruksetre', 'कुरुक्षेत्रे', 'कुरु-क्षेत्रे', '-'),
    ('kim akurvata', 'किमकुर्वत', 'किम-कुर्वत', 'not "किमकुरवत"'),
    ('Sanjaya', 'संजय', 'सन्-जय', '-'),
    ('Saubala', 'सौबल', 'सौ-बल', 'Shakuni (son of Subala)'),
    ('Pancali', 'पांचाली', 'पान्-चाली', 'Draupadi'),
    ('Govinda', 'गोविंद', 'गो-विन्द', '-'),
    ('Krishna', 'कृष्ण', 'कृष्-ण', 'readback heard "ख्रिश्न" before: always STT-check'),
    ('Krishnaa', 'कृष्णा', 'कृष्-णा', 'Draupadi\'s name; long final a'),
    ('Keshava', 'केशव', 'के-शव', '-'),
    ('Dhananjaya', 'धनंजय', 'धनन्-जय', '-'),
    ('Arjuna', 'अर्जुन', 'अर्-जुन', '-'),
    ('Yudhishthira', 'युधिष्ठिर', 'युधिश्-ठिर', '-'),
    ('Duryodhana', 'दुर्योधन', 'दुर्-यो-धन', '-'),
    ('Pandava', 'पाण्डव', 'पांडव', 'use पांडवों in TTS'),
    ('Shakuni', 'शकुनि', 'श-कुनि', '-'),
    ('Draupadi', 'द्रौपदी', 'द्रौ-पदी', '-'),
    ('dyuta', 'द्यूत', 'द्यूत', 'dice game'),
    ('ekavastra', 'एक-वस्त्रा', 'एक-वस्-त्रा', 'one garment'),
    ('aksauhini', 'अक्षौहिणी', 'अक्-षौ-हिणी', 'cards only'),
    ('Shiva', 'शिव', 'शिव', '-'),
    ('Indra', 'इंद्र', 'इन्-द्र', '-'),
    ('sukshma', 'सूक्ष्म', 'सूक्-ष्म', '"dharma is subtle"'),
    ('kalyani', 'कल्याणी', 'कल्-याणी', 'not used in v1 lines; kept for retakes'),
    ('prajaon', 'प्रजाओं', 'प्र-जाओं', '-'),
    ('samhara', 'संहार', 'सन्-हार', '-'),
    ('anyatra', 'अन्यत्र', 'अन्-यत्र', 'narrator line ALT'),
    ('prithvi', 'पृथ्वी', 'पृथ्-वी', 'Yaksha'),
    ('dhik', 'धिक्', 'धिक्', 'walla; short and dry'),
    ('Mahabharata', 'महाभारत', 'म-हा-भा-रत', 'five beats for the title hits'),
    ('Kashi?', '-', '-', 'placeholder row removed in v1.1'),
]
LEX = [x for x in LEX if x[1] != '-']

# ---------------- CONTINUITY (one row per scene) ----------------
CONT = [
    # scene, place, time, light, weather, cast (costume ids), screen direction, props and counts, grade
    ('HALL', 'LOC_DYUTA_SABHA', 'late afternoon', 'sun shafts through crystal arches, lamp smoke, amber', 'clear', 'YUD_D BHM_D ARJ_D NAK_D SAH_D SHK_B DUR_C KRN_C BHS_C DRO_C VID_B DRP_C', 'Pandavas LEFT facing right; Kauravas + elders RIGHT facing left; board centre', 'two dice; one board; golden seats', 'HALL_AMBER'),
    ('ANTAHPURA', 'LOC_ANTAHPURA', 'late afternoon', 'patterned lattice light from screen-right', 'clear', 'DRP_C', 'she faces LEFT (toward the hall)', 'lattice window; messenger only as a soft shoulder', 'HALL_AMBER'),
    ('FIELD', 'LOC_KURU_PLAIN', 'grey dawn to sunrise', 'sun rising screen-right behind the Kauravas; Pandava faces lit', 'thin mist, dust', 'KRISHNA ARJ_H BHS_D', 'Pandavas LEFT facing right; Kauravas RIGHT facing left; Krishna in front of Arjuna', 'four white horses per chariot; ape banner; palm banner with five stars; conchs are seashells', 'FIELD_DAWN'),
    ('VISION', 'LOC_KURU_PLAIN', 'sunrise', 'white-gold light from screen-right only on Arjuna', 'wind', 'ARJ_H', 'light comes from the RIGHT', 'no other figure reacts', 'FIELD_VISION'),
    ('NIGHT', 'LOC_DHR_CHAMBER', 'night (after the war)', 'one clay lamp between them; huge shadows', 'still', 'DHR_C SNJ_B', 'king LEFT facing right; Sanjaya RIGHT facing left', 'one lamp; dark plain ceiling', 'NIGHT_EMBER'),
    ('ARENA', 'LOC_SVAYAMVARA_ARENA', 'noon', 'hard sun, crisp shadows', 'clear', 'ARJ_C DRP_A', 'Arjuna shoots up-right; Draupadi walks RIGHT', 'one bow; one device with one aperture; one golden target; five arrows', 'RISE_NOON'),
    ('KHANDAVA', 'LOC_KHANDAVA', 'dusk', 'firelight under black clouds', 'storm rain to steam', 'ARJ_D KRS_A', 'both face RIGHT toward the forest', 'two chariots; one discus', 'KHANDAVA_DUSK'),
    ('MAYA', 'LOC_MAYA_SABHA', 'evening', 'hundreds of lamps, reflections', 'still', 'DRP_B', 'she turns LEFT', 'crystal floor reflection', 'MAYA_GOLD'),
    ('EXILE', 'LOC_HASTINAPURA_GATE', 'grey morning', 'flat overcast', 'dust', 'YUD_D BHM_D ARJ_D NAK_D SAH_D DRP_C DHM_A (all in black deerskin)', 'procession walks RIGHT', 'kusha grass; sand in Arjuna\'s fist', 'EXILE_GREY'),
    ('INDRAKILA', 'LOC_INDRAKILA', 'cold clear day', 'blue-white snow light; golden glow of the hunter', 'falling snow', 'ARJ_E SHV_A', 'Arjuna LEFT, hunter RIGHT', 'one boar; two arrows at once', 'HIMALAYA_COLD'),
    ('LAKE', 'LOC_DVAITA_LAKE', 'dusk', 'pale sky reflected in still water', 'mist', 'YUD_E BHM_D ARJ_E NAK_D SAH_D', 'brothers LEFT, crane RIGHT over the water', 'four lying, one kneeling; one crane', 'LAKE_DUSK'),
    ('VIRATA', 'LOC_VIRATA_PLAINS', 'noon', 'hard sun, dust', 'clear', 'ARJ_G UTR_A', 'chariot races RIGHT; Kuru host faces LEFT', 'four horses; ape banner; white cattle', 'VIRATA_NOON'),
    ('EMBASSY', 'LOC_HASTINAPURA_COURT', 'morning', 'high clerestory light, then golden-white light from Krishna', 'still', 'KRS_B BHS_C DRO_C VID_B SNJ_B (KUN_D ALT)', 'Krishna centre from behind; four seers RIGHT', 'two arms on Krishna; kings shield eyes', 'EMBASSY_LIGHT'),
    ('REFUSAL', 'LOC_HASTINAPURA_COURT', 'morning', 'cool clerestory light', 'still', 'DUR_D', 'Duryodhana faces LEFT', 'lion-footed throne', 'COURT_COLD'),
    ('WAR_DAY', 'LOC_KURU_PLAIN', 'midday to afternoon', 'harsh sun through dust', 'dust', 'BHS_D ABH_A KRN_E ARJ_H', 'Pandavas aim/move RIGHT; Kauravas LEFT', 'four horses per chariot; banners: ape, palm, elephant-rope', 'WAR_DUST'),
    ('WAR_NIGHT', 'LOC_KURU_PLAIN', 'night', 'thousands of lamps and torches', 'smoke', 'GHT_A', 'Ghatotkacha above, army below', 'plain dark sky', 'WAR_NIGHT'),
    ('TITLES', 'GFX_PLATE', '-', 'molten gold on black', '-', '-', 'centre empty for type', 'no text in the plate', 'TITLE_GOLD'),
]

# ---------------- DAY-0 TESTS ----------------
DAY0 = [
    # id, platform, account, shot, tests, pass condition, if pass, if fail, updates
    ('V1', 'Vids', 'W1', 'TT-HALL-01', 'Charging: what a 6 s clip costs; whether refused or failed takes cost seconds; download naming', 'Ledger shows exact seconds per clip; failed takes logged', 'Use the measured cost in CAPACITY_T', 'Recompute budgets before any other spend', 'c (Vids s per clip), r'),
    ('V2', 'Vids', 'W1', 'TT-HALL-06', '12 s length; identity and lips in the last third', 'Face, garment and words hold to the end', 'Key ON shots may be 10-12 s on Vids', 'Split L04 at the first dash into two 8 s clips', 'max key-shot length L'),
    ('V3', 'Vids', 'W1', 'TT-HALL-07', 'Hindi speech and lip-sync on Vids; STS on top', 'STT matches at least 10 of 11 words; lips match after STS', 'All ON rows stay on Vids', 'ON rows of HALL, FIELD, NIGHT, EXILE move to Flow Omni 1.2 in the same accounts (about 990 credits, CAPACITY_T)', 'ON route'),
    ('V4', 'Vids', 'W1', 'TT-HALL-04', 'Three named elders in one frame', 'Bhishma, Drona and Vidura recognisable against their plates', 'Keep three-person frames', 'Max two named faces per frame; split HALL-04 into two shots', 'faces per frame'),
    ('V5', 'Vids', 'W3', 'TT-WAR-12', 'Combat filter on Vids', 'Generates without refusal; no gore', 'SQ_WAR stays on Vids', 'SQ_WAR moves to Flow Omni 1.2 (about 564 credits, CAPACITY_T)', 'war route'),
] + [
    ('C%d' % (i + 1), 'Flow Omni 1.2', 'W%d' % (1 + i % 4), sid, what, 'Counts, faces and physics right in at least one take; the last third clean', 'Keep the take; the shot stays as designed', 'Soften twice, then use the fallback in the shot\'s risk column', 'r and u for action; combat wording')
    for i, (sid, what) in enumerate([
        ('TT-WAR-02', 'arrow cloud onto shields'), ('TT-WAR-03', 'formation turning like a wheel, top-down'),
        ('TT-WAR-04', 'chariot charge into a crowd'), ('TT-WAR-05', 'night battle under lamps'),
        ('TT-WAR-06', 'giant in the night sky, stone rain'), ('TT-WAR-10', 'mace impact with sparks'),
        ('TT-WAR-11', 'elephant charge in slow motion'), ('TT-WAR-13', 'wheel dash at ground level'),
        ('TT-RISE-05', 'fire, rain and steam against an arrow canopy'), ('TT-RISE-03', 'arrow through an aperture, target falls'),
        ('TT-EXL-05', 'boar charge, two arrows at once'), ('TT-EXL-06', 'glowing hunter swallowing arrows'),
        ('TT-EXL-12', 'divine light from a figure; seers vs kings'), ('TT-FLD-08', 'Kala: the form of fire over the plain, the hosts streaming into its mouths (B73)'),
        ('TT-FLD-04', 'bow slipping from a hand, slow motion'), ('TT-FLD-03', 'two men blowing conchs on a chariot'),
        ('TT-EXL-11', 'a whole army falling asleep'), ('TT-FLD-01', 'aerial over two armies')])
] + [
    ('C1v', 'Vids', 'W3', 'TT-WAR-02', 'Same as C1 on Vids (platform comparison)', 'As C1', 'Pick the better platform for war', '-', 'war route'),
    ('C5v', 'Vids', 'W3', 'TT-WAR-06', 'Same as C5 on Vids', 'As C5', 'Pick the better platform', '-', 'war route'),
    ('K1', 'Flow Omni 1.2', 'W2', 'TT-EXL-07', 'Camera craft: rising spiral around a figure in falling light', 'Face, bow and costume hold through the whole spiral; no morphing', 'Keep MV_SPIRAL', 'Revert EXL-07 to the old crane up (shot_design fallback)', 'spiral route'),
    ('K2', 'Flow Omni 1.2', 'W3', 'TT-HALL-02', 'Camera craft: rack focus during a spoken word (focus on the face for the word, then to the dice)', 'Lips sync and the focus pull happens after the word', 'Keep LF_RACK in ON shots', 'Use a static frame without the focus pull', 'rack-focus rule'),
    ('K3', 'Flow Omni 1.2', 'W4', 'TT-NGT-05', 'Camera craft: lateral drift past a soft foreground flame (parallax) while he speaks', 'Parallax reads; the face and lips stay stable', 'Keep MV_DRIFT', 'Creep-in instead', 'drift rule'),
    ('K4', 'Flow Omni 1.2', 'W1', 'TT-HALL-09', 'Camera craft: Dutch angle held for the whole clip', 'The tilt stays about ten degrees and does not level out', 'Keep AN_DUTCH', 'Tilt in the edit (rotate 8 degrees and crop) instead', 'dutch rule'),
    ('C10v', 'Vids', 'W3', 'TT-RISE-03', 'Same as C10 on Vids', 'As C10', 'Pick the better platform', '-', 'spectacle route'),
    # Craft v2 (5 Dec night): hidden joins, native slow motion, arrow-cam and native 9:16 (Flow Omni 1.2 credits, one take each)
    ('K5', 'Flow Omni 1.2', 'W3', 'TT-WAR-14', 'The Mahendra arrow (B56): a POV riding behind one burning arrow that bursts into a net of fire-coloured arrows at dusk', 'One burning arrow first, then many; the first arrow keeps its shape; no figure in the sky; white flash before anything lands', 'Keep WAR-14 in the trailer, the teaser and the war reel', 'Drop WAR-14: the draw flashes straight into the title (teaser) or the volley (trailer)', 'arrow-cam route'),
    ('K6', 'Flow Omni 1.2', 'W2', 'TT-FLD-11', 'Slow-motion ECU: the string drawn and released, ending in a white flare', 'One string, one arrow, five fingers; true slow motion; the flare covers the frame in the last second', 'Keep the flash joins', 'Use FLD-09 alone; the edit makes the white frames', 'flash joins'),
    ('K7', 'Flow Omni 1.2', 'W2', 'TT-FLD-01', 'Join out: the aerial dives into dust that fills the frame in the last second', 'The dust covers the whole frame for at least 6 frames', 'Keep the dust wipes (FLD-01, EXL-01)', 'Hard cut; take the dust ending out of the prompt', 'element-wipe rule'),
    ('K8', 'Flow Omni 1.2', 'W1', 'TT-HALL-09', 'Join out: a courtier crosses close to the lens (body wipe) in the last second', 'The body covers the whole frame for at least 6 frames; the three faces before it stay right', 'Keep the body and pillar wipes (HALL-09, HALL-04)', 'Hard cut; take the crossing out of the prompt', 'body-wipe rule'),
    ('K9', 'Flow Omni 1.2', 'W1', 'TT-HALL-06V', 'Native 9:16: the hero ON shot composed for a tall frame', 'Face, garment and all 15 words hold to the end in 9:16', 'Make the 9:16 twins for the reels', 'Reels use 9:16 crops of the 16:9 masters only (no twins)', 'reel route'),
    ('K10', 'Flow Omni 1.2', 'W1', 'TT-HALL-13', 'Slow-motion hand: the fingers open and two dice fly at the lens', 'Five fingers, three rings, exactly two dice; true slow motion', 'Keep the hand as the first picture of the teaser', 'Open on HALL-01 as in v1', 'slow-motion hands'),
]

GRADES = {
    'HALL_AMBER': 'warm amber highlights, deep brown-black shadows, gold kept rich, skin natural; slight haze',
    'FIELD_DAWN': 'cool grey-blue shadows, warm orange sun rim; dust lifted; contrast medium',
    'FIELD_VISION': 'highlights bloom to white-gold; shadows lift; slight halation',
    'NIGHT_EMBER': 'near-black with one warm lamp key; crushed blacks kept with detail; grain +',
    'RISE_NOON': 'bright, clean, saturated silk colours; crisp shadows',
    'KHANDAVA_DUSK': 'orange fire against blue-black storm; steam white',
    'MAYA_GOLD': 'gold and crimson, glittering reflections; soft highlights',
    'EXILE_GREY': 'desaturated grey-brown; skin kept warm; low contrast',
    'HIMALAYA_COLD': 'blue-white snow; warm gold only on the hunter',
    'LAKE_DUSK': 'pale lilac sky, green-black trees, silver water',
    'VIRATA_NOON': 'hot ochre dust, white cattle, blue sky',
    'EMBASSY_LIGHT': 'neutral morning, then white-gold bloom from the centre',
    'COURT_COLD': 'cool neutral, black-gold costume dominant',
    'WAR_DUST': 'bleached ochre dust, hard contrast, bronze and blood-orange accents',
    'WAR_NIGHT': 'orange torchlight over blue-black; sparks',
    'WAR_SUNSET': 'blood-orange sun, black silhouettes',
    'TITLE_GOLD': 'core #FFB23F, edge #8A4B12, void #050505',
}
