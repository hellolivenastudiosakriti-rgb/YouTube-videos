# Shot register for Handoff 1. Shoot units (SEQ) are generated once; the teaser, trailer and cut-downs pull from them.
# Frames: Flow image mode (free). Motion: Vids Animate (primary, W1-W4) or Flow Omni 1.2 (GFX, Day-0 C-tests, overflow).
# Screen direction (CE 6.20.5): Pandavas screen-LEFT facing right; Kauravas screen-RIGHT facing left. Same rule in the dice hall.
# Entity tags in [BRACKETS] are asset ids: in Flow type them as @mentions / attach the plate; in Vids attach the image and delete the bracket.

FRAME_TAIL = ("One single continuous shot showing one moment; a photographic frame from the grandest large-budget live-action "
              "Indian historical epic ever filmed, shot on a large-format digital cinema camera with spherical prime lenses: "
              "monumental scale and limitless craft in every set, costume, chariot and ornament, rich in fine detail; true-to-life skin with "
              "visible pores, fine lines and natural unevenness, real hair with loose strands, hand-woven silk and cotton with "
              "creases, dust and frayed edges, hammered gold and bronze with wear, weathered carved stone; light motivated by a "
              "visible source with natural falloff into shadow, volumetric light in atmospheric haze, gentle lens vignette, fine 35 mm "
              "film grain, rich cinematic colour with deep contrast; full-bleed 16:9, no black bars, no split screen, no text or writing anywhere. "
              "Authentic ancient Indian epic design only: no Roman or Greek helmets, armour, capes or white marble columns, no European "
              "plate mail, swords or racing chariots, no Mughal court dress, no airbrushed or plastic skin, no neon laser beams, no shiny "
              "plastic jewellery. Ancient royal India, no modern objects.")
OPENING = ("Start from this exact picture; every face, costume, object and the number of people stay exactly as in it. "
           "One continuous shot, no cuts.")
LOOK = ("Photographic live-action realism at 24 frames per second with natural motion blur; bodies, cloth and hair "
        "move with real weight; no sudden jumps; every face, costume, the set, the light direction and the colour stay "
        "exactly as in the start picture so it joins the neighbouring shots seamlessly.")

def frame(desc):
    return desc.strip().rstrip('.') + '. ' + FRAME_TAIL

def ts(a, b):
    return '[00:%02d-00:%02d]' % (a, b)

def motion(sec, b1, b2, cam, sound, split=None):
    s = split or sec // 2
    return (f"{OPENING} {ts(0, s)} {b1}. {ts(s, sec)} {b2}. {cam}. {LOOK} Sound: only {sound}; no voices, no speech. "
            "No bells, no music, no narrator, no subtitles, no text.")

def dialogue(who, to, voice, line, gesture, cam, amb, she=False, beat='', beat_sound=''):
    """beat: a wordless reaction right after the line (B38: only where the CE gives it); beat_sound: its sound."""
    p, q = ('She', 'her') if she else ('He', 'his')
    after = f"right after the line {beat}" if beat else f"after the line {q} mouth closes"
    snd = f"only {q} voice, {beat_sound} and {amb}" if beat_sound else f"only {q} voice and {amb}"
    return (f"{OPENING} {who} speaks {to} in {voice}, in clear slow Hindi, lips moving in exact sync. {p} says exactly: "
            f"\"{line}\" {gesture}. {p} says nothing else; {after}. Everyone else stays silent with "
            f"closed lips. {cam}. Sound: {snd}; no music. {LOOK} No bells, no narrator, no subtitles, no text.")

S = []
def shot(id_, seq, scene, kind, refs, frame_desc, mot, sec, takes, plat, grade, cont, qc, risk='low', speaker='-', line='-',
         amb='-', fx='-', cut='', speed='1.0', trans='cut', notes='', frame_id=None, hero=False, alt=False):
    S.append(dict(shot=id_, seq=seq, scene=scene, kind=kind, speaker=speaker, line=line, frame_id=frame_id or ('F-' + id_),
                  refs=refs, frame_prompt=frame(frame_desc) if frame_desc else '', motion_prompt=mot, sec=sec, takes=takes,
                  platform_hint=plat, sound_amb=amb, sound_fx=fx, cut=cut or ('0.3-%.1f' % (sec - 0.3)), speed=speed,
                  transition=trans, grade_tag=grade, continuity=cont, qc=qc, risk=risk, notes=notes, hero=hero, alt=alt))

def L(lid):
    from kit_lines import L as LINES
    return next(x['text_hi'] for x in LINES if x['id'] == lid)

HALL_LIGHT = ("low-key chiaroscuro light: hard slanting late-afternoon sunbeams fall from high screen-right through arches of rock "
              "crystal into drifting lamp smoke as visible shafts with fine gold dust glittering in them, warm amber bounce rising from "
              "the polished floor, small flames of "
              "brass oil lamps on the pillars, deep falloff into shadow between the pillars")
HALL_PLACE = ("the colossal dice hall [LOC_DYUTA_SABHA], its towering pillars sheathed in beaten gold and lapis lazuli under arches "
              "of rock crystal and gem-set ceilings")   # Grand Look (B59); CE 2.51.17-19
HALL_CONT = "Dice hall, late afternoon, sun shafts screen-right to left; Pandavas screen-left facing right, Kauravas screen-right facing left"
COURT = ("the sunken gaming court in the centre of the hall, a square court three steps below the hall floor, its polished stone "
         "floor inlaid with gold lines around a dark carpet, the low dark gaming board in the middle of the carpet")   # B82: one court in every frame
BOARD_PLAY = ("only two players sit at the board, face to face across it: the king on the screen-left side, the Gandhara prince on the "
              "screen-right side; nobody sits at the corners of the board")   # B82, owner: rows 5-6 changed the seats
BOARD_EMPTY = ("the gaming board in the middle of the court lies empty with only the two dice on it, and nobody sits at it or near it")   # B82, owner: rows 16 and 19 showed new players
KINGS_DRESS = ("in draped silk of many colours, bare-chested under their upper cloths, with gold crowns, collars and armlets")   # B47: name the garments, or the model dresses kings in Mughal court coats

# ======================= SQ_HALL (Vids, W1) =======================
shot('TT-HALL-01', 'SQ_HALL', 'S1 the throw', 'AC', 'OBJ_DICE;OBJ_DICE_BOARD;LOC_DYUTA_SABHA',
     "Extreme macro close-up, 100 mm macro lens, of two dark wrinkled vibhitaka-nut dice [OBJ_DICE] tumbling in mid-air a hand's "
     "breadth above a dark polished hardwood gaming board with a carved vine border [OBJ_DICE_BOARD], a single slanting "
     "late-afternoon sunbeam cutting through drifting lamp smoke and lighting the two dice gold, behind them a soft dark blur of "
     "golden pillars and brass lamps in " + HALL_PLACE,
     motion(6, "the two dice tumble slowly through the sunbeam in slow motion, turning over and over", "the two dice strike the board, bounce once and roll to rest side by side, a puff of fine dust rising into the sunbeam", "Very slow push-in", "two dice striking and rolling on wood, a faint airy hall tone"),
     6, 3, 'Vids W1', 'HALL_AMBER', HALL_CONT + '; two dice', 'exactly two dice; vine-carved board; sunbeam present; dice land and stop', 'low',
     amb='AMB_HALL', fx='SFX_DICE@3.0', notes='Slow-motion place 1 of 4. Day-0 test V1.', hero=True)
shot('TT-HALL-02', 'SQ_HALL', 'S1 the throw', 'ON', 'SHK_B;OBJ_DICE;OBJ_DICE_BOARD;LOC_DYUTA_SABHA',
     "Medium close-up, 50 mm lens, of the lean Gandhara prince [SHK_B] seated on the carpet on the screen-right side of the low gaming board "
     "[OBJ_DICE_BOARD] in " + COURT + ", facing screen-left, his long fingers with silver rings resting beside two dice [OBJ_DICE] on the board, a "
     "thin smile; behind him, out of focus, the three steps of the court rising to the hall floor, golden pillars of " + HALL_PLACE + " and kings on the rising tiers of the screen-right gallery; no throne, no raised platform and no stairway behind him; " + HALL_LIGHT,
     dialogue('The lean Gandhara prince', 'to the king across the board', 'a soft, silky, triumphant voice of a man of about sixty', L('L01'),
              'He sweeps the two dice toward himself with his long ringed fingers', 'Gentle slow push-in', 'the dice sliding on wood',
              beat='the corner of his mouth curls slowly into a thin, wicked half-smile that reaches his eyes, and one short, low chuckle '
                   'escapes through his nose, lips closed',
              beat_sound='that one soft chuckle'),
     6, 3, 'Vids W1', 'HALL_AMBER', HALL_CONT + '; Shakuni right of board', 'Shakuni face (pale, hooked nose, grey pointed beard); two dice; says one word; silver rings',
     speaker='SHK_B', line='L01', amb='AMB_HALL', fx='SFX_DICE_SWEEP@2.5',
     notes='The half-smile and the chuckle come from CE 2.54.11, where Saubala says the word as if laughing (B38). B89: out of teaser v3 (one Jitam only, row 7); kept as an alternate.', alt=True)
shot('TT-HALL-03', 'SQ_HALL', 'S1 the throw', 'ON', 'YUD_D;BHM_D;ARJ_D;LOC_DYUTA_SABHA',
     "Medium close-up, 50 mm lens, of the king [YUD_D] seated on the carpet on the screen-left side of the low gaming board in " + COURT + ", exactly opposite the Gandhara prince, facing screen-right, "
     "his golden-fair face hollow and pale, eyes lowered to the board, bare-headed with no crown and no jewellery at all, in his white silk with its gold border; behind him, softly out of focus, his giant "
     "brother [BHM_D] seated on the carpet gripping his knees and his bearded archer brother [ARJ_D] with his short neat black beard and lowered eyes, both bare-headed and without jewellery; behind them the three steps of the court and the kings on the screen-left tiers; golden pillars of "
     + HALL_PLACE + "; " + HALL_LIGHT,
     dialogue('The king', 'to the Gandhara prince across the board', 'a quiet, hollow, broken voice of a man of about thirty-six', L('L02'),
              'He lifts his eyes to the Gandhara prince on the last word', 'Gentle slow push-in', 'a faint airy hall tone'),
     10, 3, 'Vids W1', 'HALL_AMBER', HALL_CONT + '; Yudhishthira left of board', 'Yudhishthira face (golden-fair, full beard), bare-headed, no gold on him or his brothers (B69: ornaments lost at the dice, CE 2.58.9-10); two brothers behind out of focus; 9 words exact',
     speaker='YUD_D', line='L02', amb='AMB_HALL', risk='med: if words drift, trim to "ऐसी पांचाली को दाँव पर लगाता हूँ, सौबल।"')
shot('TT-HALL-04', 'SQ_HALL', 'S2 the hall reacts', 'AC', 'BHS_C;DRO_C;VID_B;X_KINGS;LOC_DYUTA_SABHA',
     "Wide shot, 35 mm lens, of the elders' dais on the screen-right side of " + HALL_PLACE + ": a broad low platform of polished "
     "stone, one step high, with a row of separate tall carved golden lion-thrones, each with a red cushion and a footstool; on "
     "the first throne, nearest the centre of the hall, the very tall white-bearded grandsire [BHS_C] sitting upright with sweat "
     "on his brow and his eyes closed, on the next throne the dark wiry teacher [DRO_C] with his face turned aside, and on the "
     "next the slender counsellor [VID_B] holding his head in both hands with his face lowered; behind them along the raised "
     "gallery about thirty kings [X_KINGS] " + KINGS_DRESS + ", each on his own golden seat, half-rising with shocked faces; every "
     "elder and king sits on his own seat, never on steps (the attached crowd plate shows only how the kings dress); "
     + HALL_LIGHT,
     motion(6, "the kings rise half out of their seats and lean toward each other with raised hands", "the white-bearded grandsire stays perfectly still with closed eyes while the counsellor slowly rocks with his head in his hands", "Slow track left along the dais", "rustling silk and creaking wooden seats in a large stone hall"),
     6, 2, 'Vids W1', 'HALL_AMBER', HALL_CONT + '; elders on their lion-thrones on the right-hand dais (Bhishma nearest the centre, then Drona, then Vidura)', 'three named elders distinct, each on his own lion-throne, never on steps; about thirty kings on their own seats; sweat on Bhishma; Vidura holds head',
     amb='AMB_HALL', fx='W01@0.5', risk='med: identity of three elders (Day-0 V4)', notes='CE 2.58.38-40. Seats: CE 2.53.19, the elders and kings sat on lion-thrones (B57). Day-0 test V4.')
shot('TT-HALL-05', 'SQ_HALL', 'S1 the throw', 'ON', 'SHK_B;OBJ_DICE;OBJ_DICE_BOARD;LOC_DYUTA_SABHA',
     "Extreme close-up, 85 mm lens, of the lean Gandhara prince [SHK_B] leaning low over the gaming board, facing screen-left, "
     "his narrow light-brown eyes looking down at two dice [OBJ_DICE] under his ringed hand, a thin grey pointed beard; one "
     "slanting late-afternoon sunbeam across his face, lamp smoke drifting, dark golden pillars behind",
     dialogue('The lean Gandhara prince', 'to the king across the board', 'a soft triumphant whisper of a man of about sixty', L('L03'),
              'His eyes flick up to look straight across the board on the word', 'Very slow push-in', 'the click of two dice',
              beat='a slow, wicked smile spreads under his beard and a soft, low laugh escapes him, almost silent, while his eyes stay '
                   'locked across the board',
              beat_sound='his soft, low laugh'),
     6, 3, 'Vids W1', 'HALL_AMBER', HALL_CONT, 'Shakuni face; two dice; whisper; eyes flick up', speaker='SHK_B', line='L03',
     amb='AMB_HALL', fx='SFX_DICE_CLICK@1.5', notes='Music hard-stops on this word in the teaser and trailer; the low laugh plays in that silence. '
     'CE 2.58.43 gives his mood (flushed with victory, drunk with pride); the smile and the low laugh show it and are our reading (B38).', hero=True)
shot('TT-HALL-06', 'SQ_HALL', 'S3 the question', 'ON', 'DRP_C;LOC_ANTAHPURA',
     "Medium close-up, 85 mm lens, of the queen [DRP_C] standing in her chamber [LOC_ANTAHPURA] in one plain unbleached cotton "
     "garment draped fully over both shoulders, her knee-length blue-black hair bound in one long, thick, neatly plaited braid that falls forward over her right shoulder down to her knees, tied at the end with a plain cotton thread, every strand of her hair gathered into the braid, red-rimmed fierce eyes, "
     "facing screen-left toward a messenger who is only a soft out-of-focus shoulder at the left edge of frame; behind her carved "
     "sandalwood pillars and a tall carved lattice window throwing patterned late-afternoon light across her face, fine dust "
     "glowing in the light",
     dialogue('The queen', 'to the messenger', 'a fierce voice of a woman of about thirty-five shaking with fury, rising to a shout on "पहले तुमने किसे हारा था" and ending in a burning cry on the last three words', L('L04'),
              'She leans toward the messenger and raises her chin on the last three words, her eyes blazing', 'Very slow push-in', 'a faint wind through the lattice', she=True),
     12, 3, 'Vids W1', 'HALL_AMBER', 'Her chamber, late afternoon, lattice light from screen-right; she faces screen-left (toward the hall side)',
     'Draupadi face as her LOCKED portrait (warm golden-brown, very large lotus eyes, blue-black hair); hair in one long braid over the right shoulder, no loose hair (B65); garment covers both shoulders; 15 words exact; dignity', speaker='DRP_C', line='L04',
     amb='AMB_CHAMBER', risk='med: 15 words; if drift, split at the dash and retake the second half (Day-0 V2 uses this shot)',
     notes='HERO of the teaser. CE 2.60.7: she sends the question to the hall through the messenger.', hero=True)
shot('TT-HALL-07', 'SQ_HALL', 'S4 no answer', 'ON', 'BHS_C;LOC_DYUTA_SABHA',
     "Medium close-up, 85 mm lens, of the very tall white-bearded grandsire [BHS_C] seated upright on his own tall carved golden lion-throne on the elders' dais in "
     + HALL_PLACE + ", facing screen-left, eyes lowered, sweat on his brow, all-white garments, long white beard; behind him "
     "out-of-focus golden pillars and kings; " + HALL_LIGHT,
     dialogue('The white-bearded grandsire', 'to the queen standing below him', 'a deep, slow, grave and pained voice of a very old warrior', L('L05'),
              'He lifts his eyes to her on the last words', 'Gentle slow push-in', 'a faint airy hall tone'),
     10, 3, 'Vids W1', 'HALL_AMBER', HALL_CONT + '; Bhishma on his lion-throne on the right-hand dais looks down-left', 'Bhishma face (long oval, deep-set eyes, white topknot and beard); 10 words exact; eyes lift at the end',
     speaker='BHS_C', line='L05', amb='AMB_HALL', notes='Day-0 test V3 (Hindi speech and lip-sync).', hero=True)
shot('TT-HALL-08', 'SQ_HALL', 'S5 the vow', 'ON', 'BHM_D;YUD_D;ARJ_D;LOC_DYUTA_SABHA',
     "Low-angle medium shot, 35 mm lens, of the giant prince [BHM_D] risen to his full height on the screen-left side of "
     + HALL_PLACE + ", facing screen-right, bare-chested, his upper garment thrown off, his huge bare arms at his sides, fists clenched, eyes blazing, a red cloth band in his thick curly "
     "hair, no crown and no jewellery; behind him, out of focus, his brothers seated bare-chested and bare-headed with their upper garments thrown down on the floor, among them the king [YUD_D] and the bearded archer [ARJ_D]; across the court at screen-right, out of focus, the Kaurava prince he swears against stands fully dressed in silk and gold beside his elder brother; between them " + BOARD_EMPTY + "; the kings on the tiers fully dressed; "
     + HALL_LIGHT,
     dialogue('The giant prince', 'across the hall', 'a huge, thundering, furious voice of a warrior of about thirty-five', L('L06'),
              'He strikes his chest hard with his right fist on the last word', 'Slow push-in', 'a faint airy hall tone'),
     10, 3, 'Vids W1', 'HALL_AMBER', HALL_CONT + '; Bhima stands left, looks right', 'Bhima giant frame, bare-chested, no gold (B69, CE 2.61.39), red cloth hair band; fist to chest on last word; 9 words exact',
     speaker='BHM_D', line='L06', amb='AMB_HALL', fx='SFX_CHEST_HIT@5.5', hero=True)
shot('TT-HALL-09', 'SQ_HALL', 'S3 the question', 'AC', 'DUR_C;KRN_C;SHK_B;LOC_DYUTA_SABHA',
     "Medium-wide shot, 35 mm lens, of the Kaurava side of " + HALL_PLACE + " at screen-right: the massively built prince [DUR_C] "
     "in crimson-and-black silk sitting back with a slow, hard, satisfied smile, beside him the very tall king of Anga with a "
     "seamless golden breastplate [KRN_C] laughing with his head thrown back and clapping his hands, and the lean Gandhara prince "
     "[SHK_B] with a thin smile, all facing screen-left; " + HALL_LIGHT,
     motion(6, "the golden-breastplated king throws his head back laughing and claps his hands three times while the massive prince leans back with a hard smile", "the Gandhara prince nods slowly and strokes his thin pointed grey beard", "Slow push-in", "three hand claps and rustling silk in a stone hall"),
     6, 2, 'Vids W1', 'HALL_AMBER', HALL_CONT, 'three Kaurava faces distinct; Karna golden breastplate; three claps', speaker='-',
     amb='AMB_HALL', fx='WALLA_LAUGH@0.4', notes='CE 2.60.38: Karna laughs aloud and applauds, Shakuni approves. Duryodhana\'s smile: the CE gives it a little later (2.62.23, 2.63.10, 2.63.12).')
shot('TT-HALL-10', 'SQ_HALL', 'S3 the question', 'AC', 'DRP_C;X_KINGS;LOC_DYUTA_SABHA',
     "Wide shot, 24 mm lens, of the queen [DRP_C] standing alone in the sunken centre of " + HALL_PLACE + ", a small upright "
     "figure in one plain cotton garment draped over both shoulders, her knee-length blue-black hair still bound in its long thick braid falling forward over her right shoulder to her knees, a few strands torn loose around her face where she was seized, surrounded by "
     "golden pillars and by kings [X_KINGS] " + KINGS_DRESS + ", each on his own golden seat along the raised galleries; " + HALL_LIGHT + ", one sunbeam falling across her",
     motion(6, "the queen stands perfectly still and upright while the seated kings around the hall shift and lean forward", "she turns her head slowly toward screen-left and her eyes burn toward the seated brothers", "Slow crane up and back", "rustling silk and a low wind in a vast stone hall"),
     6, 3, 'Vids W1', 'HALL_AMBER', HALL_CONT + '; Draupadi centre, looks left at the Pandavas', 'garment covers both shoulders; she stays upright; hair in its long braid over the right shoulder, a few strands loose at the face (B65); head turns left',
     amb='AMB_HALL', notes='Dignity rule: never dragged or disrobed on screen; the pull of B69 is only a hand and the cloth (HALL-14; CANON_POLICY 4.1). Hair (B65): the braid of HALL-06, a few strands torn loose (CE 2.60.22 seized by the hair, 2.60.28 hair scattered).', hero=True)
shot('TT-HALL-11', 'SQ_HALL', 'S3 the question', 'AC', 'YUD_D;BHM_D;ARJ_D;NAK_D;SAH_D;LOC_DYUTA_SABHA',
     "Medium-wide shot, 35 mm lens, of five brothers seated in a row on the screen-left side of " + HALL_PLACE + ", all facing "
     "screen-right, bare-headed and without any crown or jewellery: the king [YUD_D] with lowered eyes, the giant [BHM_D] gripping his knees, the bearded archer [ARJ_D] with a "
     "thin moustache and his jaw set, the handsome twin [NAK_D] with long wavy hair loose on his shoulders, an elegant trimmed beard and blue-and-white silk, "
     "and the slighter twin [SAH_D] with straight hair pulled into a tight knot on top of his head, a close-cropped beard and "
     "white-and-ochre silk, a small mole on his cheekbone exactly as in his reference, "
     "both with bowed heads; " + HALL_LIGHT,
     motion(6, "the bearded archer slowly lifts his eyes toward screen-right while the giant's hands tighten on his knees", "the king keeps his eyes lowered as the twins raise their heads", "Slow track right along the row", "a faint wind in a vast stone hall"),
     6, 2, 'Vids W1', 'HALL_AMBER', HALL_CONT, 'exactly five brothers, bare-headed, no jewellery (B69); twins look different (Nakula: long loose wavy hair, blue-and-white; Sahadeva: a tight knot, close-cropped beard, white-and-ochre); Bhima biggest; Arjuna with a short neat black beard; Sahadeva\'s mole (if visible) on the same cheek as his LOCKED portrait',
     amb='AMB_HALL', risk='med: five identities in one frame; fallback crop to three')
shot('TT-HALL-12', 'SQ_HALL', 'S0 the hall', 'AC', 'X_KINGS;OBJ_DICE_BOARD;LOC_DYUTA_SABHA',
     "High wide establishing shot, 24 mm lens, from the upper gallery of " + HALL_PLACE + ": a hall so vast that its far end fades "
     "into haze, a thousand golden pillars marching away in rows, rows of golden seats and lion-thrones on rising tiers "
     "packed with about two hundred kings [X_KINGS] " + KINGS_DRESS + ", a hundred doorways under crystal arches, and in the "
     "centre " + COURT + " [OBJ_DICE_BOARD]; " + BOARD_PLAY + "; the four brothers sit on the carpet behind the king, two Kaurava princes stand behind the Gandhara prince; " + HALL_LIGHT,
     motion(8, "the sunbeams shift slowly through the smoke and the crowd on the tiers stirs", "the camera reveals more of the vast hall as lamp smoke drifts across the beams", "Slow crane down from the gallery", "a low airy hall tone and distant rustling silk"),
     8, 2, 'Vids W1', 'HALL_AMBER', HALL_CONT, 'scale: a thousand-pillar feel; two groups at the board; sun shafts',
     amb='AMB_HALL', notes='Scale reference shot (LOOK_BIBLE rule 1). CE 2.51.17-19.')

shot('TT-HALL-13', 'SQ_HALL', 'S1 the throw', 'AC', 'SHK_B;OBJ_DICE;LOC_DYUTA_SABHA',
     "Extreme close-up insert, 100 mm macro lens, of the lean Gandhara prince's right hand [SHK_B] held palm-down a hand's breadth "
     "above the dark polished gaming board, long pale fingers with three silver rings closed loosely around two dark wrinkled "
     "vibhitaka-nut dice [OBJ_DICE], one slanting late-afternoon sunbeam through drifting lamp smoke lighting the hand gold; behind "
     "it a soft dark blur of golden pillars and brass lamps in " + HALL_PLACE,
     motion(6, "the ringed fingers roll the two dice slowly inside the loose fist, the silver rings glinting in the sunbeam", "the hand opens toward the lens and the two dice fly out in slow motion straight toward the camera, turning over and over in the sunbeam", "Static shot: the camera holds perfectly still; only the hand and the dice move", "two dice clicking in a closed hand, then a soft whoosh"),
     6, 3, 'Vids W1', 'HALL_AMBER', HALL_CONT + '; the hand over the board', 'one right hand, five fingers, three silver rings; exactly two dice; slow motion; the dice fly toward the lens',
     risk='med: fingers (count them); fallback: start with the dice already in the air', amb='AMB_HALL', fx='SFX_DICE_RATTLE@0.5',
     notes='Craft v2 insert: the first picture of the teaser. Match cut on the flying dice into HALL-01. Shakuni throws for Duryodhana (Sabha Parvan, the game). CE 2.53.25: he takes up the dice, then says only "jitam"; no number is called (B45).', hero=True)

# B69 (6 Dec, the owner): the pull and her cry, to end the hall on a question. Dignity (CANON_POLICY 4.1): the pull is only a
# hand and the taut cloth; in her own shot she is fully covered, holding her garment, and no hand touches her; the cut lands on
# her cry. No Krishna and no miracle on screen in the teaser (CE 3.14: he was far away and heard of it later).
shot('TT-HALL-14', 'SQ_HALL', 'S5 the pull', 'AC', 'LOC_DYUTA_SABHA',
     "Extreme close-up insert, 100 mm macro lens, of a big man's right hand and forearm entering from screen-right, heavy gold "
     "rings on the thick fingers and a broad gold armlet set with rubies above the wrist, the edge of a dark crimson silk sleeve, "
     "the fist closed hard on a bunched length of plain unbleached hand-woven cotton cloth and pulling it toward screen-right, the "
     "coarse cloth stretched taut across the frame toward screen-left, its threads straining, fine dust lifting off it into one "
     "slanting late-afternoon sunbeam; behind, a soft dark blur of golden pillars and brass lamps in " + HALL_PLACE,
     motion(6, "the ringed fist tightens on the bunched cloth, the knuckles whitening", "the fist yanks the cloth hard toward screen-right in one violent pull and the coarse cloth slides fast through it", "Static shot: the camera holds perfectly still; only the hand and the cloth move", "coarse cloth rasping through a fist, a faint airy hall tone"),
     6, 2, 'Vids W1', 'HALL_AMBER', HALL_CONT + '; the Kaurava hand enters from screen-right and pulls toward screen-right',
     'one right hand, five fingers, gold rings and armlet; only the hand and the cloth, no body and no face; the cloth plain unbleached cotton like her garment',
     risk='med: fingers (count them); dignity: no body in the frame', amb='AMB_HALL', fx='SFX_CLOTH_PULL@3.0',
     notes='B69: Duḥśāsana drags at her garment in the middle of the hall (CE 2.61.40); only his hand and the cloth (CANON_POLICY 4.1).')
shot('TT-HALL-15', 'SQ_HALL', 'S5 the pull', 'AC', 'YUD_D;BHM_D;ARJ_D;NAK_D;SAH_D;LOC_DYUTA_SABHA',
     "Medium-wide shot, 35 mm lens, of five brothers seated in a row on the screen-left side of " + HALL_PLACE + ", all facing "
     "screen-right, each with his upper garment thrown off and lying crumpled on the floor before him: bare-chested in their lower "
     "garments, bare-headed, no crowns and no jewellery; the king [YUD_D] with lowered eyes, the giant [BHM_D] with his huge fists "
     "clenched on his knees and his lips trembling with rage, the bearded archer [ARJ_D] with his short neat black beard and his jaw set, "
     "the handsome twin [NAK_D] with long wavy hair loose on his shoulders and an elegant trimmed beard, and the slighter twin [SAH_D] "
     "with straight hair pulled into a tight knot on top of his head and a close-cropped beard, a small mole on his cheekbone exactly "
     "as in his reference, both with bowed heads; they sit on the stone floor of " + COURT + " at its screen-left edge; beside them " + BOARD_EMPTY + "; the Kaurava princes stand fully dressed at the screen-right edge of the court, out of focus; " + HALL_LIGHT,
     motion(6, "the five sit motionless with bowed heads while the giant's bare chest heaves and his fists grind on his knees", "the bearded archer lifts his burning eyes toward screen-right; the king does not move", "Very slow push-in", "a low wind in a vast stone hall"),
     6, 2, 'Vids W1', 'HALL_AMBER', HALL_CONT + '; the same row and places as HALL-11',
     'exactly five brothers with the faces and places of HALL-11; bare-chested, bare-headed, no jewellery; upper garments on the floor; twins look different',
     risk='med: five identities in one frame; made as an edit of the HALL-11 frame', amb='AMB_HALL',
     notes='B69: told to give up their garments, the Pāṇḍavas threw off their upper garments and sat down in the hall (CE 2.61.38-39); Bhīma\'s lips tremble with rage (2.61.43).')
shot('TT-HALL-16', 'SQ_HALL', 'S5 the pull', 'ON', 'DRP_C;LOC_DYUTA_SABHA',
     "Close-up from the chest up, 85 mm lens at f/1.8, camera at her eye level, very shallow depth of field, of the queen [DRP_C] standing on the floor of " + COURT + " in " + HALL_PLACE + ", fully covered in her one "
     "plain unbleached cotton garment draped over both shoulders to the ankles, the long trailing end of the garment stretched taut "
     "away from her toward screen-right and out of frame, both her hands pressing the garment close against her chest, her "
     "knee-length blue-black hair in its long thick braid falling forward over her right shoulder with a few strands torn loose "
     "around her face, her eyes shut and her face lifted toward the high arches, lips parted in a cry; one shaft of sunlight from "
     "high screen-right falls on her face, every tear, eyelash and pore sharp; behind her, deep out of focus, golden pillars, the tiers of kings and, at screen-left, the dark shapes of her five husbands seated on the court floor with bowed heads; " + HALL_LIGHT,
     dialogue('The queen', 'upward, toward the high arches,', 'a desperate, piercing cry of a woman of about thirty-five, the voice cracking at its height', L('L12'),
              'She keeps both hands pressed on the garment at her chest as the cloth is pulled taut again from screen-right, her eyes shut', 'Static shot: the camera holds perfectly still', 'a faint airy hall tone', she=True),
     6, 3, 'Vids W1', 'HALL_AMBER', HALL_CONT + '; Draupadi centre, the pull from screen-right (the Kaurava side)',
     'Draupadi face as her LOCKED portrait, hair black as in the portrait; garment over her shoulders (one bare shoulder allowed, B: owner 8 Dec), both hands holding it at her chest; no other hand in the frame; the five only as soft shapes far behind at screen-left (B82); braid over the right shoulder with loose strands (B65); one word exact; dignity',
     risk='med: dignity (fully covered, no hand on her); the one word exact', speaker='DRP_C', line='L12', amb='AMB_HALL',
     notes='B69: her cry (CE 5.58.21: Kṛṣṇa recalls that Kṛṣṇā cried "Govinda!" to him, far away), placed as Duḥśāsana pulls (2.61.40). The prayer of 2.544* is NOT CE. The teaser cuts on the cry.', hero=True)

# B87: Duhshasana's new look (owner: remake him); the words every frame of him repeats
DSH_LOOK = ("thick curled black moustache and short coarse black beard, a thin pale scar through his left eyebrow, a hammered "
            "gold diadem set with one uncut emerald, a dark bottle-green raw-silk upper cloth with a tarnished gold border over a dark "
            "maroon lower garment, broad ruby-set gold armlets")
# B84 (laptop) / B85 (ported): the pull and her cry in one two-shot, then the man of the vow holding the cloth. Frames and clips were made on the laptop.
D14B = ("A medium two-shot, 40 mm lens, eye level, on the floor of " + COURT + " in " + HALL_PLACE + ", kings on the tiers. "
     "At screen-left stands the queen [DRP_C], exactly her face, her long blue-black hair loose with torn strands around her face, fully "
     "covered from both shoulders to her ankles in her one plain unbleached hand-woven cotton garment; she leans back away from the pull, "
     "both fists clenched on the garment at her chest, her face twisted in anguish, tears on her cheeks. At screen-right, an arm's length "
     "from her, stands the heavy-set, bull-necked Kaurava prince [DSH_C], exactly his face and costume: " + DSH_LOOK + "; he leans back hard "
     "with his whole weight, both ringed fists gripping the long trailing end of her garment and hauling it toward screen-right, a cruel "
     "triumphant grin; between them the long length of cloth is stretched taut, whole and unbroken, its woven edges intact, a few loose "
     "folds of the pulled cloth lying on the dark carpet at his feet. Behind her at screen-left, softly out of focus, her five husbands "
     "seated on the court floor with bowed heads; behind him, out of focus, the tiers of kings. Nobody else near them; " + HALL_LIGHT)
shot('TT-HALL-14B', 'SQ_HALL', 'S5 the pull', 'ON', 'DRP_C;DSH_C;LOC_DYUTA_SABHA', D14B,
     "Start from this exact picture; every face, costume, object and the number of people stay exactly as in it. One continuous shot, no cuts. "
     "[00:00-00:03] the prince hauls the cloth toward screen-right in hard, violent jerks, hand over hand, the long cloth sliding fast through "
     "his fists, while the queen staggers, clutching the garment at her chest, still fully covered. [00:03-00:05] she throws her head back, "
     "eyes shut, and cries out upward toward the high arches in a desperate, piercing scream of a woman of about thirty-five, the voice "
     "cracking at its height, in clear Hindi, lips moving in exact sync. She says exactly: \"" + L('L12') + "\" She says nothing else. "
     "[00:05-00:08] he keeps hauling the cloth without stopping; she stays fully covered, trembling. Everyone else stays silent with closed "
     "lips. Slow push-in toward her. Sound: only her voice, the rushing swish of the cloth sliding and a faint airy hall tone; no music. "
     + LOOK + " No bells, no music, no narrator, no subtitles, no text.",
     8, 3, 'Vids W1', 'HALL_AMBER', HALL_CONT + '; Draupadi screen-left, Duhshasana screen-right; the pull toward screen-right (the Kaurava side)',
     'Draupadi face as her LOCKED portrait, hair black and loose; fully covered, both hands holding the garment at her chest; his hands only on the cloth, never on her; the cloth whole, never torn; the five only as soft shapes far behind at screen-left; one word exact; dignity',
     risk='med: dignity (fully covered, no hand on her); the one word exact', speaker='DRP_C', line='L12', amb='AMB_HALL', fx='SFX_CLOTH_PULL@0.0',
     cut='word-led: from 0.3 s before the first word to 0.35-0.5 s after the last (STT timings); tails per edit_plan',
     notes='B84 (owner): the pull and her cry in one two-shot; Duhshasana pulls (CE 2.61.40), she cries "Govinda!" (CE 5.58.21) while he pulls; fully covered; no Krishna, no miracle on screen.', hero=True)
D08B = ("Medium close-up, 85 mm lens at f/2, eye level, of the heavy-set, bull-necked Kaurava prince [DSH_C], exactly his face and costume: " + DSH_LOOK + "; he "
        "stands on the floor of " + COURT + " at screen-right, both ringed fists holding the long end of a plain unbleached cotton cloth taut "
        "toward screen-left, where it runs out of frame; his head turned toward screen-left, a cold sneer; behind him, deep out of focus, the "
        "golden pillars and the tiers of kings of " + HALL_PLACE + "; nobody else in focus; " + HALL_LIGHT)   # B86: a new angle, not the 14B frame
shot('TT-HALL-08B', 'SQ_HALL', 'S5 the vow', 'AC', 'DSH_C;LOC_DYUTA_SABHA', D08B,
     motion(8, "the prince stops pulling and holds the end of the cloth taut in both fists; he slowly turns his head toward screen-left, as if a man is roaring at him from across the hall, his grin hardening into a cold sneer",
            "his eyes narrow and the sneer hardens; the cloth trembles taut in his fists; nobody speaks and everyone keeps closed lips",
            "Very slow push-in toward the prince", "a faint airy hall tone"),
     8, 2, 'Vids W1', 'HALL_AMBER', HALL_CONT + '; Duhshasana screen-right turns his head to screen-left, toward Bhima',
     'Duhshasana as his B87 portrait (face, scar through the left eyebrow, bottle-green and maroon silk, emerald diadem); the cloth whole and plain; she is out of frame; no one speaks; not the 14B framing (B86)',
     risk='low: one face, one action', amb='AMB_HALL',
     notes='B84 (owner): the reverse for Bhima\'s vow: the man he swears against (CE 2.61.44-45) stands holding her garment while Bhima speaks off screen (L06 runs on as an L-cut).')


# B89 (owner: the Draupadi scene must bring tears): the dragging, from her face only (CE 2.60.22-25). Dignity: no hand on her is seen.
shot('TT-HALL-17', 'SQ_HALL', 'S3 the dragging', 'ON', 'DRP_C;LOC_DYUTA_SABHA',
     "Low-angle medium close-up, 50 mm lens, handheld, in the high carved doorway that opens into " + HALL_PLACE + ": the queen [DRP_C], "
     "exactly her face, fully covered from both shoulders to her ankles in her one plain unbleached hand-woven cotton garment, both fists "
     "clenched on the garment at her chest; her long thick blue-black braid is pulled taut upward and away out of the top of frame toward "
     "screen-right, so her head is wrenched back and sideways, loose strands torn from the braid across her face; she staggers forward "
     "toward screen-right against the pull, bare feet slipping on the polished floor; her red-rimmed eyes burn with fury and shame, tears "
     "on her cheeks; across her and the floor falls the long hard shadow of a big man who is out of frame; behind her, out of focus, the "
     "golden pillars and the tiers of kings rising; no other person in frame; " + HALL_LIGHT,
     dialogue('The queen', 'to the man dragging her, who is out of frame', 'a low, breathless voice of a woman of about thirty-five, bent with fury and shame, breaking into a desperate plea on the last words', L('L13'),
              'She twists against the pull, clutching her garment at her chest, her head wrenched back by the braid', 'Handheld slow pull back, the camera stumbling backward with her', 'her bare feet on stone, the rustle of cotton and a low hall tone', she=True),
     8, 3, 'Vids W1', 'HALL_AMBER', HALL_CONT + '; she is pulled toward screen-right (the Kaurava side), into the hall',
     'Draupadi face as her LOCKED portrait; braid pulled out of frame, the puller never seen (only his shadow); fully covered, both hands holding the garment at her chest; no hand on her body in frame; line exact; dignity',
     risk='med: dignity (only her face, the braid and a shadow); the line exact', speaker='DRP_C', line='L13', amb='AMB_HALL',
     notes='B89. CE 2.60.22-24: Duhshasana seizes her by the long blue-black hair and drags her to the hall; 2.60.25: she is in her period, in one garment, and begs. The screenplay scene 17.3. The puller is only a shadow: no hand on her is seen (CANON_POLICY 4.1).', hero=True)

# ======================= SQ_FIELD (Vids, W2) =======================
FLD_CONT = "Kurukshetra, grey dawn, sun rising screen-right behind the Kaurava host; Pandavas left facing right"
CHARIOT_A = ("the golden-brown carved war chariot [OBJ_CHARIOT_ARJUNA], exactly as in its attached reference plate, with a tall pole "
             "flying an orange banner with an ape emblem, yoked to four white horses [CR_HORSE_WHITE]")   # B55: the chariot of FLD-08/09
shot('TT-FLD-01', 'SQ_FIELD', 'S1 two armies', 'AC', 'X_ARMY;LOC_KURU_PLAIN',
     "Extreme wide aerial shot from very high, looking steeply down, 24 mm lens, over Kurukshetra [LOC_KURU_PLAIN] at grey dawn: "
     "two immeasurable ancient Indian armies [X_ARMY] of chariots, war elephants, cavalry and infantry fill the whole plain from "
     "one edge of the frame to the other and run unbroken to the horizon, separated only by a long empty strip of red-brown earth; "
     "the left-hand army, facing screen-right, is drawn up in the shape of a colossal thunderbolt, a solid shaft of chariots and "
     "elephants ending in three great pointed prongs aimed across the strip; the right-hand army, even larger, faces screen-left in "
     "vast dense divisions under different colours of banners, and at its very front stands one silver chariot under a white "
     "parasol; forests of tall banners with long pennants above every division, thin mist lying in the low ground, the orange rim "
     "of the sun just rising behind the right-hand army",
     motion(8, "the mist drifts across the empty strip and tens of thousands of banners ripple in the wind", "the rim of the sun climbs and long golden rays break over the right-hand army and sweep across both hosts", "Slow aerial glide forward over the empty strip", "wind over a wide plain, flapping banners and the deep murmur of a vast host"),
     8, 3, 'Vids W2', 'FIELD_DAWN', FLD_CONT, 'both hosts fill the frame edge to edge and reach the horizon; the left host in a thunderbolt shape with three prongs; the right host larger; one silver chariot under a white parasol at its front; empty strip; sun behind the right host; no modern shapes', amb='AMB_PLAIN_DAWN',
     risk='med: the thunderbolt shape; fallback: drop that sentence and keep the scale', notes='Day-0 C18 on Flow. Scale reference. Day 1: Arjuna\'s vajra array (CE 6.19.7, 6.19.34); eleven hosts against seven (6.16.39, 6.16.44); Bhishma at the front of all (6.20.9). Grand Look B60.', hero=True)
shot('TT-FLD-02', 'SQ_FIELD', 'S2 conches', 'AC', 'BHS_D;OBJ_CHARIOT_BHISHMA;CR_HORSE_WHITE;OBJ_CONCH_BHISHMA;LOC_KURU_PLAIN',
     "Medium-wide shot, 35 mm lens, of the grand silver war chariot [OBJ_CHARIOT_BHISHMA] at the very front of the right-hand "
     "army, facing screen-left, yoked abreast to four white horses [CR_HORSE_WHITE] with white plumes: its charioteer sits in the "
     "low front box holding the reins, and behind him, high on the fighting platform under a white parasol, stands the "
     "white-bearded grandsire in white armour and a white turban [BHS_D], holding a large white seashell conch with a copper band "
     "[OBJ_CONCH_BHISHMA] to his lips with both hands, his great white bow resting against the silver rail beside him; the tall "
     "pole behind him carries a golden palm-tree emblem with five stars and a long white pennant; behind the chariot the endless "
     "host and its forests of banners fill the frame to the horizon; the rising sun directly behind him outlines him, the silver "
     "chariot and the horses in gold; dust and thin mist",
     motion(8, "he blows the conch with his chest swelling while the charioteer holds the four white horses as they toss their heads", "he lowers the conch and lifts his great white bow high as the palm banner and the white pennant stream in the wind", "Slow crane up", "wind and snorting horses"),
     8, 3, 'Vids W2', 'FIELD_DAWN', FLD_CONT + '; Bhishma backlit', 'his charioteer in the front box holding the reins; Bhishma standing behind him under the white parasol; four white horses; palm banner with five stars; white bow; conch is white seashell; Bhishma white beard; the host fills the frame behind',
     amb='AMB_PLAIN_DAWN', fx='SFX_CONCH_BHISHMA@0.5', notes='CE 6.23.12 (lion-roar and conch); 6.16.41 silver chariot; 6.20.9 white parasol and white bow. Conch sound only in post. Owner, 6 Dec: nobody drove the chariot in the storyboard, and it was not grand (B61).', hero=True)
shot('TT-FLD-03', 'SQ_FIELD', 'S2 conches', 'AC', 'KRISHNA;ARJ_H;OBJ_CHARIOT_ARJUNA;CR_HORSE_WHITE;OBJ_CONCH_PANCAJANYA;OBJ_CONCH_DEVADATTA;LOC_KURU_PLAIN',
     "Medium-wide shot, 35 mm lens, of " + CHARIOT_A + " at the front of the left-hand army facing screen-right; the charioteer "
     "[KRISHNA] seated at the front holds the white reins in one hand and a milk-white seashell conch with a gold band "
     "[OBJ_CONCH_PANCAJANYA] at his lips, and the radiant archer-prince in his bronze armour with gold trims and his tall bronze kirita crown with gold rays [ARJ_H] standing behind him holds a white seashell "
     "conch with a silver band [OBJ_CONCH_DEVADATTA] at his lips; the rising sun in front of them lights both faces gold; behind "
     "them the endless host and its forests of banners fill the frame to the horizon; dust and thin mist",
     motion(8, "both men blow their conchs with their chests swelling and the four white horses toss their heads and stamp", "both lower their conchs and the orange ape banner streams out in the wind", "Slow push-in", "wind, stamping hooves and creaking wood"),
     8, 3, 'Vids W2', 'FIELD_DAWN', FLD_CONT + '; chariot faces right; Krishna front, Arjuna behind', 'Krishna locked look B86 (dark shyama skin, never blue; gold headband, one peacock feather); four white horses; ape banner; two conchs',
     amb='AMB_PLAIN_DAWN', fx='SFX_CONCH_PANCAJANYA@0.5;SFX_CONCH_DEVADATTA@0.9', risk='med: horse count; the chariot must match its LOCKED plate and FLD-08/09 (B55)',
     notes='CE 6.23.14-15. Day-0 C16.', hero=True)
shot('TT-FLD-04', 'SQ_FIELD', 'S3 the bow slips', 'AC', 'ARJ_H;OBJ_GANDIVA;OBJ_CHARIOT_ARJUNA',
     "Extreme close-up, 100 mm lens, of the archer-prince's left hand [ARJ_H] with an engraved gold armguard loosening on the gold-banded "
     "grip of the very tall dark bow with small gold bosses [OBJ_GANDIVA], inside the carved wooden rail of the golden-brown "
     "chariot; dawn light from screen-right, dust in the air, the orange banner a soft blur behind",
     motion(6, "his fingers slowly open and tremble on the grip", "the bow slides from his hand in slow motion and falls onto the wooden floorboards of the chariot, bouncing once", "Slow tilt down following the bow", "the bow knocking on wooden boards and a soft wind"),
     6, 3, 'Vids W2', 'FIELD_DAWN', FLD_CONT, 'one hand, five fingers; bow has gold bosses; it falls and stays down', amb='AMB_PLAIN_DAWN',
     fx='SFX_HEARTBEAT@0.0;SFX_BOW_DROP@3.5', notes='CE 6.23.30 "gandivam sramsate hastat". Slow-motion place 2 of 4. Day-0 C15.', hero=True)
shot('TT-FLD-05', 'SQ_FIELD', 'S3 the bow slips', 'ON', 'ARJ_H;KRISHNA;OBJ_CHARIOT_ARJUNA',
     "Medium close-up, 50 mm lens, of the radiant archer-prince in his bronze armour with gold trims and his tall bronze kirita crown with gold rays [ARJ_H] sitting sunk on the rear seat of the golden-brown "
     "chariot [OBJ_CHARIOT_ARJUNA], facing screen-right toward the charioteer, whose yellow-silk shoulder [KRISHNA] is a soft "
     "out-of-focus shape at the right edge of frame; tears in his eyes, his empty hands open on his knees; the orange ape banner "
     "above, dawn light from screen-right on his face, dust in the air; a real man photographed, true human proportions: his head in natural scale to his shoulders, two hands with five natural fingers each, real skin pores and stubble, real metal on the armour, not a painting, not a cartoon, not a game character",
     dialogue('The archer-prince', 'to the charioteer', 'a strong, clear, emotional voice of a young warrior-prince in his prime, breaking with grief', L('L07'),
              'He opens both empty hands on the last words', 'Gentle slow push-in', 'a soft wind'),
     12, 3, 'Vids W2', 'FIELD_DAWN', FLD_CONT + '; Arjuna faces right to Krishna', 'Arjuna face as his new LOCKED portrait (B64: youthful and radiant, short neat black beard, tall bronze kirita crown with gold rays, bronze armour with gold trims (owner, B80)); 10 words exact; hands empty',
     speaker='ARJ_H', line='L07', amb='AMB_PLAIN_DAWN')
shot('TT-FLD-06', 'SQ_FIELD', 'S4 the answer', 'AC', 'KRISHNA;ARJ_H;OBJ_CHARIOT_ARJUNA',
     "Medium close-up, 50 mm lens, of the charioteer [KRISHNA] seated at the front of the golden-brown chariot, his head turned "
     "back over his right shoulder so his face is in three-quarter view toward the camera, looking back at the archer "
     "with a calm, gentle smile; behind him on the rear platform, under the silver-white dome canopy, the archer-prince [ARJ_H] in his bronze armour with gold trims and bronze kirita crown sits sunk with his head bowed and his bow lying at his feet, softly out of focus but clearly there, exactly as in the shot before; gold headband with one peacock feather, natural dark warm brown skin (never blue), saffron-yellow silk, a long garland of forest "
     "flowers, white reins in his left hand; behind him the orange ape banner and the dawn sky glowing gold",
     motion(6, "his calm smile deepens and his eyes hold steady on the archer below", "he raises his right hand, palm open, in a gesture of reassurance, as the wind lifts the peacock feather", "Very slow push-in", "a soft wind"),
     6, 3, 'Vids W2', 'FIELD_DAWN', FLD_CONT + '; Krishna looks back-left at Arjuna', 'locked Krishna face; one peacock feather; two arms; calm smile; Arjuna visible behind him on the rear platform (B82: never an empty chariot)',
     amb='AMB_PLAIN_DAWN', notes='Face visible from the first frame (no turn from the back).', hero=True)
shot('TT-FLD-07', 'SQ_FIELD', 'S4 the answer', 'AC', 'ARJ_H;OBJ_CHARIOT_ARJUNA',
     "Close-up, 85 mm lens, of the radiant archer-prince in his bronze armour with gold trims [ARJ_H] standing in his chariot [OBJ_CHARIOT_ARJUNA], facing screen-right, his face washed "
     "by an intense white-gold light coming from screen-right, tears on his cheeks, eyes wide with awe, his black hair blowing "
     "back from under the tall sun-bright gold diadem, which flares in the light, in a strong wind; behind him the dawn sky over the plain",
     motion(8, "the white-gold light on his face grows brighter and the wind strengthens as his eyes widen", "his lips part in awe and he slowly raises his right hand to shield his eyes", "Slow push-in", "a rising roaring wind"),
     8, 3, 'Vids W2', 'FIELD_VISION', FLD_CONT + '; light from screen-right', 'Arjuna face; light comes from the right; tears; hand rises',
     amb='-', fx='SFX_RISER_LIGHT@0.0', notes='Only Arjuna sees the vision (CE 6.33): no other figure reacts.', hero=True)
shot('TT-FLD-08', 'SQ_FIELD', 'S4 the answer', 'AC', 'FAV_COSMIC;OBJ_CHARIOT_ARJUNA;ARJ_H;CR_HORSE_WHITE;X_ARMY;LOC_KURU_PLAIN',
     "Extreme wide shot, 24 mm lens, low over the dusty plain of Kurukshetra [LOC_KURU_PLAIN], exactly as in the owner's image [FAV_COSMIC]: "
     "a night sky full of stars and galaxies, and high at screen-left a vast black hole ringed by a slowly turning disc of glowing "
     "gold light; at screen-right, towering above the dust, the colossal form of Time made of living white-gold light, many crowned heads "
     "with calm closed lips, many arms fanning out holding golden weapons: a blazing discus, a mace, a conch, a trident, an axe, a sword, "
     "spears, a noose and a bow, a sun-bright glow at its heart; below at screen-left the "
     "golden-brown chariot [OBJ_CHARIOT_ARJUNA] with its dome canopy and the orange ape banner, its four white horses [CR_HORSE_WHITE] standing still; "
     "on it the archer-prince [ARJ_H] in his bronze armour with gold trims and his bronze kirita crown, seen from behind, kneeling with joined palms, "
     "his bow lying at his feet; the two hosts [X_ARMY] stand still in their ranks across the plain, nobody fights; real light, dust and haze, "
     "as if the event itself had been filmed, never a painting, calendar art, cartoon or game",
     ("Start from this exact picture; every face, costume, object and the number of people stay exactly as in it. One continuous shot, no cuts. "
      "The colossal cosmic form slowly grows: it rises and swells larger and taller, its crowned heads climbing high into the starry sky "
      "and its many arms spreading wider, until it towers over the whole plain; it stays serene the whole time, mouth closed, calm eyes, the "
      "weapons held steady in its hands; the glowing ring of gold light around the black hole turns slowly; the dust on the plain lifts "
      "gently in a slow wind as the form grows. The kneeling archer stays still with joined palms; the horses and both armies stand still. "
      "Slow tilt up and pull back to hold the growing form in frame. It looks like real film footage of a real event in front of the camera: "
      "real light, real dust and haze, true depth and scale, natural film grain; never animation, never a cartoon, painting, game or CGI "
      "look. No lightning, no electric arcs, no sparks, no flashes, no explosions, no text. " + LOOK + " Sound: one deep low hum that slowly "
      "swells; no voices, no music, no narrator, no subtitles."),
     8, 3, 'Vids W2', 'FIELD_VISION', FLD_CONT, "the owner's cosmic image kept as it is; four WHITE horses standing still; the locked chariot with the ape banner; Arjuna in bronze, kneeling, from behind; the hosts still, nobody fights; real light, never calendar art or cartoon (B86); the form grows larger and taller, serene, mouth closed; real footage, never animation; no lightning (B89-B90)", amb='-',
     fx='SFX_SUB_SWELL@2.0', risk="med: the edits may change the form; one edit at a time from the owner's image, check after each (3-strike rule, B86)",
     notes="Kala, scene 27 (B73; B86: the owner's own image is the base). L09 \"I am Time, grown mature, the destroyer of the worlds\" (CE 6.33.32). From the CE: many arms, heads and eyes (6.33.16), crown, mace and discus (6.33.17), the light of a thousand suns (6.33.12); Arjuna bows his head and joins his palms (6.33.14). Before the battle the chariot stands between the hosts (6.23.21-24), so the horses stand and nobody fights. B89: the owner's new image (a black hole in place of the eclipse; the golden weapons in the hands are the owner's touch; CE 6.33.10 and 6.33.17: many raised divine weapons, mace and discus). The black hole is a creative image of the cosmos in him, not a CE event. In the owner's own clip the lightning and the roaring mouth looked like a cartoon, so the motion keeps it serene; B90 (owner): it grows larger as the old films showed the Vishvarupa growing, but grand and real, never animated. Only Arjuna sees it.", hero=True)
shot('TT-FLD-09', 'SQ_FIELD', 'S5 he rises', 'AC', 'ARJ_H;KRISHNA;OBJ_GANDIVA;OBJ_CHARIOT_ARJUNA',
     "Medium shot, 35 mm lens, of the radiant archer-prince in his bronze armour with gold trims and his tall bronze kirita crown with gold rays [ARJ_H] standing tall in the golden-brown chariot "
     "[OBJ_CHARIOT_ARJUNA], facing screen-right, lifting the very tall dark bow with small gold bosses [OBJ_GANDIVA] in his left "
     "hand, his right hand at the quiver on his back, his face resolute; in front of him the charioteer [KRISHNA] gathers the "
     "white reins; dawn light from screen-right, the endless host and its forests of banners behind to the horizon",
     motion(8, "he draws an arrow, nocks it and pulls the string back to his ear in one strong movement", "he releases and the arrow flies out of frame to screen-right while the charioteer snaps the reins", "Slow push-in", "the creak of a drawn bow, the twang of the string, the whoosh of an arrow and wind"),
     8, 3, 'Vids W2', 'FIELD_DAWN', FLD_CONT, 'Arjuna draws right; Krishna in front; bow gold bosses; one arrow', amb='AMB_PLAIN_DAWN',
     fx='SFX_BOW_DRAW@1.5;SFX_BOW_TWANG@4.5', notes='CE 6.40.73 (moha gone).', hero=True)

shot('TT-FLD-10', 'SQ_FIELD', 'S2 conches', 'AC', 'BHS_D;OBJ_CONCH_BHISHMA;LOC_KURU_PLAIN',
     "Extreme close-up, 100 mm lens, from the side, of the white-bearded grandsire's [BHS_D] weathered hands and long white beard "
     "as he holds a large white seashell conch with a copper band [OBJ_CONCH_BHISHMA] to his lips, the spiral mouth of the conch "
     "pointing screen-left; the rising sun directly behind him draws a golden rim along the conch, his knuckles and the beard; the "
     "engraved silver rail of his chariot and the white parasol a soft blur behind; fine dust and thin mist hanging in the air",
     motion(6, "his chest swells and he blows the conch in slow motion, his cheeks filling and his beard trembling in the blast", "the dust hanging in front of the mouth of the conch shivers and blows away in a slow wave across the frame", "Static shot: the camera holds perfectly still; only his breath, the beard and the dust move", "a deep breath and wind"),
     6, 3, 'Vids W2', 'FIELD_DAWN', FLD_CONT + '; Bhishma faces screen-left', 'white seashell conch with a copper band; two hands, ten fingers; white beard; slow motion; the blast moves the dust',
     amb='AMB_PLAIN_DAWN', fx='SFX_CONCH_BHISHMA@0.8', notes='Craft v2 insert: slow motion at a peak. CE 6.23.12. Same conch and light as FLD-02.', hero=True)
shot('TT-FLD-11', 'SQ_FIELD', 'S5 he rises', 'AC', 'ARJ_H;OBJ_GANDIVA;LOC_KURU_PLAIN',
     "Extreme close-up, 100 mm lens, of the archer-prince's right hand [ARJ_H] with a leather finger guard drawing the taut string "
     "of the very tall dark bow with small gold bosses [OBJ_GANDIVA] back to his cheek, facing screen-right, his eye sharp in focus "
     "beside the string, the grey feathers of one long arrow between his fingers, an engraved gold armguard on the bow arm; dawn light from "
     "screen-right, the plain and the banners a soft blur behind",
     motion(6, "the string comes back the last inch in slow motion, the bow creaking and the feathers trembling against his cheek", "his fingers open, the string snaps forward and shivers in slow motion as the arrow leaves the frame to screen-right", "Static shot: the camera holds perfectly still; only the string, the arrow and his eye move", "a creaking bowstring, a sharp twang and a whoosh"),
     6, 3, 'Vids W2', 'FIELD_DAWN', FLD_CONT + '; Arjuna aims screen-right', 'one bowstring; one arrow; one hand, five fingers; gold bosses on the bow; slow motion',
     risk='med: fingers and string (count them); fallback: FLD-09 alone', amb='AMB_PLAIN_DAWN', fx='SFX_BOW_DRAW@0.5;SFX_BOW_TWANG@4.0',
     notes='Craft v2 insert: the release that flashes into the title (teaser) and the arrow-cam (trailer). CE 6.40.73.', hero=True)

# ======================= SQ_NIGHT (Vids, W2) =======================
NGT_PLACE = "the low dark palace chamber at night [LOC_DHR_CHAMBER] with carved sal-wood pillars and lime-plastered walls"
NGT_CONT = "Dhritarashtra's chamber, night, one open clay lamp (diya) between them; king screen-left facing right, Sanjaya screen-right facing left"
shot('TT-NGT-01', 'SQ_NIGHT', 'S1 the lament', 'ON', 'DHR_C;OBJ_LAMP_CLAY;LOC_DHR_CHAMBER',
     "Medium close-up, 50 mm lens, of the old blind king [DHR_C] seated on a carved wooden seat at screen-left of " + NGT_PLACE
     + ", facing screen-right, eyes open but pale and clouded, head tilted to listen, long white beard, plain white silk; the warm "
     "flame of one small open clay lamp [OBJ_LAMP_CLAY] at the right edge lights one side of his face; deep shadows; the dark ceiling "
     "stays plain",
     dialogue('The old blind king', 'to the bard seated before him', 'a deep, rasping, trembling voice of a very old man', L('TL20'),
              'He reaches one hand out into the air toward the bard', 'Gentle slow push-in', 'the soft hiss of a lamp flame'),
     10, 3, 'Vids W2', 'NIGHT_EMBER', NGT_CONT, 'eyes open and clouded; white beard; lamp light from right; 8 words exact',
     speaker='DHR_C', line='TL20', amb='AMB_NIGHT_ROOM', alt=True, notes='ALT for the trailer prologue.')
shot('TT-NGT-02', 'SQ_NIGHT', 'S1 the lament', 'AC', 'DHR_C;SNJ_B;OBJ_LAMP_CLAY;LOC_DHR_CHAMBER',
     "Wide shot, 35 mm lens, of " + NGT_PLACE + ": the old blind king [DHR_C] on a carved wooden seat at screen-left facing "
     "screen-right, and the lean bard in a white turban [SNJ_B] on a low stool at screen-right facing him, one small open clay lamp "
     "[OBJ_LAMP_CLAY] on a carved stand between them throwing huge shadows of both men on the walls; carved window screens open onto "
     "the dark night; the dark ceiling stays plain",
     motion(8, "the lamp flame flickers and the huge shadows sway on the walls", "the bard leans slowly forward with his hands on his knees and the king turns his head slightly toward him", "Slow push-in", "the soft hiss of the lamp flame and a distant jackal call in the night"),
     8, 2, 'Vids W2', 'NIGHT_EMBER', NGT_CONT, 'exactly two men; one lamp; shadows on wall; dark plain ceiling',
     amb='AMB_NIGHT_ROOM', fx='SFX_JACKAL@5.0')
shot('TT-NGT-03', 'SQ_NIGHT', 'S1 the lament', 'AC', 'DHR_C;LOC_DHR_CHAMBER',
     "Extreme close-up, 100 mm lens, of the old blind king's [DHR_C] eyes, open, pale and clouded, unfocused, deep lines around "
     "them, a tiny reflection of a lamp flame in each eye, warm flickering light from screen-right, deep darkness around",
     motion(8, "the clouded eyes drift slowly without focusing while the tiny lamp reflections tremble", "a single tear wells up and runs down the lined cheek", "Very slow push-in", "the soft hiss of a lamp flame"),
     8, 2, 'Vids W2', 'NIGHT_EMBER', NGT_CONT, 'eyes open, clouded, drifting; one tear; lamp reflections', amb='AMB_NIGHT_ROOM',
     notes='Teaser stinger picture (L10, L11 over it).', hero=True)
shot('TT-NGT-04', 'SQ_NIGHT', 'S2 no hope', 'ON', 'DHR_C;LOC_DHR_CHAMBER',
     "Close-up, 85 mm lens, of the old blind king [DHR_C] seated at screen-left of " + NGT_PLACE + ", facing screen-right, head "
     "bowed, his big gaunt hands pressed together before his mouth, clouded eyes open; warm light of one clay lamp from "
     "screen-right; deep shadows; the dark ceiling stays plain",
     dialogue('The old blind king', 'to the bard before him', 'a deep, rasping voice of a very old man, breaking into a sob', L('TL17'),
              'His hands drop and his head sinks on the last words', 'Very slow push-in', 'the soft hiss of a lamp flame'),
     10, 3, 'Vids W2', 'NIGHT_EMBER', NGT_CONT, 'eyes open; hands drop on last words; 7 words exact', speaker='DHR_C', line='TL17',
     amb='AMB_NIGHT_ROOM', hero=True)
shot('TT-NGT-05', 'SQ_NIGHT', 'S2 no hope', 'ON', 'DHR_C;LOC_DHR_CHAMBER',
     "Medium close-up, 50 mm lens, of the old blind king [DHR_C] at screen-left of " + NGT_PLACE + ", facing screen-right, both "
     "gaunt hands raised before him with fingers spread as if counting, clouded eyes open and wet; one clay lamp lights him from "
     "screen-right; deep shadows; the dark ceiling stays plain",
     dialogue('The old blind king', 'to the bard before him', 'a deep, rasping, whispering voice of a very old man, full of horror', L('TL15'),
              'His raised fingers tremble on the last word', 'Gentle slow push-in', 'the soft hiss of a lamp flame'),
     10, 3, 'Vids W2', 'NIGHT_EMBER', NGT_CONT, 'ten fingers visible; eyes open; 8 words exact', speaker='DHR_C', line='TL15',
     amb='AMB_NIGHT_ROOM', hero=True)
shot('TT-NGT-06', 'SQ_NIGHT', 'S3 time', 'ON', 'SNJ_B;LOC_DHR_CHAMBER',
     "Medium close-up, 50 mm lens, of the lean bard in a white turban with a small gold jewel [SNJ_B] seated on a low stool at "
     "screen-right of " + NGT_PLACE + ", facing screen-left toward the king, calm grave face, clear watchful eyes, close-cropped "
     "grey beard, white tunic with an orange-and-gold sash; warm light of one clay lamp from screen-left on his face; deep "
     "shadows; the dark ceiling stays plain",
     dialogue('The bard', 'to the old king', 'a calm, low, steady voice of a man of about sixty-three', L('TL16'),
              'He slowly turns one palm upward on the last words', 'Gentle slow push-in', 'the soft hiss of a lamp flame'),
     12, 3, 'Vids W2', 'NIGHT_EMBER', NGT_CONT, 'Sanjaya turban and sash; looks left; 8 words exact', speaker='SNJ_B', line='TL16',
     amb='AMB_NIGHT_ROOM', hero=True)
shot('TT-NGT-07', 'SQ_NIGHT', 'S3 time', 'AC', 'OBJ_LAMP_CLAY;LOC_DHR_CHAMBER',
     "Close-up, 85 mm lens, of one small open clay diya [OBJ_LAMP_CLAY], a hand-pinched terracotta bowl with one spout, on a carved wooden stand in the dark chamber at night, its small "
     "flame bending in a draught; beyond it, out of focus, the dark shape of the old king's carved seat; deep shadows; the dark "
     "ceiling stays plain",
     motion(6, "the small flame bends and flickers hard in a draught", "the flame goes out and a thin thread of white smoke curls upward from the glowing wick", "Very slow push-in", "the flicker of a flame and a soft breath of wind"),
     6, 2, 'Vids W2', 'NIGHT_EMBER', NGT_CONT, 'one lamp; flame really goes out; smoke rises; no new light source',
     amb='AMB_NIGHT_ROOM', fx='SFX_LAMP_OUT@3.2', risk='low: if the flame will not die, end the cut on the smoke of a re-take')

# ======================= SQ_RISE (Vids, W3) =======================
ARENA_LIGHT = ("high-key festive light: bright noon sun in a clear blue sky with crisp shadows, softened over the tiers by coloured "
               "silk canopies that tint the faces saffron and crimson")
shot('TT-RISE-01', 'SQ_RISE', 'S1 the svayamvara', 'AC', 'X_KINGS;OBJ_GREAT_BOW;OBJ_YANTRA_TARGET;LOC_SVAYAMVARA_ARENA',
     "Extreme wide shot, 24 mm lens, of the vast svayamvara amphitheatre [LOC_SVAYAMVARA_ARENA]: tiers of tall white pavilions "
     "packed with thousands of kings [X_KINGS] " + KINGS_DRESS + ", garlands and banners, and in the sprinkled earth of the "
     "centre a huge dark bow [OBJ_GREAT_BOW] resting on a carved stand; high above the centre, on two tall carved poles, an ornate "
     "wooden-and-bronze aerial device with one small round aperture and a small golden target beyond it [OBJ_YANTRA_TARGET] hangs "
     "still; " + ARENA_LIGHT,
     motion(8, "banners ripple and the crowd of kings stirs and leans forward", "the whole crowd falls still with every face turned toward the bow", "Slow crane down toward the bow", "banners flapping and wind"),
     8, 2, 'Vids W3', 'RISE_NOON', 'Kampilya arena, noon; device centre-top; bow centre', 'one bow on stand; device with one aperture and a golden target; thousands of kings',
     amb='AMB_ARENA', notes='CE 1.176.10-18, 1.176.34. No fish and no water (later tradition).')
shot('TT-RISE-02', 'SQ_RISE', 'S1 the svayamvara', 'AC', 'ARJ_C;OBJ_GREAT_BOW;LOC_SVAYAMVARA_ARENA',
     "Medium shot, 35 mm lens, of the young brahmin archer in a black deerskin [ARJ_C] standing in the centre of the svayamvara "
     "arena, gripping the huge dark bow [OBJ_GREAT_BOW] upright in his left hand and the string in his right hand at the lower "
     "tip; behind him out-of-focus tiers of kings in coloured silk; " + ARENA_LIGHT,
     motion(8, "in one swift movement he bends the huge bow and slips the string onto its tip", "he takes five arrows in his right hand, nocks one and draws the string to his ear, aiming high into the sky", "Slow circle from left to right around him", "the creak of a bending bow, the snap of a string and wind"),
     8, 3, 'Vids W3', 'RISE_NOON', 'Arena, noon; Arjuna faces up-right', 'brahmin knot, deerskin, sacred thread; bow strung in one move; five arrows',
     amb='AMB_ARENA', fx='SFX_BOW_STRING@2.0;SFX_BOW_DRAW@5.0', notes='CE 1.179.16: strung in a blink; five arrows.', hero=True)
shot('TT-RISE-03', 'SQ_RISE', 'S1 the svayamvara', 'AC', 'OBJ_YANTRA_TARGET',
     "Low-angle close shot, 50 mm lens, looking straight up at the ornate wooden-and-bronze aerial device with one small round "
     "aperture high on its carved poles, a small gleaming golden target just beyond the aperture [OBJ_YANTRA_TARGET], against a "
     "clear blue noon sky; the bright sky stays plain",
     motion(6, "a swift arrow flashes up through the small round aperture and strikes the golden target", "the golden target breaks free and falls down through the aperture in slow motion, spinning and glinting in the sun", "Slow tilt down following the falling target", "the whistle of an arrow, a sharp metallic strike and wind"),
     6, 3, 'Vids W3', 'RISE_NOON', 'Arena, noon, looking up', 'one aperture; target falls THROUGH the aperture; plain sky', amb='-',
     fx='SFX_ARROW_WHISTLE@0.5;SFX_TARGET_HIT@2.6', risk='med: arrow path physics; Day-0 C10', notes='CE 1.179.16.', hero=True)
shot('TT-RISE-04', 'SQ_RISE', 'S1 the svayamvara', 'AC', 'DRP_A;X_KINGS;LOC_SVAYAMVARA_ARENA',
     "Medium shot, 50 mm lens, of the radiant young bride [DRP_A] in red-bordered fine white silk walking across the svayamvara "
     "arena toward screen-right, holding a long white flower garland in both hands, a soft smile, fresh white flowers woven in her "
     "knee-length curling hair; out-of-focus tiers of kings behind her; flower petals drifting down through the air; "
     + ARENA_LIGHT,
     motion(8, "she walks slowly forward toward screen-right with a soft smile as petals drift down through the sunlight", "she lifts the white garland in both hands and her eyes rise to someone ahead", "Slow tracking shot alongside her", "soft wind and footsteps on earth"),
     8, 3, 'Vids W3', 'RISE_NOON', 'Arena, noon; Draupadi walks right toward Arjuna', 'Draupadi face (same as DRP_C, age 18); white garland; she smiles; petals',
     amb='AMB_ARENA', notes='CE 1.179.17 (divine flowers), 1.179.22 (white garland, smiling).', hero=True)
shot('TT-RISE-05', 'SQ_RISE', 'S2 Khandava', 'AC', 'OBJ_CHARIOT_ARJUNA;LOC_KHANDAVA',
     "Extreme wide shot, 24 mm lens, of the immense primeval Khandava forest [LOC_KHANDAVA] burning at dusk, towering orange flames "
     "and black smoke under black storm clouds pouring heavy rain, and over the whole burning forest a vast glittering canopy of "
     "thousands of arrows holding back the rain, which bursts into white steam against it; on the open plain in the foreground two "
     "chariots stand small against the inferno",
     motion(8, "the rain lashes down and explodes into steam against the canopy of arrows as the flames roar upward", "lightning flashes in the black clouds and more arrows streak upward from the two chariots, thickening the canopy", "Slow crane up", "roaring fire, heavy rain hissing into steam and thunder"),
     8, 3, 'Vids W3', 'KHANDAVA_DUSK', 'Khandava, dusk, storm; two chariots on the plain', 'two chariots; arrow canopy; rain turns to steam',
     amb='AMB_FIRE_RAIN', fx='SFX_THUNDER@4.5', risk='high: complex physics; Day-0 C9; fallback RISE-06 alone', alt=True,
     notes='CE 1.218.1-2 (arrows cover the forest, holding off Indra\'s rain).')
shot('TT-RISE-06', 'SQ_RISE', 'S2 Khandava', 'AC', 'ARJ_D;KRS_A;OBJ_GANDIVA;OBJ_CHARIOT_ARJUNA;LOC_KHANDAVA',
     "Medium-wide shot, 35 mm lens, of the bearded archer-prince [ARJ_D] standing on the golden-brown war chariot "
     "[OBJ_CHARIOT_ARJUNA] on the plain at dusk, facing screen-right, drawing the very tall dark bow with small gold bosses "
     "[OBJ_GANDIVA] and aiming high into the storm; on a second chariot at the right edge of frame stands the young dark-skinned "
     "prince with a gold headband and one peacock feather [KRS_A], raising a gleaming iron discus in his right hand; behind them the "
     "burning Khandava forest under black storm clouds and pouring rain, orange firelight on their faces",
     motion(8, "the archer looses arrow after arrow up into the storm, his drawing arm moving fast and steady", "the young prince raises the discus high and it flashes in the firelight as rain hisses into steam above them", "Slow push-in", "bow twangs, whooshing arrows, roaring fire and heavy rain"),
     8, 3, 'Vids W3', 'KHANDAVA_DUSK', 'Khandava, dusk, storm; both face right', 'Krishna locked face young; one discus; Arjuna dark-skinned; firelight',
     amb='AMB_FIRE_RAIN', fx='SFX_ARROWS_RAPID@1.0', risk='med', alt=True, notes='CE 1.216 (Gandiva, chariot, discus given), 1.218.')
shot('TT-RISE-07', 'SQ_RISE', 'S3 the empress', 'AC', 'DRP_B;LOC_MAYA_SABHA',
     "Medium shot, 50 mm lens, of the glamorous empress [DRP_B] in deep crimson-and-gold wild silk with temple jewellery of gold "
     "and rubies and a heavy jasmine-woven braid, standing on a floor of rock crystal that shines like still water in the dazzling "
     "crystal assembly hall [LOC_MAYA_SABHA], her reflection beneath her, pillars of gold set with jewels and hundreds of glowing "
     "lamps behind her; warm evening lamplight; she faces the camera, turned slightly to screen-left, with a regal half-smile",
     motion(8, "she turns her head slowly toward screen-left with a regal half-smile", "she lifts her chin and the lamplight glitters on her jewels and in the crystal floor", "Slow push-in", "soft lamp flames and a faint ripple of water"),
     8, 3, 'Vids W3', 'MAYA_GOLD', 'Maya Sabha, evening; she looks left', 'Draupadi face (age 30); crimson-gold; reflection in floor; glamour with dignity',
     amb='AMB_MAYA', notes='Owner wish: glamorous Draupadi. No laughter at Duryodhana (CE 2.43.6-7 guardrail).', hero=True)

# ======================= SQ_EXILE (Vids, W4) =======================
EXL_LIGHT = "grey overcast morning, soft flat shadowless light, colour drained toward ash and earth, fine dust hanging in the air"
EXL_CONT = "Hastinapura gate road, grey morning; exiles walk screen-right; all in black deerskin"
shot('TT-EXL-01', 'SQ_EXILE', 'S1 the exile', 'AC', 'YUD_D;BHM_D;ARJ_D;NAK_D;SAH_D;DRP_C;DHM_A;X_CITIZENS;LOC_HASTINAPURA_GATE',
     "Wide shot, 35 mm lens, of five exiled brothers and the queen walking out of the great timber gate of Hastinapura "
     "[LOC_HASTINAPURA_GATE] onto the dusty royal road toward screen-right, all in black deerskin: the king [YUD_D] with his face "
     "covered by a cloth, the giant [BHM_D] with his huge arms spread wide, the bearded archer [ARJ_D] scattering sand from his "
     "fist, the handsome twin [NAK_D] with dust smeared over his body, the twin with the mole [SAH_D] with his face smeared, and "
     "the queen [DRP_C] with her loose hair falling over her face; ahead of them a brahmin priest [DHM_A] holding kusha grass; "
     "weeping citizens [X_CITIZENS] lining the road; " + EXL_LIGHT,
     motion(8, "the procession walks slowly toward screen-right while the citizens along the road weep and stretch out their hands", "dust rises around their feet and the priest at the front lifts the kusha grass high", "Slow crane up and back", "wind and footsteps on a dusty road"),
     8, 3, 'Vids W4', 'EXILE_GREY', EXL_CONT, 'exactly five brothers + one woman + one priest; each gesture visible; deerskin',
     amb='AMB_ROAD_GREY', risk='med: seven people; faces small by design', notes='CE 2.71.3-7 (the gestures).', hero=True)
shot('TT-EXL-02', 'SQ_EXILE', 'S1 the exile', 'AC', 'DRP_C',
     "Close-up, 85 mm lens, of the queen [DRP_C] walking on a dusty road toward screen-right, her knee-length black curling hair "
     "falling loose over her face like a veil, her fierce eyes visible through the strands, a black deerskin over her plain "
     "cotton garment; the great timber city gate a soft blur behind; " + EXL_LIGHT,
     motion(6, "she walks slowly forward as the wind stirs the strands of hair across her face", "she turns her eyes toward the camera through the hair, unblinking", "Slow tracking shot alongside her", "wind and footsteps"),
     6, 3, 'Vids W4', 'EXILE_GREY', EXL_CONT, 'Draupadi eyes through hair; deerskin; she does not cry', amb='AMB_ROAD_GREY', hero=True)
shot('TT-EXL-03', 'SQ_EXILE', 'S1 the exile', 'AC', 'BHM_D',
     "Medium shot, 35 mm lens, of the giant prince [BHM_D] in a black deerskin walking on the dusty road toward screen-right, his "
     "huge arms stretched wide at his sides, fists clenched, jaw set, eyes blazing; " + EXL_LIGHT,
     motion(6, "he walks forward with his huge arms spread wide and every muscle tight", "he clenches his fists harder and the veins stand out on his arms", "Slow push-in", "wind and heavy footsteps"),
     6, 2, 'Vids W4', 'EXILE_GREY', EXL_CONT, 'Bhima arms spread; deerskin; two arms, two fists', amb='AMB_ROAD_GREY')
shot('TT-EXL-04', 'SQ_EXILE', 'S1 the exile', 'AC', 'ARJ_D',
     "Close-up, 85 mm lens, of the bearded archer's [ARJ_D] right fist held out at his side as he walks on a dusty road, a "
     "black deerskin over his shoulder, a thin stream of fine sand pouring from his fist and blowing in the wind; " + EXL_LIGHT,
     motion(6, "sand pours from his fist in slow motion and the grains scatter in the wind", "his fingers open fully and the last of the sand blows away", "Slow tracking shot alongside him", "wind and trickling sand"),
     6, 2, 'Vids W4', 'EXILE_GREY', EXL_CONT, 'one fist; sand stream; dark skin; forearm scars', amb='AMB_ROAD_GREY',
     notes='Slow-motion place 3 of 4. The sand = his future arrows (CE 2.71.4-5).')
shot('TT-EXL-05', 'SQ_EXILE', 'S2 the Kirata', 'AC', 'ARJ_E;SHV_A;CR_BOAR;OBJ_GANDIVA;LOC_INDRAKILA',
     "Wide shot, 35 mm lens, of a snowy Himalayan mountainside with dark pines [LOC_INDRAKILA] under a clear cold sky: a huge black "
     "wild boar the size of a bull [CR_BOAR] charging down the snowy slope toward screen-left with snow flying from its hooves; at "
     "the screen-left edge the matted-haired archer in a black deerskin [ARJ_E] drawing the very tall dark bow [OBJ_GANDIVA]; at the "
     "screen-right edge among the pines a glowing golden hunter [SHV_A] drawing a great bow",
     motion(6, "the boar charges down the slope with snow spraying from its hooves", "two arrows from opposite sides strike its flank at the same instant and it tumbles into the deep snow", "Slow pan following the boar", "thundering hooves in snow, two bowstrings and a heavy thud"),
     6, 3, 'Vids W4', 'HIMALAYA_COLD', 'Indrakila, cold clear day; Arjuna left, hunter right', 'one boar; two archers; two arrows hit together; hunter face lost in light',
     amb='AMB_SNOW_WIND', fx='SFX_BOAR_CHARGE@0.0;SFX_TWO_ARROWS@3.2', risk='high: animal + two archers; Day-0 C11', notes='CE 3.40.')
shot('TT-EXL-06', 'SQ_EXILE', 'S2 the Kirata', 'AC', 'ARJ_E;SHV_A;OBJ_GANDIVA;LOC_INDRAKILA',
     "Over-the-shoulder medium-wide shot, 35 mm lens, from behind the matted-haired archer [ARJ_E] at screen-left with the very "
     "tall dark bow [OBJ_GANDIVA] drawn, toward an immense hunter [SHV_A] at screen-right among snowy pines, whose whole body glows "
     "with warm golden light like a golden tree so that his face dissolves into light, hide garments, wild hair bound with vines; "
     "clear cold sky; snow drifting in the air",
     motion(6, "the archer looses arrow after arrow at the glowing hunter", "each arrow vanishes into the golden light around the hunter, who stands unmoved as the light grows", "Slow arc to the right", "bowstrings, whooshing arrows and cold wind"),
     6, 3, 'Vids W4', 'HIMALAYA_COLD', 'Indrakila; hunter right, Arjuna left', 'hunter has no sharp face; golden glow; arrows vanish; two arms each',
     amb='AMB_SNOW_WIND', fx='SFX_ARROWS_RAPID@0.5', risk='high: deity look may drift; Day-0 C12', notes='CE 3.40.31-39 (he swallows the arrows and the bow).', hero=True)
shot('TT-EXL-07', 'SQ_EXILE', 'S2 the Kirata', 'AC', 'ARJ_E;LOC_INDRAKILA',
     "Wide shot, 35 mm lens, of the matted-haired archer in a black deerskin [ARJ_E] kneeling in the snow among dark pines with "
     "his head bowed and his hands folded, inside a tall column of warm golden light falling from the clear sky, snowflakes "
     "glittering in the light",
     motion(6, "golden light pours down around him and the falling snowflakes glitter", "he slowly lifts his face into the light with his eyes closed", "Slow crane up", "soft wind"),
     6, 2, 'Vids W4', 'HIMALAYA_COLD', 'Indrakila; light from above', 'kneeling; hands folded; light column; no other figure', amb='AMB_SNOW_WIND',
     fx='SFX_RISER_LIGHT@1.0', notes='Pashupata granted (1.1.109).')
shot('TT-EXL-08', 'SQ_EXILE', 'S3 the Yaksha', 'AC', 'YUD_E;BHM_D;ARJ_E;NAK_D;SAH_D;CR_CRANE;LOC_DVAITA_LAKE',
     "Wide shot, 35 mm lens, of a still forest lake at dusk [LOC_DVAITA_LAKE] with clear water reflecting a pale sky; on the grassy "
     "bank four brothers in black deerskins with matted hair, the giant [BHM_D], the archer [ARJ_E] and the twins [NAK_D] [SAH_D], lie motionless as if asleep, and the "
     "long-bearded king [YUD_E] kneels beside them looking up; on a dead branch over the water stands one tall white crane "
     "[CR_CRANE]; reeds and tall dark trees around; soft pale dusk light",
     motion(8, "the king slowly raises his head toward the crane as mist drifts across the water", "the white crane spreads its wings once and folds them, and the still water ripples", "Very slow push-in", "still water, a crane's wing beat and crickets at dusk"),
     8, 3, 'Vids W4', 'LAKE_DUSK', 'Lake, dusk; crane right; brothers left', 'exactly four lying + one kneeling; one crane; still water',
     amb='AMB_LAKE_DUSK', risk='med: five people; refusal risk "dead bodies" -> wording "as if asleep"', notes='CE 3.296-297.', hero=True)
shot('TT-EXL-09', 'SQ_EXILE', 'S3 the Yaksha', 'AC', 'YUD_E;LOC_DVAITA_LAKE',
     "Close-up, 85 mm lens, of the long-bearded king with matted hair [YUD_E] kneeling by the lake at dusk, facing screen-right, his "
     "head inclined as if listening, calm eyes looking up toward something above the water; pale dusk light reflected from the "
     "water on his face",
     motion(6, "he listens perfectly still as his eyes lift", "he draws a slow breath and his lips part as if to answer", "Very slow push-in", "still water and crickets"),
     6, 2, 'Vids W4', 'LAKE_DUSK', 'Lake, dusk; he looks up-right', 'Yudhishthira face (same as YUD_D, older); lips do not speak', amb='AMB_LAKE_DUSK')
shot('TT-EXL-10', 'SQ_EXILE', 'S4 Virata', 'AC', 'ARJ_G;UTR_A;OBJ_GANDIVA;X_ARMY;LOC_VIRATA_PLAINS',
     "Low tracking wide shot, 24 mm lens, of a single bronze-trimmed war chariot drawn by four horses and flying an orange ape "
     "banner, racing across the open grazing plains of Matsya [LOC_VIRATA_PLAINS] toward screen-right, a young prince [UTR_A] at the "
     "reins and the braided archer in a bronze cuirass [ARJ_G] standing tall behind him drawing the very tall dark bow "
     "[OBJ_GANDIVA]; ahead, a huge army [X_ARMY] under a cloud of dust on the horizon; herds of white cattle scattering; bright "
     "noon sun",
     motion(8, "the chariot races toward screen-right, wheels throwing up dust, the archer drawing his bow", "he looses an arrow toward the distant army as the white cattle scatter around the wheels", "Low tracking shot alongside the chariot", "galloping hooves, rattling wheels, a bowstring and wind"),
     8, 3, 'Vids W4', 'VIRATA_NOON', 'Matsya plains, noon; chariot races right', 'four horses; ape banner; braid and bangles on Arjuna; one young driver',
     amb='AMB_PLAIN_NOON', fx='SFX_CHARIOT_RUN@0.0', alt=True, notes='CE 4.36-61. Respectful portrayal (no mockery).')
shot('TT-EXL-11', 'SQ_EXILE', 'S4 Virata', 'AC', 'X_ARMY;LOC_VIRATA_PLAINS',
     "Wide shot, 24 mm lens, of the huge Kuru army [X_ARMY] on the plains of Matsya at noon, thousands of warriors on chariots, "
     "elephants and horses facing screen-left, many of them drowsy and slumping in their seats; dust in the air; bright noon sun",
     motion(8, "a wave passes through the army as the warriors sway and slump forward", "weapons slip from their hands and banners droop as the whole host falls asleep", "Slow pan left", "wind and the clatter of dropping weapons"),
     8, 2, 'Vids W4', 'VIRATA_NOON', 'Matsya plains, noon; host faces left', 'everyone slumps; nobody hurt', amb='AMB_PLAIN_NOON',
     risk='med', alt=True, notes='CE 4.61.8-15 (sammohana). ALT.')
shot('TT-EXL-12', 'SQ_EXILE', 'S5 the embassy', 'AC', 'KRS_B;BHS_C;DRO_C;VID_B;SNJ_B;X_KINGS;LOC_HASTINAPURA_COURT',
     "Wide shot, 24 mm lens, of the great royal assembly hall of Hastinapura [LOC_HASTINAPURA_COURT] in morning light: in the "
     "centre, seen from behind, the envoy in royal yellow silk with a gold headband and one peacock feather [KRS_B] stands with his "
     "arms slightly raised, and an overwhelming golden-white light pours out of his body in every direction, filling the hall; "
     "around him dozens of kings [X_KINGS], " + KINGS_DRESS + ", shield their eyes with their arms and turn away; at screen-right only the white-bearded "
     "grandsire [BHS_C], the dark wiry teacher [DRO_C], the slender counsellor [VID_B] and the lean bard in a white turban [SNJ_B] "
     "stand gazing at him with folded hands",
     motion(10, "the golden-white light pulses outward from the envoy and fills the hall as the kings cower and cover their eyes", "the four elders stand still with folded hands, gazing into the light", "Very slow crane up", "a deep rising hum of wind rushing through the hall"),
     10, 3, 'Vids W4', 'EMBASSY_LIGHT', 'Court, morning; envoy centre from behind; four seers right', 'four named seers distinct; light from Krishna; kings shield eyes; two arms on Krishna',
     amb='-', fx='SFX_SUB_SWELL@0.5;SFX_RISER_LIGHT@0.0', risk='high: deity iconography drift; Day-0 C13; fallback: light + reactions only',
     notes='CE 5.129.12-13: only Drona, Bhishma, Vidura, Sanjaya and the rishis receive divine sight.', hero=True)
shot('TT-EXL-13', 'SQ_EXILE', 'S5 the embassy', 'AC', 'KUN_D;KRS_B',
     "Medium-wide shot, 35 mm lens, of the grey-haired queen mother in plain white cotton [KUN_D] standing alone before a golden "
     "chariot yoked to four horses in the quiet sandstone courtyard of a noble house, looking up with tears, and the envoy in royal yellow silk [KRS_B] stepping down toward her "
     "with both hands held out in comfort; morning light",
     motion(6, "she looks up at him with tears as he steps down from the chariot", "he takes both her hands gently in his", "Slow push-in", "wind and a horse snorting"),
     6, 2, 'Vids W4', 'EMBASSY_LIGHT', 'Courtyard, morning', 'Kunti grey hair, white; Krishna locked look; two people', amb='AMB_PLAIN_NOON',
     alt=True, notes='CE 1.1.120. ALT.')
shot('TT-EXL-14', 'SQ_EXILE', 'S6 the refusal', 'ON', 'DUR_D;LOC_HASTINAPURA_COURT',
     "Medium close-up, 50 mm lens, of the king [DUR_D] seated calmly on a lion-footed throne in the great royal assembly hall of "
     "Hastinapura [LOC_HASTINAPURA_COURT], facing screen-left, jewelled diadem, black-and-gold silk, grey in his thick moustache, "
     "cold calm eyes, his right hand raised with thumb and forefinger almost touching; morning light from high windows; "
     "out-of-focus pillars and courtiers behind",
     dialogue('The king', 'to the assembly', 'a calm, low, cold and absolutely certain voice of a man of about forty-eight', L('TL19'),
              'His raised thumb and forefinger come almost together as he speaks', 'Slow push-in', 'a faint airy hall tone'),
     12, 3, 'Vids W4', 'COURT_COLD', 'Court, morning; Duryodhana right of frame facing left', 'Duryodhana face (DUR_C older); fingers almost touch; 10 words exact; no shouting',
     speaker='DUR_D', line='TL19', amb='AMB_HALL', notes='Trailer stinger.', hero=True)

# ======================= SQ_WAR (Vids, W3) =======================
WAR_LIGHT = ("harsh midday top light burning through towering clouds of drifting dust, the sun a pale disc, great shafts of light "
             "breaking through the dust onto glinting bronze and gold, the light amber and soft-edged in the dust, the sky steel-grey "
             "at the edges")
WAR_CONT = "Kurukshetra battle, day; Pandavas move/aim screen-right, Kauravas screen-left"
shot('TT-WAR-01', 'SQ_WAR', 'S1 the grandsire', 'AC', 'BHS_D;OBJ_CHARIOT_BHISHMA;CR_HORSE_WHITE;LOC_KURU_PLAIN',
     "Medium shot, 35 mm lens, of the white-bearded grandsire in white armour [BHS_D] standing high on the fighting platform of his "
     "grand silver chariot [OBJ_CHARIOT_BHISHMA] under its white parasol, his charioteer driving the four white horses "
     "[CR_HORSE_WHITE] from the low front box, in the thick of battle on the plain of Kurukshetra, facing screen-left, drawing his "
     "great white bow with an arrow nocked whose head glows silver-white like moonlight; dust and smoke around him, the golden "
     "palm banner with five stars above; " + WAR_LIGHT,
     motion(6, "he looses an arrow and at once draws and looses another, and another, in a steady rhythm, each arrow splitting in flight into a fan of silver-white glowing arrows that trail pale light", "streams of silver-white arrows pour from his bow toward screen-left like a moonlit storm as the charioteer holds the rearing white horses", "Slow push-in", "rapid bowstring twangs, whooshing arrows and distant clashing metal"),
     6, 3, 'Vids W3', 'WAR_DUST', WAR_CONT, 'Bhishma shoots left; his charioteer in front; four white horses; palm banner; silver-white glow on his arrows only', amb='AMB_BATTLE_DAY',
     fx='SFX_ARROWS_RAPID@0.5', notes='1.1.125 (ten thousand chariot-warriors a day).', hero=True)
shot('TT-WAR-02', 'SQ_WAR', 'S2 the storm', 'AC', 'X_ARMY;LOC_KURU_PLAIN',
     "Wide shot, 24 mm lens, of the left-hand army's front line of infantry [X_ARMY] on the dusty plain raising large round shields "
     "above their heads as a dark cloud of tens of thousands of arrows with ember-glowing heads arcs down toward them from "
     "screen-right, darkening the sun, the shield wall running on to the horizon; dust; "
     + WAR_LIGHT,
     motion(8, "the dark cloud of arrows rushes down from screen-right", "the arrows strike the raised shields like hail in showers of bright sparks and the soldiers brace under them", "Slow tilt down from the sky to the shield wall", "a rising whistle of thousands of arrows, then arrows drumming on shields"),
     8, 2, 'Vids W3', 'WAR_DUST', WAR_CONT, 'arrows come from the right; shields up; nobody hurt on screen', amb='AMB_BATTLE_DAY',
     fx='SFX_ARROW_CLOUD@0.0;SFX_SHIELD_HAIL@4.2', risk='med: Day-0 C1', hero=True)
shot('TT-WAR-03', 'SQ_WAR', 'S3 the wheel', 'AC', 'X_ARMY;OBJ_CHARIOT_ABHIMANYU;LOC_KURU_PLAIN',
     "Extreme high top-down aerial shot, 24 mm lens, of a colossal circular battle formation of tens of thousands of chariots, "
     "elephants and soldiers [X_ARMY] arranged in concentric spiralling rings like a great wheel that fills the frame on the "
     "red-brown plain, the endless hosts beyond it to the horizon, dust drifting, and one "
     "small gold-plated chariot [OBJ_CHARIOT_ABHIMANYU] entering through a narrow gap in the outer ring; harsh midday sun casting "
     "short shadows",
     motion(8, "the rings of the formation slowly turn like a great wheel", "the small golden chariot drives through the gap toward the centre and the ring closes behind it", "Slow descending aerial", "a deep rumble of thousands of wheels and hooves and distant war drums"),
     8, 3, 'Vids W3', 'WAR_DUST', 'Kurukshetra, day 13; top-down', 'concentric rings; one golden chariot; ring closes', amb='AMB_BATTLE_DAY',
     fx='SFX_WAR_DRUMS_FAR@0.0', risk='high: Day-0 C2', notes='CE 7.33-35. The turning wheel is our visual (NR).', hero=True)
shot('TT-WAR-04', 'SQ_WAR', 'S3 the wheel', 'AC', 'ABH_A;OBJ_CHARIOT_ABHIMANYU;LOC_KURU_PLAIN',
     "Medium shot, 35 mm lens, of the sixteen-year-old warrior in bronze-scaled armour [ABH_A] standing on a small gold-plated "
     "chariot with four young tawny horses in golden trappings [OBJ_CHARIOT_ABHIMANYU], driving into a wall of enemy chariots and "
     "elephants, facing screen-right, drawing his bow with a fearless half-smile, the arrowhead glowing gold with a red edge; dust; " + WAR_LIGHT,
     motion(6, "he looses arrows rapidly to the left and right, each leaving a gold streak edged in red, as the chariot charges forward", "enemy warriors fall back in front of him and the chariot plunges deeper into the dust", "Fast tracking shot alongside the chariot", "galloping hooves, rattling wheels, bowstrings and clashing metal"),
     6, 3, 'Vids W3', 'WAR_DUST', WAR_CONT, 'Abhimanyu faces right; youthful face; four horses', amb='AMB_BATTLE_DAY',
     fx='SFX_CHARIOT_RUN@0.0;SFX_ARROWS_RAPID@1.0', risk='high: Day-0 C3', notes='No death shown (spoiler rule).', hero=True)
shot('TT-WAR-05', 'SQ_WAR', 'S4 the night battle', 'AC', 'X_ARMY;LOC_KURU_PLAIN',
     "Wide shot, 24 mm lens, of the night battle on the plain of Kurukshetra: two armies clash under thousands of oil lamps and "
     "torches held on chariots, on elephants and by soldiers, a sea of tens of thousands of small flames running to the horizon and "
     "lighting the dust and smoke gold and orange; the "
     "dark night sky stays plain",
     motion(8, "the lit chariots and elephants surge forward with the lamp flames streaming in the wind", "the two lines meet in a clash of glinting weapons and swirling sparks", "Slow aerial glide forward", "clashing metal, hooves, trumpeting elephants and crackling flames"),
     8, 2, 'Vids W3', 'WAR_NIGHT', 'Kurukshetra, night 14; Pandavas left', 'thousands of lamps; plain dark sky; no gore', amb='AMB_BATTLE_NIGHT',
     risk='high: Day-0 C4', notes='CE 7.138.12-14 (lamps light the whole army).', hero=True)
shot('TT-WAR-06', 'SQ_WAR', 'S4 the night battle', 'AC', 'GHT_A;X_ARMY;LOC_KURU_PLAIN',
     "Low-angle wide shot, 24 mm lens, of the giant warrior [GHT_A] with a bald shining head and iron armour hung with small bells, "
     "hovering in the night sky above the battlefield and drawing a huge bow, wrapped in swirling violet-black smoke of illusion, "
     "while a rain of stones and arrows falls from the darkness around him onto the lamp-lit army below [X_ARMY]; torchlight from "
     "below lights him orange; the dark night sky stays plain",
     motion(6, "he looses arrows downward as a shower of stones falls from the darkness around him", "he spreads his huge arms wide and the shower of stones grows heavier", "Slow tilt up", "falling stones, whooshing arrows and deep wind"),
     6, 3, 'Vids W3', 'WAR_NIGHT', 'Kurukshetra, night 14', 'one giant; bald head; two arms; stones fall; plain sky',
     amb='AMB_BATTLE_NIGHT', fx='SFX_STONE_RAIN@0.5', risk='high: Day-0 C5 (also re-run on Vids)', notes='CE 7.150.70.', hero=True)
shot('TT-WAR-07', 'SQ_WAR', 'S5 sunset', 'AC', 'OBJ_CHARIOT_ARJUNA',
     "Wide silhouette shot, 50 mm lens, of a single war chariot with four horses and a streaming banner [OBJ_CHARIOT_ARJUNA] racing "
     "along a low ridge toward screen-right against an enormous deep ember-orange setting sun, an archer standing tall in it with a drawn "
     "bow, dust trailing behind and glowing red",
     motion(6, "the chariot races across the face of the setting sun", "the dust billows behind it, glowing red in the low light", "Slow pan right following the chariot", "galloping hooves, rattling wheels and wind"),
     6, 2, 'Vids W3', 'WAR_SUNSET', 'Kurukshetra, sunset; races right', 'four horses in silhouette; huge sun; one archer', amb='AMB_PLAIN_DUSK',
     fx='SFX_CHARIOT_RUN@0.0', notes='Craft v2: in the trailer finale under TL16 (Time destroys all peoples).')
shot('TT-WAR-08', 'SQ_WAR', 'S6 the duel', 'AC', 'KRN_E;OBJ_CHARIOT_KARNA;LOC_KURU_PLAIN',
     "Medium close-up, 50 mm lens, of the tall golden-bronze warrior in bronze-scaled armour [KRN_E] standing on his dark "
     "bronze-and-gold chariot [OBJ_CHARIOT_KARNA] under a golden elephant-rope banner, facing screen-left, drawing a great bow to "
     "his ear, eyes fixed, jaw set, the arrowhead beginning to glow molten sun-gold; harsh afternoon sun through drifting dust",
     motion(6, "he draws the string slowly to his ear, the bow creaking, his eyes narrowing, as the glow at the arrowhead swells into a molten sun-gold flame", "he holds at full draw, utterly still, as golden sparks lift off the arrowhead and dust drifts across his face", "Slow push-in", "a creaking bow, wind and distant drums"),
     6, 3, 'Vids W3', 'WAR_DUST', WAR_CONT + '; Karna aims LEFT', 'Karna bare earlobes, bronze scales; aims left; elephant-rope banner',
     amb='AMB_BATTLE_DAY', fx='SFX_BOW_DRAW@1.0', hero=True)
shot('TT-WAR-09', 'SQ_WAR', 'S6 the duel', 'AC', 'ARJ_H;OBJ_GANDIVA;OBJ_CHARIOT_ARJUNA;LOC_KURU_PLAIN',
     "Medium close-up, 50 mm lens, of the archer-prince in war dress [ARJ_H] standing in the golden-brown chariot "
     "[OBJ_CHARIOT_ARJUNA] under the orange ape banner, facing screen-right, drawing the very tall dark bow with small gold bosses "
     "[OBJ_GANDIVA] to his ear, eyes fixed, jaw set, the arrowhead beginning to glow white-gold; harsh afternoon sun through drifting dust",
     motion(6, "he draws the string slowly to his ear, the bow creaking, his eyes narrowing, as the white-gold glow at the arrowhead brightens like a small sun, heat shimmer rippling around it", "he holds at full draw, utterly still, as white sparks lift off the arrowhead and dust drifts across his face", "Slow push-in", "a creaking bow, wind and distant drums"),
     6, 3, 'Vids W3', 'WAR_DUST', WAR_CONT + '; Arjuna aims RIGHT', 'Arjuna aims right; gold bosses on bow; ape banner', amb='AMB_BATTLE_DAY',
     fx='SFX_BOW_DRAW@1.0', notes='Mirror of WAR-08; cut them as a pair.', hero=True)
shot('TT-WAR-10', 'SQ_WAR', 'S7 the maces', 'AC', 'OBJ_MACE_BHIMA;OBJ_MACE_DURYODHANA',
     "Close-up, 50 mm lens, of two huge iron maces, one with a ribbed round head [OBJ_MACE_BHIMA] swinging in from screen-left and "
     "one with a gold-chased round head [OBJ_MACE_DURYODHANA] swinging in from screen-right, an instant before they meet in the air, "
     "the powerful forearms of two warriors at the edges of frame; dust and harsh light; the background a blur of a dusty field",
     motion(6, "the two maces swing toward each other", "they collide in slow motion with a burst of bright sparks hanging in the air and a ring of dust blasting outward across the ground, and the arms recoil", "Slow push-in", "two maces whooshing and one huge metallic clang"),
     6, 3, 'Vids W3', 'WAR_DUST', 'Battlefield, day; left mace = Bhima, right = Duryodhana', 'two maces; sparks on impact; no faces',
     amb='-', fx='SFX_MACE_CLASH@3.0', risk='med: Day-0 C6', notes='The trailer cuts on the spark into silence.', hero=True)
shot('TT-WAR-11', 'SQ_WAR', 'S2 the storm', 'AC', 'CR_ELEPHANT_WAR;X_ARMY;LOC_KURU_PLAIN',
     "Low-angle wide shot, 24 mm lens, of a line of six colossal war elephants [CR_ELEPHANT_WAR] with bronze-capped, gold-ringed "
     "tusks, gold forehead plates and red-and-gold caparisons hung with bells, charging toward the camera across the dusty plain, "
     "two archers in each gilded howdah, the host behind them running to the horizon in a huge cloud of dust; " + WAR_LIGHT,
     motion(6, "the elephants charge forward in slow motion with their ears spread and dust bursting under their feet", "the lead elephant raises its trunk high as it thunders closer", "Slow pull back", "thundering footfalls and trumpeting elephants"),
     6, 2, 'Vids W3', 'WAR_DUST', WAR_CONT, 'six elephants; two tusks each; one trunk each', amb='AMB_BATTLE_DAY',
     fx='SFX_ELEPHANT_CHARGE@0.0', risk='med: Day-0 C7', notes='Slow-motion place 4 of 4.', hero=True)
shot('TT-WAR-12', 'SQ_WAR', 'S2 the storm', 'AC', 'X_ARMY;LOC_KURU_PLAIN',
     "Wide shot from behind, 35 mm lens, of a long line of archers of the left-hand army [X_ARMY] standing shoulder to shoulder on "
     "the dusty plain from one edge of the frame to the other, drawing tall bamboo longbows aimed high toward the distant enemy "
     "host that fills the plain to the horizon under its banners; harsh morning sun",
     motion(6, "all the archers draw together and thousands of bows bend at once", "they release together and a vast cloud of arrows rises into the sky, their heads flashing in the sun like sparks", "Slow crane up", "hundreds of bowstrings creaking, then snapping at once, and the whoosh of the arrow cloud"),
     6, 2, 'Vids W3', 'WAR_DUST', WAR_CONT, 'archers seen from behind; volley rises', amb='AMB_BATTLE_DAY', fx='SFX_VOLLEY@3.0',
     risk='med: combat filter; Day-0 V5', notes='Day-0 test V5 on Vids W3.')
shot('TT-WAR-13', 'SQ_WAR', 'S2 the storm', 'AC', 'LOC_KURU_PLAIN',
     "Low ground-level close-up, 24 mm lens, of a spoked wooden chariot wheel with a bronze rim racing past through the dust toward "
     "screen-right, the hooves of horses blurred at the edge of frame, dust and small stones flying; " + WAR_LIGHT,
     motion(6, "the wheel thunders past close to the lens, throwing up dust and stones", "the dust cloud swirls in its wake", "Fast pan right following the wheel", "a rattling wheel, hooves and flying stones"),
     6, 2, 'Vids W3', 'WAR_DUST', WAR_CONT, 'one wheel, spokes stable; moves right', amb='AMB_BATTLE_DAY', fx='SFX_CHARIOT_RUN@0.0',
     risk='low', notes='Craft v2: in the war montage after the wheel formation (wheel to wheel). Also usable as a Virata insert.')

shot('TT-WAR-14', 'SQ_WAR', 'S2 the storm', 'AC', 'FAV_ARROW;X_ARMY;LOC_KURU_PLAIN',
     "Low aerial tracking shot, 35 mm lens, exactly as in the owner's image [FAV_ARROW] but flying toward screen-right: one long arrow with a "
     "burning iron head, cord bindings and grey feathers streaks low over the dusty plain of Kurukshetra [LOC_KURU_PLAIN], its head blazing "
     "white-gold like pure fire, wrapped in white shock rings, sparks and a trail of black smoke; below and ahead the enemy host [X_ARMY] of "
     "chariots, horsemen and war elephants fills the plain under its banners; warm low late-afternoon sun, long shadows, golden dust haze; "
     "the shaft is plain carved wood with no letters, signs or writing on it",
     motion(6, "the blazing arrow rips forward toward screen-right low over the plain, the shock rings bursting outward one after another, sparks and smoke streaming back, the host below in motion blur", "it climbs and bursts into a radiant sunburst of thousands of white-gold arrows of fire that fan out across the golden sky and streak down toward the far ranks, until the frame flashes white; real fire, smoke and heat shimmer, sparks with motion blur that fall with gravity; never a cartoon, game or anime look, no neon outlines", "The camera flies with the arrow, just beside it, and rises with it", "a deep thunderous bowstring twang, the roar of fire, a rising whistle and then a thunderclap", split=2),
     6, 3, 'Vids W3', 'WAR_DUST', 'Kurukshetra, day three, late afternoon, the sun low and golden (B86: no jump to a violet storm); Pandavas aim screen-right; the arrows fly screen-right',
     "the owner's arrow kept as it is; it flies toward screen-right; no letters on the shaft; one blazing arrow first, then thousands of white-gold fire arrows; the frame flashes white before any arrow lands; nothing is struck on screen; real fire, smoke and light (B86)",
     risk="med: the mirror or the letter fix may change the arrow; fallback: the owner's image with only the letters removed; never flip a picture that carries the ✦ mark (B46)", amb='AMB_BATTLE_DAY', fx='SFX_ARROW_WHISTLE@0.0',
     notes="The Mahendra weapon (B56; B86: the owner's own arrow is the base). CE 6.55.110-111: Arjuna draws Gandiva with both arms and calls up the Mahendra weapon; nets of arrows the colour of pure fire hold back every division. 6.55.105: the bow sounds like thunder. The light stays the golden afternoon of the shots before it (the Bible's note on the jump from day to a violet storm, B85). Arrow-cam at most once in a montage, never in drama.")


# B89 (owner, from the Gemini plan: a small "dhamaka" in the teaser): the two divine weapons meet in the air (CE 8.67.8-11).
shot('TT-WAR-15', 'SQ_WAR', 'S6 the duel', 'AC', 'LOC_KURU_PLAIN;X_ARMY',
     "Extreme wide shot, 24 mm lens, low over the dusty plain of Kurukshetra [LOC_KURU_PLAIN] in warm late-afternoon light: from screen-left a "
     "single arrow blazing white-gold like a small sun and from screen-right a single arrow blazing deep molten orange meet in the air at the "
     "centre of the frame high above the plain; at the point where they meet a sphere of blinding white light, a ring of fire and a "
     "shock wave of dust bursting outward across the ground, sparks falling with gravity; far below, tiny chariots and both hosts [X_ARMY] "
     "under their banners, the soldiers thrown back and shielding their eyes; real fire, smoke, dust and heat shimmer, as if filmed",
     motion(6, "the two blazing arrows streak toward each other from the two sides of the frame and meet at the centre in a blinding burst of white light and a ring of fire", "the shock wave rolls outward over the plain, lifting a wall of dust and throwing the tiny soldiers back, sparks falling slowly with gravity, the light fading back to golden afternoon; no lightning, no electric arcs, no neon, never a cartoon or game look", "Static camera held still, with a slight shake on the impact", "two rising whistles, one huge deep boom and then the rumble of the shock wave", split=2),
     6, 3, 'Vids W3', 'WAR_DUST', "Kurukshetra, day seventeen, late afternoon; Arjuna's arrow from screen-left (white-gold), Karna's from screen-right (molten orange)",
     'two arrows only, meeting in the air; white-gold from the left, orange from the right; no lightning; real fire and dust; no faces needed; nothing is struck on screen',
     risk='med: the impact may look like a cartoon; keep it to fire, dust and light', amb='AMB_BATTLE_DAY', fx='SFX_SUB_HIT@1.5',
     notes="B89. CE 8.67.8-11: after Krishna's reproach Karna fights on: brahmastra against Arjuna's, Varuna against Arjuna's fire. Cut after WAR-08 (Karna draws, aims screen-left) and before WAR-14.", hero=True)

# ======================= SQ_GFX (Flow) =======================
shot('TT-GFX-01', 'SQ_GFX', 'cards', 'MU', 'GFX_PLATE',
     "A black void with slow molten-gold embers, glittering gold dust and thin smoke drifting upward, faint heat shimmer, one slow "
     "horizontal amber light flare crossing the centre once; the centre of the frame stays open and empty",
     motion(8, "molten-gold embers drift slowly upward through thin smoke", "one slow horizontal amber flare crosses the centre once and fades", "Very slow push-in", "a soft low wind"),
     8, 2, 'Flow (Omni 1.2)', 'TITLE_GOLD', 'Plate behind every card; centre stays empty for type', 'no text; embers; centre empty; no stars',
     amb='-', fx='SFX_EMBER_CRACKLE@0.0', notes='Cards are typeset in post on this plate (BUILD_SPEC).')


# ======================= Craft v2 (5 Dec, night): joins made in camera, and native 9:16 twins =======================
# A join out: the last second of the clip hands the cut to the next shot (dust, a pillar, a body, a light flare).
# The edit joins them with the matching transition in edit_plan.csv (wipe = 0.33 s blend; flash = white frames).
JOIN_OUT = {
    'TT-FLD-01': ('dust', "the camera tips down and dives into a drifting wall of dust until the dust fills the whole frame"),
    'TT-HALL-04': ('pillar', "a carved golden pillar slides close past the lens and fills the whole frame"),
    'TT-HALL-09': ('body', "a courtier in dark silk crosses close in front of the lens from left to right and fills the whole frame"),
    'TT-EXL-01': ('dust', "a gust of wind sweeps a cloud of grey dust across the lens until it fills the whole frame"),
    'TT-FLD-07': ('flare', "the white-gold light flares until the whole frame burns white"),
    'TT-FLD-11': ('flare', "a flare of dawn light sweeps across the lens and the whole frame burns white"),
}


def _join_out(s, kind, text):
    import re as _re
    mp, sec = s['motion_prompt'], s['sec']
    m = _re.search(r'\[00:(\d\d)-00:%02d\]' % sec, mp)
    a = mp.find(' ' + LOOK)
    pre = mp[:a].rstrip().rstrip('.')
    cam = pre.rsplit('. ', 1)[-1]
    mp = mp.replace(m.group(0), ts(int(m.group(1)), sec - 1), 1)
    mp = mp.replace(' %s. %s' % (cam, LOOK), ' %s %s. %s. %s' % (ts(sec - 1, sec), text[0].upper() + text[1:], cam, LOOK), 1)
    s['motion_prompt'] = mp
    s['transition'] = 'out: ' + kind
    s['notes'] = (s['notes'] + ' ' if s['notes'] else '') + 'Craft v2 join out (%s) in the last second.' % kind


for _s in S:
    if _s['shot'] in JOIN_OUT:
        _join_out(_s, *JOIN_OUT[_s['shot']])

# Native 9:16 twins for the Instagram reels: the same moment composed for a tall frame (frame and clip made again in 9:16).
# B86: Vids turned the nut dice into pip cubes after 1.5 s (HALL-02, HALL-05, B83): say it in every motion prompt with the dice
for _s in S:
    if 'OBJ_DICE' in _s['refs'].split(';'):
        _s['motion_prompt'] += ' The two dice stay dark wrinkled vibhitaka nuts the whole time: never cubes, never dots or pips.'

VERTICAL = ['TT-HALL-13', 'TT-HALL-05', 'TT-HALL-06', 'TT-HALL-08', 'TT-FLD-10', 'TT-FLD-07', 'TT-FLD-11', 'TT-WAR-14']
V_COMPOSE = ("Composed for a tall vertical 9:16 frame: the subject fills the centre column, the eyes or the key object in the upper "
             "third, with headroom kept for subtitles at the bottom. ")


def vertical_twin(s):
    """Called by make_kit.py after the craft pass, so the twin inherits the finished prompts and design columns."""
    v = dict(s)
    v['shot'] = s['shot'] + 'V'
    v['frame_id'] = 'F-' + v['shot']
    fp = s['frame_prompt']
    if fp:
        fp = fp.replace('full-bleed 16:9', 'full-bleed vertical 9:16')
        i = fp.find('One single continuous shot showing one moment')
        fp = fp[:i] + V_COMPOSE + fp[i:]
    v['frame_prompt'] = fp
    v['takes'] = 2
    v['platform_hint'] = s['platform_hint'] + ' 9:16'
    v['hero'] = False
    v['transition'] = 'cut'
    v['make_order'] = s['make_order'] + ' twin (after %s)' % s['shot']
    v['anchor'] = 'F-' + s['shot']
    v['ref_stack_frame'] = ';'.join(['F-' + s['shot']] + [x for x in s['ref_stack_frame'].split(';') if x != 'F-' + s['shot']])[:400]
    v['ref_stack_motion'] = s['ref_stack_motion'].replace('START=F-' + s['shot'], 'START=F-' + v['shot'])
    v['chain'] = 'V native 9:16 twin of %s' % s['shot']
    v['notes'] = 'Native 9:16 twin of %s for the reels (Craft v2): same refs, light and moment, composed for a tall frame. Make after %s is approved.' % (s['shot'], s['shot'])
    return v
