# Cinema-craft layer for Handoff 1: camera and lighting libraries, scene DNA, per-shot camera/light design,
# reference stacks and join types (M, J0, J1, J2 in the chain column). make_kit.py calls apply_craft() before it writes anything.
# Sources of the vocabulary: the owner's five reference screenshots (12 + 12 camera moves, 24 shot types,
# 34 + 20 lighting styles) plus standard film grammar; period adaptations are ours (no electric light in the epic).
import re

# ---------------------------------------------------------------- camera library
# (id, family, name, source, prompt phrase, what it says, where we use it, AI risk and fix)
CAM = [
 ('SZ_EST', 'size', 'Establishing shot', 'shots24 #1', 'Establishing shot: the whole place and the time of day in one frame, people small within it', 'where and when; the rules of the space', 'HALL-12, FLD-01, RISE-01, EXL-12', 'tiny faces smear: keep faces far and small, no face larger than a thumbnail'),
 ('SZ_EWS', 'size', 'Extreme wide', 'shots24 #2', 'Extreme wide shot, figures tiny against the land and sky', 'scale, fate, loneliness', 'FLD-01, RISE-05, EXL-01', 'crowds melt: give the crowd a shape (rows, ranks, banners) and a direction'),
 ('SZ_WS', 'size', 'Wide', 'shots24 #3', 'Wide shot, full figures with space around them', 'geography: who stands where', 'HALL-10, EXL-05, WAR-02', 'ok'),
 ('SZ_FS', 'size', 'Full shot', 'shots24 #4', 'Full shot, the whole figure from head to feet', 'body language, costume, stance', 'character sheets, RISE-04', 'feet cut off: say "feet visible"'),
 ('SZ_MWS', 'size', 'Medium-wide', 'film grammar', 'Medium-wide shot, full figures filling most of the height', 'action with faces still readable', 'HALL-09, HALL-11, FLD-02, FLD-03', 'ok'),
 ('SZ_COWBOY', 'size', 'Cowboy (medium-full)', 'shots24 #5', 'Medium-full shot from mid-thigh up, the weapon at the hip in frame', 'readiness to fight', 'warriors with maces and bows (Film 1-3)', 'ok'),
 ('SZ_MS', 'size', 'Medium', 'shots24 #6', 'Medium shot from the waist up', 'action and face together', 'FLD-09, RISE-02, WAR-01', 'ok'),
 ('SZ_MCU', 'size', 'Medium close-up', 'shots24 #7', 'Medium close-up from mid-chest up', 'dialogue default; thought', 'all ON lines', 'lip sync drifts after 8 s: keep the camera simple'),
 ('SZ_CU', 'size', 'Close-up', 'shots24 #8', 'Close-up of the face from the chin to the top of the head', 'emotion', 'FLD-07, NGT-04, EXL-09', 'plastic skin: ask for pores, fine lines, sweat'),
 ('SZ_ECU', 'size', 'Extreme close-up', 'shots24 #9', 'Extreme close-up of the eyes only', 'the decisive inner moment', 'HALL-05, NGT-03', 'eyes drift apart: one eye or both eyes, never a half face'),
 ('SZ_OTS', 'size', 'Over-the-shoulder', 'shots24 #10; moves3 #3', 'Over-the-shoulder shot: the back of the shoulder and head soft in the foreground, the other face sharp beyond', 'relationship; who faces whom', 'EXL-06', 'the foreground head turns around: say "seen from behind, back of the head"'),
 ('SZ_POV', 'size', 'POV', 'shots24 #11; moves3 #8', 'Point-of-view shot through his eyes, his own hands at the lower edge of the frame', 'identification', 'the blind king has no POV: his POV is black with sound (Film 1 idea)', 'hands multiply: one pair of hands only'),
 ('SZ_TWO', 'size', 'Two-shot', 'shots24 #12; moves3 #11', 'Two-shot: both of them in one frame', 'bond or conflict', 'FLD-03, NGT-02, EXL-13', 'faces merge when touching: keep a gap'),
 ('SZ_INSERT', 'size', 'Insert', 'shots24 #13', 'Insert shot: the hands or the object fill the frame', 'the detail the story turns on', 'HALL-01 dice, FLD-04 bow, NGT-07 lamp', 'extra fingers: count them in the prompt'),
 ('AN_EYE', 'angle', 'Eye level', 'shots24 #14', 'The camera is at his eye level', 'neutral, honest', 'default for dialogue', 'ok'),
 ('AN_LOW', 'angle', 'Low angle', 'shots24 #15; moves3 #7', 'Low-angle shot looking up at him', 'power, threat, resolve', 'HALL-08 vow, EXL-14 refusal', 'chins and nostrils dominate: keep it slight (15-20 degrees) for faces'),
 ('AN_HIGH', 'angle', 'High angle', 'shots24 #16', 'High-angle shot looking down at him', 'smallness, defeat, judgement', 'HALL-07 (slight), HALL-11', 'ok'),
 ('AN_WORM', 'angle', "Worm's-eye", 'shots24 #17', "Worm's-eye view from the ground looking almost straight up", 'overwhelming force', 'WAR-06 giant, WAR-11 elephants', 'scale breaks: name what towers and what is small'),
 ('AN_BIRD', 'angle', "Bird's-eye / top shot", 'shots24 #18', "Top-down bird's-eye view looking straight down", 'fate seen from above; patterns', 'WAR-03 the wheel formation', 'perspective tilts: say "looking straight down"'),
 ('AN_DUTCH', 'angle', 'Dutch angle', 'shots24 #19', 'Dutch angle: the camera is rolled about ten degrees so the pillars and the horizon lean', 'the moral order tilts', 'HALL-09 the laughter (once per film)', 'under 6 degrees it looks like a mistake; never on Krishna or a vow'),
 ('AN_PROFILE', 'angle', 'Profile', 'shots24 #20', 'Profile shot: the face in exact side view', 'confrontation, resolve', 'duel pairs WAR-08/09 (mirror them)', 'ok'),
 ('AN_HIP', 'angle', 'Hip level', 'shots24 #21', 'The camera is at hip height', 'hands and weapons first', 'mace and sword moments', 'ok'),
 ('AN_GROUND', 'angle', 'Ground level', 'shots24 #22', "The camera is on the ground, the lens a hand's breadth above the earth", 'feet, wheels, dust: the earth carries the war', 'WAR-13, EXL-10', 'ok'),
 ('CO_FRAME', 'composition', 'Frame within a frame', 'shots24 #23', 'Composition: they are seen through a frame in the foreground (between two pillars, through an arch or the spokes of a wheel)', 'confinement; being watched', 'NGT-02', 'the frame object moves: say "fixed, out of focus"'),
 ('CO_REFLECT', 'composition', 'Reflection shot', 'shots24 #24', 'Composition: the scene is mirrored upside down in perfectly still water (or a polished floor)', 'duality, the hidden truth', 'EXL-08 the lake', 'the mirror image disagrees: keep the water perfectly still'),
 ('CO_SIL', 'composition', 'Silhouette', 'lights34 #10', 'The figures are black silhouettes against a bright sky', 'myth, anonymity, fate', 'WAR-07, FLD-08', 'ok'),
 ('CO_SYM', 'composition', 'Symmetry', 'film grammar', 'Perfectly centred symmetrical composition', 'order, ritual, power', 'HALL-12, EXL-12', 'ok'),
 ('CO_NEG', 'composition', 'Negative space', 'film grammar', 'The figure is small at the edge of a large empty frame', 'loneliness, waiting', 'HALL-10, EXL-08', 'the model fills the space: name what the space is (empty floor, still water)'),
 ('CO_FG', 'composition', 'Foreground occlusion', 'film grammar', 'A soft out-of-focus foreground element covers part of the frame edge', 'depth; we are present, hidden', 'NGT-05 lamp flame, HALL-04 pillars', 'ok'),
 ('CO_LEAD', 'composition', 'Lead room and screen direction', 'film grammar', 'He stands on the left third facing right, with open space ahead of him', 'where he is going; whose side he is on', 'every Pandava shot faces right, every Kaurava shot faces left', 'mirrored takes: QC flips are rejected, never fixed by flipping'),
 ('MV_STATIC', 'move', 'Static shot', 'film grammar', 'Static shot: the camera holds perfectly still', 'stillness, power, menace; lets the actor work', 'HALL-05, HALL-07, FLD-06, NGT-03, NGT-06, WAR-10', 'some models add drift: say what moves inside the frame (eyes, flame, mist); never write the words tripod or locked-off (MB2 §8)'),
 ('MV_CREEP', 'move', 'Creep-in', 'film grammar', 'The camera creeps forward almost imperceptibly on a dolly', 'pressure the audience feels but does not see', 'HALL-03, NGT-01, NGT-04, EXL-09', 'ok; safest move for lip sync'),
 ('MV_PUSH_IN', 'move', 'Push-in / dolly-in', 'moves12 #6; moves3 #2', 'Slow dolly push-in toward his face', 'realisation, decision', 'HALL-06 (timed), HALL-08, FLD-07, WAR-08/09', 'face warps when the push is fast: keep it slow; time its end to the key word'),
 ('MV_PULL_OUT', 'move', 'Pull-out / dolly-out', 'moves12 #4; moves3 #9', 'Slow dolly pull-back away from him, revealing what surrounds him', 'isolation or reveal', 'RISE-06, WAR-11', 'new space invented badly: describe what the reveal shows'),
 ('MV_PAN', 'move', 'Pan', 'moves3 #1', 'Slow pan to the right following him', 'follow through space', 'EXL-05, EXL-11, WAR-07', 'ok'),
 ('MV_WHIP', 'move', 'Whip pan', 'moves3 #4', 'A fast whip pan to the right, the frame smearing into motion blur', 'energy; a hinge between two places', 'do it in the edit (blur transition) between WAR shots, not in a prompt', 'models smear faces: avoid in prompts'),
 ('MV_TILT_UP', 'move', 'Tilt up', 'film grammar', 'Slow tilt up from his feet to his face and the sky', 'reveal of height or power', 'FLD-08, WAR-06', 'ok'),
 ('MV_TILT_DOWN', 'move', 'Tilt down', 'film grammar', 'Slow tilt down following the falling object', 'consequence', 'FLD-04, RISE-03, WAR-02', 'ok'),
 ('MV_PED_UP', 'move', 'Pedestal / boom up', 'film grammar', 'The camera rises slowly straight up on a pedestal from his chest to just above his eye line', 'rising, resolve', 'FLD-09 he rises', 'ok'),
 ('MV_CRANE_UP', 'move', 'Crane up', 'moves12 #12', 'Slow crane up over the scene', 'scale; an ending', 'FLD-02, EXL-12, WAR-12', 'ok'),
 ('MV_CRANE_DOWN', 'move', 'Crane down', 'moves12 #12', 'Slow crane down from high above into the scene', 'entering a world', 'HALL-12, RISE-01', 'ok'),
 ('MV_CRANE_OUT', 'move', 'Crane out', 'moves3 #12', 'Slow crane up and back away from her, the place growing around her', 'isolation, a door closing', 'HALL-10, EXL-01', 'ok'),
 ('MV_TRACK_SIDE', 'move', 'Side tracking / truck', 'moves3 #5', 'The camera tracks sideways alongside him at the same speed', 'journey, momentum', 'HALL-04, HALL-11, RISE-04, EXL-04, WAR-04', 'ok'),
 ('MV_TRACK_REV', 'move', 'Reverse tracking', 'moves3 #10', 'The camera moves slowly backward ahead of her as she walks toward it', 'confrontation, inevitability', 'EXL-02', 'ok'),
 ('MV_FOLLOW', 'move', 'Follow', 'moves12 #3', 'The camera follows behind him at shoulder height', 'walking into the unknown', 'Film 1: Krishna enters the Kuru court', 'the back of the head turns: keep "seen from behind"'),
 ('MV_SCURVE', 'move', 'S-curve tracking', 'moves3 #6', 'The camera glides in a slow S-curve between the pillars, keeping her in frame', 'grace, discovery', 'Film 1: Draupadi through the Maya hall', 'complex; Flow hero shots only, test first'),
 ('MV_ARC', 'move', 'Arc / orbit', 'film grammar', 'A slow short arc of about thirty degrees around him from left to right', 'heroism; a shift of perspective', 'FLD-03, RISE-02, RISE-07, EXL-06', 'over 90 degrees flips screen direction: keep arcs short'),
 ('MV_SPIRAL', 'move', 'Rising spiral', 'moves12 #7', 'The camera spirals slowly upward around him', 'transcendence, a gift from above', 'EXL-07 (fallback: crane up)', 'faces morph: one hero use, Day-0 test'),
 ('MV_COUNTER', 'move', 'Counter-motion', 'moves12 #9', 'The camera tracks to the left while the charge moves to the right', 'collision, doubled speed', 'Film 3 cavalry and chariot charges', 'ok in wides'),
 ('MV_GROUND_SKIM', 'move', 'Ground skim', 'moves12 #8', 'The camera skims fast and low just above the ground', 'rush, speed', 'WAR-13 (wheel), Film 3 charges', 'ok'),
 ('MV_OVERHEAD_DIVE', 'move', 'Overhead dive', 'moves12 #2', 'From high overhead the camera descends slowly toward them, looking down', 'fate closing in', 'WAR-03', 'ok'),
 ('MV_FPV', 'move', 'FPV flight', 'moves12 #10', 'A fast low drone flight weaving between them', 'immersion, chaos', 'at most once in a war montage; never in drama', 'modern look and morphing: Day-0 test before any use'),
 ('MV_PENDULUM', 'move', 'Pendulum swing', 'moves12 #11', 'The camera swings in a slow pendulum arc from left to right and back', 'unease; fate swinging', 'Film 1 dice game (test)', 'two moves in one: test first'),
 ('MV_SNAP_ZOOM', 'move', 'Snap zoom', 'moves12 #1', 'A sudden fast zoom-in', 'shock', 'AVOID: reads as an old TV serial; cut to a closer shot instead', 'n/a'),
 ('MV_DOLLY_ZOOM', 'move', 'Dolly zoom (vertigo)', 'film grammar', 'Dolly zoom: the camera pulls back while the lens zooms in, so her face stays the same size and the hall stretches behind her', 'the ground drops away', 'Film 1 test: Draupadi hears she has been staked', 'often fails: Day-0 test, fallback creep-in'),
 ('MV_AERIAL', 'move', 'Aerial glide', 'film grammar', 'Slow aerial glide forward over the land', 'epic geography', 'FLD-01, WAR-05', 'ok'),
 ('MV_HAND_SUBTLE', 'move', 'Handheld, subtle', 'film grammar', 'Handheld camera with a subtle, natural breathing sway', 'unease, documentary truth', 'FLD-05', 'too much shake looks amateur: "subtle"'),
 ('MV_HAND_KINETIC', 'move', 'Handheld, kinetic', 'film grammar', 'Handheld camera with controlled shake that jolts slightly with each impact', 'chaos of battle', 'WAR-01', 'blur: say "controlled"'),
 ('MV_DRIFT', 'move', 'Lateral drift (parallax)', 'film grammar', 'The camera drifts slowly sideways past a soft foreground object, creating parallax', 'depth; quiet observation', 'NGT-05', 'ok'),
 ('LF_RACK', 'lens', 'Rack focus', 'film grammar', 'The focus pulls from the foreground object to his face (or the reverse)', 'attention moves; cause and effect', 'HALL-02', 'ok'),
 ('LF_LAND', 'lens', 'Focus landing', 'film grammar', 'The object falls into the plane of focus and turns razor sharp', 'arrival of fate', 'HALL-01 dice', 'ok'),
 ('LF_SHALLOW', 'lens', 'Shallow depth of field', 'film grammar', 'shallow depth of field, the background softly blurred', 'isolation', 'close-ups', 'ok'),
 ('LF_DEEP', 'lens', 'Deep focus', 'film grammar', 'deep focus: foreground and background both sharp', 'relationships inside one frame', 'HALL-04', 'ok'),
 ('LF_WIDE', 'lens', '18-24 mm wide', 'film grammar', '24 mm wide-angle lens with strong depth', 'space and scale', 'establishing shots', 'faces distort near the lens: keep faces away from frame edges'),
 ('LF_NORMAL', 'lens', '35-50 mm', 'film grammar', '35 mm (or 50 mm) lens, natural perspective', 'human truth', 'mediums', 'ok'),
 ('LF_PORTRAIT', 'lens', '85 mm', 'film grammar', '85 mm portrait lens, compressed background', 'intimacy', 'close-ups', 'ok'),
 ('LF_TELE', 'lens', '200 mm telephoto', 'film grammar', '200 mm telephoto lens: rows of soldiers compressed together, heat shimmer', 'massed armies, inevitability', 'Film 3 armies; R2 option for FLD', 'ok'),
 ('LF_MACRO', 'lens', '100 mm macro', 'film grammar', '100 mm macro lens', 'the tiny thing that decides everything', 'HALL-01, FLD-04, NGT-03', 'ok'),
 ('SP_SLOWMO', 'speed', 'Slow motion', 'Craft v2 (5 Dec)', 'in slow motion', 'weight of a moment', 'native, at action and emotion peaks only: HALL-01, HALL-13, FLD-04, FLD-10, FLD-11, EXL-04, RISE-03, WAR-10, WAR-11, WAR-14; never in an ON (dialogue) shot', 'everything slows: name what is slow'),
 ('SP_RAMP', 'speed', 'Speed ramp', 'edit', 'done in the edit (speed column: 1.3, or a ramp 1.0>2.2), never prompted', 'impact, acceleration', 'arrow-cam, war montage', 'never slower than 0.87 (MB2: at most 1.15x slower, no frame blending); never on an ON row'),
 ('ED_180', 'edit', '180-degree line', 'film grammar', 'rule, not a prompt', 'the audience never loses sides', 'Pandavas left facing right, Kauravas right facing left (CE 6.20.5)', 'flipped takes are rejected'),
 ('ED_EYELINE', 'edit', 'Eyeline match', 'film grammar', 'rule: if he looks screen-right at her, she looks screen-left in the reverse', 'they truly see each other', 'HALL-06/07, NGT-04/06', 'ok'),
 ('ED_ACTION', 'edit', 'Cut on action', 'film grammar', 'rule: cut in the middle of a movement; the next clip starts in the same phase', 'invisible cut', 'HALL-01 to HALL-02, FLD-04 to FLD-05', 'see join J2'),
 ('ED_MATCH', 'edit', 'Match cut', 'film grammar', 'rule: two shots joined by the same shape or motion', 'meaning across time', 'dice (round) to the rising sun; lamp out to black', 'plan both frames together'),
 ('ED_WIPE', 'edit', 'Hidden wipe (element or body)', 'Craft v2 (reference reels)', 'rule: in the last second of shot A dust, a pillar or a body fills the whole lens; the edit blends 0.33 s into shot B', 'energy without a visible cut', 'FLD-01 to FLD-02, HALL-04 to HALL-05, HALL-09 to HALL-08, EXL-01 to EXL-03', 'the fill must cover the whole frame for 6 frames (Day-0 K7, K8)'),
 ('ED_FLASH', 'edit', 'Flash cut', 'Craft v2 (reference reels)', 'rule: a few white frames at a release or a divine light; the clip ends in a white flare, the edit adds the white', 'a release of force or light', 'FLD-07 to FLD-08, FLD-11 to WAR-14', 'at most three per edit; never on a face mid-word'),
 ('ED_WHIP', 'edit', 'Whip join', 'Craft v2', 'rule: a 4-frame horizontal blur on each side of the cut, made in the edit (MV_WHIP stays out of prompts)', 'momentum between war shots', 'war montage', 'only between action shots, never on dialogue'),
 ('ED_JL', 'edit', 'J / L cut', 'film grammar', 'rule: the sound of the next shot starts early (J) or the last sound trails (L)', 'flow; anticipation', 'conches heard over the vow card; the whisper over black', 'build_edit places fx by time'),
]

# ---------------------------------------------------------------- lighting library
# (id, name, source, period: yes/adapt/no, our version, prompt phrase, mood, where, risk)
LIGHT = [
 ('LT_HIGH_KEY', 'High key', 'lights34 #1; lights20 #2', 'yes', 'festive daylight', 'bright, even, low-contrast light with few shadows', 'joy, ceremony', 'RISE arena', 'flat and cheap if overdone: keep one direction'),
 ('LT_LOW_KEY', 'Low key', 'lights34 #2; lights20 #3', 'yes', 'night and the dice hall', 'mostly darkness with one hard key light and deep black shadows', 'danger, secrecy', 'HALL, NIGHT', 'crushed faces: keep detail in the eyes'),
 ('LT_REMBRANDT', 'Rembrandt', 'lights34 #3', 'yes', 'sun shaft or lamp high to one side', 'key light high at one side, a small triangle of light on the shadow-side cheek', 'gravitas', 'HALL-06 Draupadi', 'ok'),
 ('LT_BUTTERFLY', 'Butterfly', 'lights34 #4', 'yes', 'dawn sky in front', 'soft key high and straight in front, a small butterfly shadow under the nose', 'calm, beauty, the divine', 'FLD-06 Krishna', 'ok'),
 ('LT_SPLIT', 'Split', 'lights34 #5', 'yes', 'the clay lamp at his side', 'light from exactly one side: half the face lit, the other half in darkness', 'a divided soul; blindness', 'NGT-03, NGT-04, NGT-05 the king', 'ok'),
 ('LT_LOOP', 'Loop', 'lights34 #6', 'yes', 'lamp slightly to one side', 'key slightly to one side and above, the nose shadow looping toward the cheek', 'natural warmth', 'NGT-06 Sanjaya', 'ok'),
 ('LT_BROAD', 'Broad', 'lights34 #7', 'yes', 'sun on the near side', 'the side of the face turned toward the camera is lit', 'openness', 'Bhima (Film 1)', 'ok'),
 ('LT_SHORT', 'Short', 'lights34 #8', 'yes', 'lamp on the far side', 'the side of the face turned away from the camera is lit, the near side in shadow', 'secrecy, cunning', 'HALL-02, HALL-05 Shakuni', 'ok'),
 ('LT_CHIARO', 'Chiaroscuro', 'lights34 #9', 'yes', 'the dice hall look', 'strong contrast of light and shadow sculpting every form, like a Caravaggio painting', 'moral drama', 'HALL (all)', 'ok'),
 ('LT_SIL', 'Silhouette / backlit', 'lights34 #10; lights20 #19', 'yes', 'sun or fire behind', 'the figures backlit into black silhouettes against a bright sky', 'myth, fate', 'WAR-07, FLD-08', 'ok'),
 ('LT_RIM', 'Rim light', 'lights34 #11; lights20 #17', 'yes', 'low sun behind', 'a thin bright edge of light outlines the hair and shoulders from behind', 'heroism, separation', 'FLD-02 Bhishma, EXL-14, WAR-01', 'ok'),
 ('LT_HARD', 'Hard light', 'lights34 #12', 'yes', 'noon sun', 'hard direct sunlight with crisp shadows', 'truth, harshness', 'RISE noon, WAR day', 'ok'),
 ('LT_SOFT', 'Soft light', 'lights34 #13', 'yes', 'overcast or silk', 'soft diffused light with gentle shadow edges', 'tenderness, mourning', 'EXILE, EXL-13', 'ok'),
 ('LT_BOUNCE', 'Bounce', 'lights34 #14', 'yes', 'polished floor, sand, gold', 'warm light bouncing up from the polished floor as a soft fill', 'warmth from below', 'HALL, EXL-14, RISE-07', 'ok'),
 ('LT_TOP', 'Top light', 'lights34 #15', 'yes', 'high arch or noon sun', 'light from directly above, the eyes falling into shadow', 'judgement, helplessness', 'HALL-07 Bhishma, WAR day', 'ok'),
 ('LT_UNDER', 'Underlight', 'lights34 #16; lights20 #15', 'yes', 'fires on the ground', 'light from below, from the fires at his feet', 'menace, the uncanny', 'WAR-06 the giant at night', 'never on Krishna'),
 ('LT_GOLDEN', 'Golden hour', 'lights34 #17; lights20 #5', 'yes', 'late afternoon', 'low warm sun near the horizon, long shadows, a golden glow', 'beauty before loss', 'HALL (late afternoon), WAR-07', 'ok'),
 ('LT_BLUE', 'Blue hour', 'lights34 #18', 'yes', 'before sunrise, after sunset', 'cool blue twilight with no direct sun', 'stillness, the uncanny', 'FLD first dawn, EXL-08/09 the lake', 'ok'),
 ('LT_DFN', 'Day for night', 'lights34 #19', 'adapt', 'grade, not prompt', 'prompt the night directly; darken and cool in the grade', 'night', 'WAR-05 (grade WAR_NIGHT)', 'ok'),
 ('LT_MOON', 'Moonlight', 'lights34 #20; lights20 #6', 'yes', 'moon over the field', 'cold blue-silver moonlight from high at one side', 'dread', 'WAR-05, WAR-06', 'ok'),
 ('LT_WINDOW', 'Window light', 'lights34 #21', 'adapt', 'crystal arches, jharokha balconies', 'daylight falls through a high arch across the room', 'the outside world pressing in', 'HALL, EXL-14 court', 'no glass panes: arches and openings'),
 ('LT_PRACTICAL', 'Practical light', 'lights34 #22; lights20 #16', 'adapt', 'oil lamps, torches, braziers in frame', 'the visible flames of brass oil lamps light the room', 'truth: the light has a source', 'HALL lamps, NIGHT lamp', 'no candles on stands that look modern; clay or brass lamps'),
 ('LT_FIRE', 'Firelight', 'lights34 #23; lights20 #18', 'yes', 'fire, torches, burning forest', 'flickering warm orange firelight with moving shadows', 'danger, intimacy', 'RISE-05 Khandava, WAR-05', 'ok'),
 ('LT_JALI', 'Venetian blinds', 'lights34 #24; lights20 #8', 'adapt', 'carved stone jali lattice', 'sunlight through a carved stone jali lattice throws a pattern of light and shadow across her face', 'a cage; secrets', 'Film 1: the women\'s quarters before Draupadi is summoned', 'ok'),
 ('LT_DAPPLED', 'Dappled', 'lights34 #25; lights20 #1', 'yes', 'forest canopy', 'sunlight broken by leaves into moving spots of light', 'forest, innocence, exile', 'Film 2 forest', 'ok'),
 ('LT_VOLUMETRIC', 'Volumetric', 'lights34 #26', 'yes', 'smoke, dust, mist', 'visible beams of light cutting through smoke and dust', 'the sacred, the epic', 'HALL shafts, WAR dust, FLD mist', 'ok'),
 ('LT_FLAT', 'Flat light', 'lights34 #27', 'yes', 'grey overcast', 'flat shadowless overcast light', 'numbness, exile', 'EXL-01 to EXL-04', 'dull if graded flat: keep skin warm'),
 ('LT_NEON', 'Neon', 'lights34 #28', 'no', '-', '-', '-', 'never (modern)', '-'),
 ('LT_TEAL_ORANGE', 'Teal and orange', 'lights34 #29', 'adapt', 'grade only, restrained', 'never prompted; cool shadows and warm skin come from the grade', '-', 'WAR_DUST grade, lightly', 'the cliche look: keep it subtle'),
 ('LT_MONO_RED', 'Monochrome red', 'lights34 #30', 'adapt', 'sunset through war dust', 'the whole frame burns red-orange from the setting sun through dust', 'loss, the end of a day', 'WAR-07', 'once per film'),
 ('LT_SCREEN', 'Screen glow', 'lights34 #31', 'no', '-', '-', '-', 'never (modern)', '-'),
 ('LT_PASSING', 'Passing light', 'lights34 #32', 'adapt', 'torches passing, cloud shadows', 'torchlight sweeps across the faces as a procession passes', 'time, menace', 'Film 3 night raid', 'ok'),
 ('LT_STROBE', 'Strobe', 'lights34 #33', 'adapt', 'lightning or battle-fire flicker', 'use LT_LIGHTNING or LT_FIRE', '-', '-', 'photosensitivity: no rapid flashing in the edit'),
 ('LT_THEATRICAL', 'Theatrical / spotlight', 'lights34 #34', 'adapt', 'one shaft of sun from a high arch', 'a single shaft of sunlight from a high opening falls on her alone like a spotlight; everything else sinks into shadow', 'isolation, judgement', 'HALL-10 Draupadi alone', 'ok'),
 ('LT_RED_EMERG', 'Red emergency light', 'lights20 #4', 'no', '-', '-', '-', 'never (modern)', '-'),
 ('LT_FLASH', 'Direct flash', 'lights20 #7', 'no', '-', '-', '-', 'never (modern)', '-'),
 ('LT_FLUO', 'Fluorescent', 'lights20 #9', 'no', '-', '-', '-', 'never (modern)', '-'),
 ('LT_LAMP', 'Candlelight', 'lights20 #10', 'adapt', 'clay ghee lamp (diya)', 'the tiny warm flame of a clay oil lamp, very warm light with a soft falloff', 'prayer, intimacy, fragility', 'NGT (all), NGT-07', 'no wax candles'),
 ('LT_SILK', 'Coloured gels', 'lights20 #11', 'adapt', 'sun through coloured silk canopies', 'sunlight filtered through coloured silk canopies tints the faces saffron and crimson', 'festivity, royalty', 'RISE-01 to RISE-04', 'ok'),
 ('LT_TORCH', 'Flashlight', 'lights20 #12', 'adapt', 'a hand-held flaming torch', 'a hand-held flaming torch throws a moving pool of light', 'search, pursuit', 'Film 3 night raid', 'ok'),
 ('LT_CLAMSHELL', 'Clamshell', 'lights20 #13', 'yes', 'sky above, gold floor below', 'clamshell beauty light: soft warm light from above and a golden bounce from below, eyes bright', 'glamour, majesty', 'RISE-07 the empress', 'ok'),
 ('LT_SODIUM', 'Sodium vapour', 'lights20 #14', 'no', '-', '-', '-', 'never (modern)', '-'),
 ('LT_LIGHTNING', 'Lightning flash', 'lights20 #20', 'yes', 'storm', 'a lightning flash lights the whole scene blue-white for an instant', 'divine anger, shock', 'RISE-05 Khandava storm', 'no rapid repeated flashes (photosensitivity)'),
 ('LT_DIVINE', 'Divine light (ours)', 'added', 'yes', 'theophany per CANON_POLICY', 'a pure white-gold light with no visible source floods down; no figure, face or form appears in the light', 'the divine, beyond form', 'FLD-07, FLD-08, EXL-07, EXL-12', 'never a deity picture in the sky'),
 ('LT_DUST_SUN', 'Dust-filtered sun (ours)', 'added', 'yes', 'war day', 'the sun burns through thick drifting dust as a pale disc, the light amber and soft-edged', 'war, exhaustion', 'WAR day', 'ok'),
 ('LT_SNOW', 'Snow bounce (ours)', 'added', 'yes', 'Himalayan snow', 'cold soft light bouncing up from fresh snow, clean pale shadows', 'purity, trial', 'EXL-05 to EXL-07', 'ok'),
 ('LT_CAUSTIC', 'Water caustics (ours)', 'added', 'yes', 'the lake', 'faint rippling reflections from the water move across his face', 'a spell, the unknown', 'EXL-09', 'ok'),
]

# ---------------------------------------------------------------- scene DNA
# id: (scene and place, time, key, fill, practicals, atmosphere, palette, lenses, camera language, faces, must not change,
#      lights, grade, master shot)
DNA = {
 'HALL': ('Dice hall of Hastinapura [LOC_DYUTA_SABHA]', 'late afternoon, the same minute all scene long',
          'hard sun shafts from high screen-right through crystal arches, falling right to left', 'warm bounce from the polished floor and gold inlay',
          'brass oil lamps on the pillars', 'lamp smoke haze, dust motes in the shafts', 'amber, gold, lapis blue, brown-black shadows',
          '24 mm wides, 35 mm groups, 50 mm singles, 85 mm close-ups, 100 mm macro inserts',
          'formal and heavy: static frames for power, slow dolly moves, push-ins only on decisions, one Dutch angle (the laughter)',
          'Draupadi Rembrandt; Bhishma top light; Shakuni short light; the Pandavas in falling light',
          'two dice; vine-carved board; Pandavas seated screen-left facing right, Kauravas screen-right facing left; sun direction; the elders each on his own lion-throne on the dais at screen-right (Bhishma nearest the centre, then Drona, then Vidura), the kings on their own golden seats, nobody on steps (B57); Draupadi in one garment, her knee-length hair in one long braid over the right shoulder, a few strands torn loose once she is in the hall (B65); every ornament',
          'LT_CHIARO LT_LOW_KEY LT_VOLUMETRIC LT_PRACTICAL LT_GOLDEN', 'HALL_AMBER', 'TT-HALL-12'),
 'ANTAHPURA': ("Women's quarters of the palace [LOC_ANTAHPURA]", 'late afternoon, the same hour as the dice hall',
               'low sun through a carved stone jali lattice from screen-right', 'warm bounce from lime-plastered walls', 'none',
               'still air, fine dust floating in the patterned light', 'warm ivory, honey, deep shadow', '85 mm',
               'still and intimate; the only timed push-in of the teaser', 'Draupadi in jali-patterned Rembrandt light',
               'her single garment and ornaments as in DRP_C; the lattice on screen-right; the messenger off screen-left',
               'LT_JALI LT_REMBRANDT LT_SOFT', 'HALL_AMBER', 'TT-HALL-06'),
 'FIELD': ('Kurukshetra [LOC_KURU_PLAIN]', 'first dawn: blue hour turning to sunrise',
           'the sun rises screen-right behind the Kaurava host: the Pandavas face the dawn (front light), the Kauravas are backlit',
           'cold blue sky', 'none', 'ground mist and lifted dust; banners', 'steel blue, gold rim light, earth brown',
           '24 mm aerials and wides, 35 mm chariots, 50/85 mm faces, 100 mm bow insert',
           'epic and slow: aerial glide, crane, short arcs for heroes; Krishna held in static frames (the still centre); Arjuna handheld when he breaks',
           'Krishna butterfly light; Arjuna front light turning to divine light; Bhishma rim light',
           'four white horses; the ape banner; Krishna on the driver\'s seat in front, Arjuna behind; Bhishma\'s charioteer in his front box and Bhishma behind him under the white parasol (B61); in every wide the hosts fill the frame to the horizon (B60); Pandavas left facing right; sun on the right; mist level; divine light without any figure in it',
           'LT_BLUE LT_RIM LT_VOLUMETRIC LT_BUTTERFLY LT_DIVINE', 'FIELD_DAWN / FIELD_VISION', 'TT-FLD-01'),
 'NIGHT': ("Dhritarashtra's chamber [LOC_DHR_CHAMBER]", 'deep night',
           'one clay lamp between the two men, low', 'almost none: the lamp bouncing off lime-plastered walls',
           'the single clay lamp', 'a thread of lamp smoke', 'ember orange, umber, black',
           '35 mm wide, 50 mm mediums, 85 mm close-ups, 100 mm eye insert',
           'still and intimate: static frames, creep-ins, one lateral drift past the flame; frame within a frame for the wide',
           'the king in split light (lamp side lit, far side black); Sanjaya in loop light',
           'the lamp between them at the same height; king screen-left facing right, Sanjaya screen-right facing left; the king\'s clouded eyes; flame size',
           'LT_LOW_KEY LT_LAMP LT_SPLIT LT_LOOP LT_PRACTICAL', 'NIGHT_EMBER', 'TT-NGT-02'),
 'ARENA': ('Svayamvara arena [LOC_SVAYAMVARA_ARENA]', 'noon', 'high noon sun, softened over the tiers by coloured silk canopies',
           'bright bounce from pale sand and white stone', 'none', 'petals, light dust', 'saffron, marigold, white, gold',
           '24 mm wides, 35/50 mm figures', 'grand and kinetic: crane down, a circling arc, a tracking walk',
           'Draupadi soft silk-filtered light', 'the great bow on its stand; the target device high above; kings on the tiers; the white garland',
           'LT_HIGH_KEY LT_SILK LT_HARD', 'RISE_NOON', 'TT-RISE-01'),
 'KHANDAVA': ('Khandava forest [LOC_KHANDAVA]', 'storm at dusk', 'lightning flashes and the burning forest', 'firelight from below',
              'the fire itself', 'rain, steam, smoke', 'black, fire orange, blue-white', '24/35 mm', 'vertical and violent: crane up, pull-back',
              'firelight on the faces', 'rain direction; the arrow canopy; Krishna\'s discus', 'LT_LIGHTNING LT_FIRE LT_UNDER', 'KHANDAVA_DUSK', 'TT-RISE-05'),
 'EMPRESS': ('Maya hall, Indraprastha [LOC_MAYA_SABHA]', 'evening, lamps lit', 'warm lamps above', 'golden bounce from the crystal floor',
             'lamps', 'glitter of jewels', 'gold, crimson, ivory', '50 mm', 'one slow arc', 'clamshell beauty light', 'her jewels and silk',
             'LT_CLAMSHELL LT_PRACTICAL LT_BOUNCE', 'MAYA_GOLD', 'TT-RISE-07'),
 'GATE': ('Hastinapura gate road [LOC_HASTINAPURA_GATE]', 'grey overcast morning', 'none: overcast sky', 'soft from everywhere', 'none',
          'fine dust in the air', 'ash, earth, black deerskin', '35 mm wides, 85 mm faces',
          'heavy and lateral: crane out, side tracking, reverse tracking, one static frame he walks into', 'flat soft light, skin kept warm',
          'black deerskins; Draupadi\'s loose hair; the exiles walk screen-right; citizens along the road', 'LT_FLAT LT_SOFT', 'EXILE_GREY', 'TT-EXL-01'),
 'KIRATA': ('Indrakila mountain [LOC_INDRAKILA]', 'snowy day', 'soft overcast snow light; the hunter glows warm gold', 'snow bounce',
            'none', 'falling snow', 'blue-white, warm gold on the hunter only', '35 mm', 'pan with the boar, short arc, a rising spiral for the gift',
            'cold faces, gold only from the hunter', 'snow falling; the boar; the hunter\'s light; Arjuna\'s bow', 'LT_SNOW LT_DIVINE LT_SOFT', 'HIMALAYA_COLD', 'TT-EXL-05'),
 'LAKE': ('Dvaita lake [LOC_DVAITA_LAKE]', 'dusk, blue hour', 'cool sky light', 'reflection from the water', 'none', 'low mist over the water',
          'lilac sky, green-black trees, silver water', '35 mm wide, 85 mm close-up', 'static reflection shot, a creep-in', 'cool light, faint water ripples on the face',
          'the white crane; still water; the king alone', 'LT_BLUE LT_CAUSTIC', 'LAKE_DUSK', 'TT-EXL-08'),
 'VIRATA': ('Virata plains [LOC_VIRATA_PLAINS]', 'noon', 'hard sun', 'sand bounce', 'none', 'dust from wheels and cattle', 'ochre, white cattle, blue sky',
            '24 mm', 'low side tracking, pan', 'hard light', 'white cattle; chariot direction screen-right', 'LT_HARD', 'VIRATA_NOON', 'TT-EXL-10'),
 'COURT': ('Kuru court, Hastinapura [LOC_HASTINAPURA_COURT]', 'morning', 'daylight through high arches', 'cool bounce from stone',
           'lamps unlit', 'thin haze', 'cool neutral, black and gold', '24 mm wide, 50 mm medium close-up',
           'symmetry and stillness: very slow crane, static low angle for the refusal', 'Duryodhana rim-lit from the arch behind him; divine light from the envoy',
           'the four elders with folded hands; the throne; the envoy as light only', 'LT_WINDOW LT_DIVINE LT_RIM LT_BOUNCE', 'EMBASSY_LIGHT / COURT_COLD', 'TT-EXL-12'),
 'KUNTI': ('Vidura\'s house, Hastinapura, where Kunti lives (CE 5.88.1; the farewell of 1.1.120)', 'morning', 'soft daylight', 'soft', 'none', 'light dust', 'warm neutral', '35 mm', 'slow push-in', 'soft light',
          'Kunti\'s plain white garment; the golden chariot and its four horses', 'LT_SOFT', 'EXILE_GREY', 'TT-EXL-13'),
 'WAR_DAY': ('Kurukshetra battle [LOC_KURU_PLAIN]', 'midday', 'harsh top light burning through dust', 'dust glow', 'none',
             'thick drifting dust, arrows, smoke', 'storm steel, bronze and gold glints, ember-orange accents; each warrior\'s arrows in his own colour (B62)', '24 mm wides, 35/50 mm warriors',
             'kinetic but readable: handheld for warriors, side tracking with chariots, overhead dive for the formation, mirrored push-ins for the duel, a static clash',
             'top light and rim light in dust', 'screen direction (Pandavas move and shoot screen-right); each chariot\'s banner; each warrior\'s arrow colour (LOOK_BIBLE, Grand Look); the sun high',
             'LT_DUST_SUN LT_TOP LT_RIM LT_HARD LT_VOLUMETRIC', 'WAR_DUST', 'TT-WAR-12'),
 'WAR_NIGHT': ('Kurukshetra, the night battle', 'night', 'lamps and torches on chariots and elephants', 'moonlight, cold blue', 'lamps, torches, fires',
               'smoke, sparks', 'black, amber, cold blue', '24 mm', 'aerial glide, worm\'s-eye tilt', 'firelight from below on the giant',
               'lamps on every chariot; the moon side', 'LT_FIRE LT_MOON LT_UNDER', 'WAR_NIGHT', 'TT-WAR-05'),
 'WAR_SUNSET': ('Kurukshetra at sunset', 'sunset', 'the setting sun behind', 'none', 'none', 'red dust', 'ember-orange, black', '50 mm', 'pan',
                'silhouettes', 'chariot direction', 'LT_MONO_RED LT_SIL', 'WAR_SUNSET', 'TT-WAR-07'),
 'GFX': ('Black void for cards', 'none', 'ember glow', 'none', 'none', 'thin smoke', 'molten gold on black', '-', 'very slow push-in', '-', 'no letters in the plate', '-', 'TITLE_GOLD', 'TT-GFX-01'),
}
DNA_COLS = ['dna', 'scene_place', 'time', 'key', 'fill', 'practicals', 'atmosphere', 'palette', 'lenses', 'camera_language', 'faces',
            'must_not_change', 'lights', 'grade', 'master_shot']

def dna_of(s):
    sid, sc = s['shot'], s['scene']
    if s['seq'] == 'SQ_HALL': return 'ANTAHPURA' if 'LOC_ANTAHPURA' in s['refs'] else 'HALL'
    if s['seq'] == 'SQ_FIELD': return 'FIELD'
    if s['seq'] == 'SQ_NIGHT': return 'NIGHT'
    if s['seq'] == 'SQ_GFX': return 'GFX'
    if s['seq'] == 'SQ_RISE':
        return {'S1': 'ARENA', 'S2': 'KHANDAVA', 'S3': 'EMPRESS'}[sc[:2]]
    if s['seq'] == 'SQ_EXILE':
        if sid == 'TT-EXL-13': return 'KUNTI'
        return {'S1': 'GATE', 'S2': 'KIRATA', 'S3': 'LAKE', 'S4': 'VIRATA', 'S5': 'COURT', 'S6': 'COURT'}[sc[:2]]
    if s['seq'] == 'SQ_WAR':
        return {'S4': 'WAR_NIGHT', 'S5': 'WAR_SUNSET'}.get(sc[:2], 'WAR_DAY')
    raise KeyError(sid)

# ---------------------------------------------------------------- per-shot design
# shot: (old camera sentence -> new one or None to keep; light ids added to the scene's; frame sentence added; light sentence added; why)
DESIGN = {
 'TT-HALL-01': ('Very slow push-in', 'Static shot: the camera holds still above the board; the tumbling dice fall into the plane of focus and turn razor sharp as they land', 'LT_VOLUMETRIC', '', '', 'Fate arrives: a static macro lets the dice do the moving (focus landing).'),
 'TT-HALL-02': ('Gentle slow push-in', 'Static shot at eye level across the board: the camera holds still; the focus stays on his face while he speaks and smiles, then pulls down to the dice as his fingers sweep them', 'LT_SHORT', '', 'Short light: the lamp beyond him lights the far side of his face, the near side stays in shadow.', 'Rack focus ties his word to the dice (cause and effect).'),
 'TT-HALL-03': ('Gentle slow push-in', 'The camera creeps in almost imperceptibly on a dolly, from medium close-up to close-up over the whole shot', '', '', '', 'The stake is felt, not shown: a creep-in.'),
 'TT-HALL-04': ('Slow track left along the dais', 'Slow lateral dolly to the left along the elders\' dais, carved pillars sliding through the soft foreground', 'LT_CHIARO', '', '', 'Parallax gives the hall depth and the elders weight.'),
 'TT-HALL-05': ('Very slow push-in', 'Static shot: the camera holds perfectly still; only his eyes and the slow smile move', 'LT_SHORT', '', 'Short light from the lamp beyond him: a thin blade of light across the far eye.', 'Menace is stillness.'),
 'TT-HALL-06': ('Very slow push-in', 'One slow continuous dolly push-in from medium close-up to close-up, arriving on her face on the last three words', '', '', 'Low sun through the carved stone jali lattice on screen-right throws a soft pattern of small light shapes across her shoulder and the wall behind her; on her face a Rembrandt triangle of light on the shadow-side cheek.', 'The question of the film: the only timed push-in; jali light (our period version of venetian-blind light).'),
 'TT-HALL-07': ('Gentle slow push-in', 'Static shot from just above his eye line: the camera holds perfectly still', 'LT_TOP', 'The camera sits slightly above his eye line, looking a little down on him.', 'Top light from the high arches falls on his white hair and leaves his eyes in shadow until he lifts them.', 'The grandsire cannot answer: high, still, eyes in shadow.'),
 'TT-HALL-08': ('Slow push-in', 'Slow push-in from the low angle, ending in a medium close-up as he strikes his chest', 'LT_RIM', '', 'The sun shaft behind him rims his shoulders and hair with bright gold light.', 'The vow: low angle, the push lands on the strike.'),
 'TT-HALL-09': ('Slow push-in', 'Static shot with the horizon tilted about ten degrees: the camera holds perfectly still at that tilt', '', 'Dutch angle: the camera is rolled about ten degrees so the golden pillars lean.', '', 'The only Dutch angle: the moral order tilts while he laughs.'),
 'TT-HALL-10': ('Slow crane up and back', 'Slow crane up and back away from her, the hall widening and the seated crowd shrinking around her', 'LT_THEATRICAL', '', 'A single shaft of sunlight from a high crystal arch falls on her alone like a spotlight; the crowd around her sinks into shadow.', 'Crane out + spotlight: alone in a full hall.'),
 'TT-HALL-11': ('Slow track right along the row', 'Slow lateral dolly to the right along the row at eye level, the brothers\' faces passing one by one', '', '', '', 'Five reactions in one move.'),
 'TT-HALL-14': (None, None, '', '', '', 'The pull (B69): only a hand and the taut cloth, never her body.'),
 'TT-HALL-14B': (None, None, 'LT_THEATRICAL', '', '', 'B84: the pull and her cry in one two-shot; he hauls, she stays covered, the cut lands after the cry.'),
 'TT-HALL-08B': (None, None, '', '', '', 'B86: the man of the vow alone in a close shot, still holding her cloth, turns to the roar; not the 14B frame.'),
 'TT-HALL-15': (None, None, '', '', '', 'Stripped of their upper garments (CE 2.61.39): five men who cannot move.'),
 'TT-HALL-16': (None, None, 'LT_THEATRICAL', '', '', 'Her cry in a single shaft of light; the cut lands on the cry (B69).'),
 'TT-HALL-12': (None, None, 'LT_WINDOW', 'Perfectly centred symmetrical composition.', '', 'Scene master: set, light and positions for every HALL frame.'),
 'TT-FLD-01': (None, None, 'LT_BLUE', '', '', 'Scene master for the field.'),
 'TT-FLD-02': (None, None, 'LT_RIM', '', 'The low sun rising behind him rims his white hair, beard and the conch with gold; his face stays in soft shadow.', 'Backlit grandsire: the Kaurava side has the sun behind it.'),
 'TT-FLD-03': ('Slow push-in', 'A slow short arc of about thirty degrees around the front of the chariot from left to right', 'LT_GOLDEN', '', 'The rising sun ahead of them lights their faces warm gold: they face the dawn. The sun catches the gold rays of the archer\'s tall bronze crown so that they blaze like a small sun (B64).', 'Heroic arc; front light because the Pandavas face the sunrise.'),
 'TT-FLD-05': ('Gentle slow push-in', 'Handheld camera with a subtle, natural breathing sway, as if the operator holds his breath with him', '', '', 'The dawn light from screen-right lights his wet eyes and makes the gold rays of his bronze crown glint even in his grief (B64).', 'His world shakes: the only handheld in the teaser.'),
 'TT-FLD-06': ('Very slow push-in', 'Static shot: the camera holds perfectly still; he is the calm centre of the frame', 'LT_BUTTERFLY', '', 'Soft frontal butterfly light from the dawn sky, calm and even on his face.', 'Krishna is never moved by the camera.'),
 'TT-FLD-07': (None, None, 'LT_DIVINE', '', '', 'Awe: push-in kept.'),
 'TT-FLD-08': (None, None, 'LT_SIL', '', '', 'Kala (B73, B86): the owner\'s cosmic image; Arjuna kneels from behind under the eclipse.'),
 'TT-FLD-09': ('Slow push-in', 'The camera rises slowly straight up on a pedestal from his chest to just above his eye line as he draws', 'LT_GOLDEN', '', 'The low sun ahead of him lights his face, the arrowhead and the gold rays of his tall bronze crown, which blaze like a small sun; a warm gold rim light outlines his hair and shoulders (B64).', '"He rises": the camera rises with him.'),
 'TT-NGT-01': ('Gentle slow push-in', 'The camera creeps in almost imperceptibly on a dolly', 'LT_SPLIT', '', 'Split light: the lamp lights only the side of his face toward it; the other half falls into darkness.', 'ALT line shot.'),
 'TT-NGT-02': ('Slow push-in', 'Static shot: the camera holds perfectly still; only the flame and the shadows move', '', 'Composition: frame within a frame, the two men seen between two dark carved sal-wood pillars in the soft foreground.', '', 'Scene master: confinement.'),
 'TT-NGT-03': ('Very slow push-in', 'Static shot: the camera holds perfectly still; only the lamplight flickers across the eye', 'LT_SPLIT', '', 'Split light: lamp on one side only, the other side of his face in darkness.', 'The tear needs stillness.'),
 'TT-NGT-04': ('Very slow push-in', 'The camera creeps in almost imperceptibly on a dolly', 'LT_SPLIT', '', 'Split light: lamp on one side only, the other side of his face in darkness.', 'No hope: creep-in.'),
 'TT-NGT-05': ('Gentle slow push-in', 'The camera drifts slowly sideways to the right past the lamp flame in the soft foreground, creating parallax', 'LT_SPLIT', 'The flame of the clay lamp sits soft and out of focus in the near foreground at the lower edge of the frame.', 'Split light: the lamp lights only the side of his face toward it.', 'Counting the dead past the last light.'),
 'TT-NGT-06': ('Gentle slow push-in', 'Static shot: the camera holds perfectly still; only the lamplight moves on his face', 'LT_LOOP', '', 'Loop light: the lamp slightly to one side and below eye level, a small nose shadow on his cheek.', 'Time speaks: no movement.'),
 'TT-NGT-07': ('Very slow push-in', 'Static shot on the lamp: the camera holds perfectly still', '', '', '', 'Insert: the flame dies on a still frame.'),
 'TT-RISE-01': (None, None, 'LT_SILK', '', '', 'Scene master for the arena.'),
 'TT-RISE-02': (None, None, 'LT_HARD', '', '', 'Arc around the hero kept.'),
 'TT-RISE-04': (None, None, 'LT_SILK LT_SOFT', '', 'Sunlight through a saffron silk canopy falls soft and warm on her face.', 'Side tracking kept; silk-filtered beauty light.'),
 'TT-RISE-05': (None, None, 'LT_LIGHTNING', '', '', 'ALT storm master.'),
 'TT-RISE-06': ('Slow push-in', 'Slow pull-back away from the archer, revealing the storm and the burning forest around him', 'LT_FIRE', '', '', 'Reveal the scale of the storm.'),
 'TT-RISE-07': ('Slow push-in', 'A slow short arc of about thirty degrees from left to right toward her three-quarter face', 'LT_CLAMSHELL', '', 'Clamshell beauty light: soft warm light from above and a golden bounce from the polished floor below, her jewels glittering.', 'The empress: arc + beauty light (owner wish: glamorous Draupadi, always dignified).'),
 'TT-EXL-01': (None, None, 'LT_FLAT', '', '', 'Scene master for the exile road.'),
 'TT-EXL-02': ('Slow tracking shot alongside her', 'The camera moves slowly backward ahead of her as she walks toward it', 'LT_SOFT', '', '', 'Reverse tracking: she walks into us; her eyes end on the lens.'),
 'TT-EXL-03': ('Slow push-in', 'Static shot from a low angle: the camera holds perfectly still; he walks toward the lens until his chest fills the frame', '', 'Low angle, the camera at the height of his waist looking up.', '', 'Bhima as a wall coming at us.'),
 'TT-EXL-05': (None, None, 'LT_SNOW', '', '', 'Scene master for Indrakila.'),
 'TT-EXL-07': ('Slow crane up', 'The camera spirals slowly upward around him as the light pours down', 'LT_DIVINE', '', '', 'Rising spiral for the gift (fallback: the old crane up; Day-0 C-test).'),
 'TT-EXL-08': ('Very slow push-in', 'Static shot: the camera holds perfectly still; only the mist and the crane move', 'LT_BLUE', 'Composition: reflection shot, the king, the white crane and the sky mirrored upside down in the perfectly still water of the lake.', '', 'Reflection: the riddle of the lake.'),
 'TT-EXL-09': ('Very slow push-in', 'The camera creeps in almost imperceptibly on a dolly', 'LT_CAUSTIC', '', 'Cool blue-hour light, faint rippling reflections from the lake moving across his face.', 'Listening: creep-in.'),
 'TT-EXL-12': (None, None, 'LT_DIVINE', 'Perfectly centred symmetrical composition.', '', 'Scene master for the court; the envoy is light only.'),
 'TT-EXL-14': ('Slow push-in', 'Static shot from a slight low angle: the camera holds perfectly still; he dominates the frame', 'LT_RIM LT_BOUNCE', 'Slight low angle: the camera sits just below his chin line looking up at him.', 'The high arch behind him rims his crown and shoulders; warm bounce from the polished floor lights his face from below.', 'The refusal: arrogance is stillness from below.'),
 'TT-WAR-01': ('Slow push-in', 'Handheld camera with controlled shake that jolts slightly with each release', 'LT_RIM', '', '', 'Inside the storm of his arrows.'),
 'TT-WAR-03': (None, None, '', '', '', 'Overhead dive kept (descending aerial).'),
 'TT-WAR-05': (None, None, 'LT_FIRE LT_MOON', '', '', 'Night master.'),
 'TT-WAR-06': (None, None, 'LT_UNDER', '', 'The fires on the ground light him from below; cold moonlight on his shoulders.', "Worm's-eye on the giant."),
 'TT-WAR-07': (None, None, 'LT_MONO_RED LT_SIL', '', '', 'Sunset silhouette (ALT).'),
 'TT-WAR-08': ('Slow push-in', 'Slow creeping push-in toward his eye along the arrow shaft', 'LT_RIM', '', '', 'Duel pair, mirrored with WAR-09: he faces screen-left.'),
 'TT-WAR-09': ('Slow push-in', 'Slow creeping push-in toward his eye along the arrow shaft', 'LT_RIM', '', '', 'Duel pair, mirrored with WAR-08: he faces screen-right.'),
 'TT-WAR-10': ('Slow push-in', 'Static shot: the camera holds perfectly still; the two maces enter the frame and collide in its centre', '', '', '', 'The clash reads best on a still frame.'),
 'TT-WAR-12': (None, None, 'LT_VOLUMETRIC', '', '', 'War day master.'),
}
CONT_SENTENCE = ('Keep the set, the light direction, the time of day, the colour palette and every costume and ornament exactly as in '
                 'the attached earlier frames of this scene.')
CHAIN_C2 = {'TT-HALL-02': 'TT-HALL-01', 'TT-FLD-05': 'TT-FLD-04', 'TT-FLD-08': 'TT-FLD-07', 'TT-FLD-09': 'TT-FLD-08', 'TT-EXL-09': 'TT-EXL-08'}

MOVE_KEYS = [  # order matters
 ('flies with', 'MV_FPV'), ('static shot', 'MV_STATIC'), ('creeps', 'MV_CREEP'), ('spirals', 'MV_SPIRAL'), ('pedestal', 'MV_PED_UP'), ('drifts slowly sideways', 'MV_DRIFT'),
 ('breathing sway', 'MV_HAND_SUBTLE'), ('jolts', 'MV_HAND_KINETIC'), ('backward ahead', 'MV_TRACK_REV'), ('crane up and back', 'MV_CRANE_OUT'),
 ('crane down', 'MV_CRANE_DOWN'), ('crane up', 'MV_CRANE_UP'), ('pull back', 'MV_PULL_OUT'), ('pull-back', 'MV_PULL_OUT'), ('tilt up', 'MV_TILT_UP'),
 ('tilt down', 'MV_TILT_DOWN'), ('descending aerial', 'MV_OVERHEAD_DIVE'), ('aerial glide', 'MV_AERIAL'), ('arc', 'MV_ARC'), ('circle', 'MV_ARC'),
 ('lateral dolly', 'MV_TRACK_SIDE'), ('tracking shot alongside', 'MV_TRACK_SIDE'), ('pan', 'MV_PAN'),
 ('push-in', 'MV_PUSH_IN')]
SIZE_KEYS = [('macro', 'SZ_INSERT'), ('extreme close', 'SZ_ECU'), ('medium close', 'SZ_MCU'), ('over-the-shoulder', 'SZ_OTS'),
             ('close', 'SZ_CU'), ('medium-wide', 'SZ_MWS'), ('medium shot', 'SZ_MS'), ('establishing', 'SZ_EST'), ('extreme wide', 'SZ_EWS'),
             ('wide', 'SZ_WS'), ('aerial', 'SZ_EWS'), ('black void', 'SZ_INSERT')]
ANGLE_KEYS = [('top-down', 'AN_BIRD'), ('aerial', 'AN_HIGH'), ('ground-level', 'AN_GROUND'), ('low tracking', 'AN_GROUND'),
              ('low-angle', 'AN_LOW'), ('low angle', 'AN_LOW'), ('high wide', 'AN_HIGH')]

# ---------------------------------------------------------------- ffmpeg grade chains (unifier, deliberately gentle)
GRADE_VF = {
 'HALL_AMBER': 'colorbalance=rs=0.03:bs=-0.04:rm=0.04:bm=-0.03:rh=0.03:bh=-0.02,eq=contrast=1.06:saturation=1.02:gamma=0.98',
 'FIELD_DAWN': 'colorbalance=rs=-0.04:bs=0.05:rh=0.04:bh=-0.03,eq=contrast=1.04:saturation=0.95',
 'FIELD_VISION': 'eq=contrast=0.96:brightness=0.02:saturation=0.92,colorbalance=rh=0.03:gh=0.02:bh=-0.02',
 'NIGHT_EMBER': 'colorbalance=rs=0.02:bs=-0.02:rm=0.05:bm=-0.05,eq=contrast=1.08:gamma=0.95:saturation=0.95',
 'RISE_NOON': 'eq=contrast=1.04:saturation=1.08',
 'KHANDAVA_DUSK': 'colorbalance=rs=-0.03:bs=0.04:rh=0.05:bh=-0.04,eq=contrast=1.06',
 'MAYA_GOLD': 'colorbalance=rm=0.03:bm=-0.03:rh=0.03:bh=-0.03,eq=saturation=1.05',
 'EXILE_GREY': 'eq=saturation=0.72:contrast=0.96,colorbalance=rm=0.02:bm=-0.01',
 'HIMALAYA_COLD': 'colorbalance=rs=-0.03:bs=0.04:rm=-0.02:bm=0.03,eq=saturation=0.9',
 'LAKE_DUSK': 'colorbalance=rs=0.01:bs=0.04:gm=-0.01,eq=saturation=0.9:contrast=0.98',
 'VIRATA_NOON': 'colorbalance=rm=0.03:gm=0.01:bm=-0.04,eq=contrast=1.04',
 'EMBASSY_LIGHT': 'eq=saturation=0.95',
 'COURT_COLD': 'colorbalance=rs=-0.02:bs=0.02:rm=-0.01:bm=0.02,eq=saturation=0.9:contrast=1.05',
 'WAR_DUST': 'colorbalance=rm=0.04:gm=0.01:bm=-0.05,eq=saturation=0.8:contrast=1.1',
 'WAR_NIGHT': 'colorbalance=rs=-0.03:bs=0.05:rh=0.05:bh=-0.04,eq=contrast=1.08:gamma=0.95',
 'WAR_SUNSET': 'colorbalance=rm=0.06:gm=-0.01:bm=-0.06,eq=contrast=1.1:saturation=1.05',
 'TITLE_GOLD': '',
}
FINISH_VF = 'noise=c0s=6:c0f=t,vignette=angle=PI/5'   # one grain and one vignette over every shot: the glue between clips

# ---------------------------------------------------------------- character sheets
def sheet_prompt(cid, photo):
    return ('Character turnaround sheet of the same person as the attached ' + cid + ' reference, with exactly the same face, body, '
            'skin tone, costume, jewellery and hair in every view, on one plain mid-grey background: five full-length views in a row '
            '(front, three-quarter left, left profile, three-quarter right, back) at the same scale, and below them four head-and-'
            'shoulder close-ups (neutral, anger, grief, quiet resolve). Soft even studio light, every detail of face, fabric and ornament '
            'sharp. ' + photo + ' No labels, no numbers, no letters anywhere.' + (' ' + SHEET_EXTRA[cid] if cid in SHEET_EXTRA else ''))


# B48: one-sided marks follow the LOCKED portrait, never a side word (two sheet rounds came out mirrored)
SHEET_EXTRA = {
    'SAH_D': ('His small cheekbone mole and his single gold earring stay on exactly the same side of his face as in the attached '
              'portrait, in every view and every close-up; the face is never mirrored. Do not copy the small star mark from the '
              'corner of any attached image.'),
    'DRP_C': ('Every small mark on her face stays on exactly the same side as in the attached portrait, in every view; the face is '
              'never mirrored. Do not copy the small star mark from the corner of any attached image.'),   # B53
    'ARJ_D': ('He stays with the same short, neat black beard and moustache in every view and every close-up, never clean-shaven; the '
              'face is never mirrored. Do not copy the small star mark from the corner of any attached image.'),   # B54
    'ARJ_H': ('He stays with the same short, neat black beard and moustache and wears the same tall bronze kirita crown with gold rays in every view and '
              'every close-up, never clean-shaven; the face is never mirrored. Do not copy the small star mark from the corner of any '
              'attached image.'),   # B54
}
# B49: frames made without their scene master. TT-NGT-03 is an eye close-up: the face plates and the lamp light carry it,
# so the teaser does not wait for NGT-02 (Sanjaya's full-length and sheet, the lamp).
NO_ANCHOR = {'TT-NGT-03': 'an eye close-up; the face plates and the lamp light carry it (B49)',
             'TT-WAR-14': 'day three, late afternoon, the Mahendra weapon (B56, B86: the owner\'s arrow); the volley master WAR-12 is a morning shot'}
# B57: make a shot earlier than its place in the cut, so a look the owner chose carries forward as an anchor
# (Bhishma's lion-throne in HALL-07, storyboard 14, sets the elders' dais for HALL-04, storyboard 7)
MAKE_BEFORE = {'TT-HALL-07': 'TT-HALL-04'}
# A frame made again in the Grand Look that keeps the owner's chosen take: its own old frame is attached first (B63).
KEEP_OWN = {'TT-HALL-07': ("The first attached image is the owner's chosen earlier take of this very shot: keep his pose, framing, "
                           "expression and face exactly as in it, while the hall behind him, its pillars, arches and light, follow "
                           "the other attached frames and the hall plate.")}
# B50: a character whose sheet cannot be used: its LOCKED full-length (<id>:full_length) takes the sheet's place in every stack
NO_SHEET = {'SAH_D': 'three sheet rounds came out mirrored (B48, B50)'}
# B64 (6 Dec, night): sheets that still show an old look. They are left out of every frame and motion stack until they are
# made again from the new portraits (with the trailer); the new portrait alone carries the face.
SHEET_STALE = {'DSH_C': 'no sheet yet: new look B87 (portrait and full-length first, then the owner locks it)', 'ARJ_D': 'the new portrait of B64; the sheet shows the old Arjuna', 'ARJ_H': 'the new portrait of B64; the sheet shows the old Arjuna'}
# B64-B65: frames changed in place. The current frame is attached first and kept; only the named person changes, from the
# attached reference (none for a hair change). Cheaper and safer than a full remake: framing, light and everyone else stay.
_ARJ_EDIT = ("The first attached image is the current frame of this very shot: keep its framing, camera angle, set, light, colours "
             "and every other person, horse and object exactly as in it, and keep the archer-prince's pose and gesture; change "
             "only the archer-prince himself, so that his face, hair, crown, armour and ornaments match his attached new reference "
             "portrait exactly: youthful, radiant and noble, never a grim soldier.")
_KRS_EDIT = ("The first attached image is the current frame of this very shot: keep its framing, camera angle, set, light, colours "
             "and every other person, horse and object exactly as in it, and keep the charioteer's pose and gesture; change only the "
             "charioteer himself, so that his face, natural dark warm brown skin (never blue), hair, gold headband with one peacock "
             "feather, tilak, earrings and necklaces match the attached KRISHNA image exactly (B86).")
_DSH_EDIT = ("The first attached image is the current frame of this very shot: keep its framing, camera angle, set, light, colours, "
             "the queen exactly as she is (her face, hair, garment, pose and tears), the taut cloth between them and everyone behind; "
             "change only the man pulling the cloth, so that his face, heavy bull-necked build, beard, scar through the left eyebrow, "
             "diadem, bottle-green and maroon silk and armlets match the attached DSH_C image exactly, keeping his pose and his hands "
             "only on the cloth (B87).")
_HALL_LOSS = "They lost their ornaments at the dice: no crown, diadem, earring, necklace, pearl or armlet on any of them."   # B69, CE 2.58.9-10
_ARJ_EDIT_HALL = ("The first attached image is the current frame of this very shot: keep its framing, set, light, colours, every "
                  "brother's pose and silk garments, and the other four brothers' faces exactly as in it; change only two things: "
                  "the bearded archer, the third brother in the row, gets the face and hair of his "
                  "attached new reference portrait exactly (youthful, radiant and noble, his jaw set); and all five brothers lose "
                  "every crown, diadem, earring, necklace, pearl and armlet, so that they sit bare-headed with no jewellery at all. "
                  + _HALL_LOSS)
EDIT_OWN = {
    'TT-FLD-03': (_KRS_EDIT, ['KRISHNA']), 'TT-FLD-05': (_KRS_EDIT, ['KRISHNA']), 'TT-FLD-06': (_KRS_EDIT, ['KRISHNA']), 'TT-FLD-07': (_ARJ_EDIT, ['ARJ_H']),
    'TT-FLD-09': (_KRS_EDIT, ['KRISHNA']), 'TT-FLD-11': (_ARJ_EDIT, ['ARJ_H']), 'TT-FLD-04': (_ARJ_EDIT, ['ARJ_H']),
    'TT-HALL-11': (_ARJ_EDIT_HALL, ['ARJ_D']),
    'TT-HALL-14B': (_DSH_EDIT, ['DSH_C']),   # B87: his new look into the made frame
    # B69: the royals' clothing checked against the CE: ornaments lost at the dice (2.58.9-10), upper garments thrown off (2.61.39)
    'TT-HALL-03': ("The first attached image is the current frame of this very shot: keep its framing, set, light, colours, the "
                   "king's face, expression, pose and white silk, and the two brothers behind him exactly as in it; change only "
                   "their ornaments: take away the king's gold diadem, his pearls and every piece of his jewellery so that he sits "
                   "bare-headed with his own hair, and take every crown, earring, necklace and armlet off the two brothers behind "
                   "him. " + _HALL_LOSS, []),
    'TT-HALL-08': ("The first attached image is the current frame of this very shot: keep its framing, low camera angle, set, "
                   "light, colours, the giant prince's face, pose, clenched fists and red cloth hair band, and every person's place "
                   "exactly as in it; change only the clothes: the giant prince and the brothers seated behind him have thrown off "
                   "their upper garments, so they are bare-chested in their lower garments, bare-headed, with no crown, armlet, "
                   "necklace or any jewellery; the giant's bare body as huge and powerful as his build.", []),
    'TT-HALL-06': ("The first attached image is the current frame of this very shot: keep everything in it exactly, the framing, "
                   "light, chamber, her face, expression, garment and pose; change only her hair, binding all of it into one long, "
                   "thick, neatly plaited braid that falls forward over her right shoulder down to her knees.", []),
    'TT-HALL-10': ("The first attached image is the current frame of this very shot: keep everything in it exactly, the framing, "
                   "light, hall, kings, her garment and pose; change only her hair into one long thick braid falling forward over "
                   "her right shoulder to her knees, with a few strands torn loose around her face.", []),
}

# B69: anchors chosen by hand where the shot before in the cut is the wrong picture to copy (her garment, not bare-chested men)
ANCHOR_FROM = {'TT-HALL-14': 'TT-HALL-10', 'TT-HALL-16': 'TT-HALL-10', 'TT-HALL-14B': 'TT-HALL-10', 'TT-HALL-08B': 'TT-HALL-14B'}   # B85: 14B as HALL-16; B86: 08B anchors on 14B
# B69: clips whose start frame changed the costume take no portrait in the motion stack (the LOCKED portraits still wear the ornaments)
START_ONLY = {'TT-HALL-03', 'TT-HALL-08', 'TT-HALL-11', 'TT-HALL-15'}
# B86: the owner's own image is the base of the frame: attached first, kept as it is, only the named fixes
FROM_FAV = {'TT-FLD-08': 'FAV_COSMIC', 'TT-WAR-14': 'FAV_ARROW'}
_FAV_EDIT = ("The first attached image is the owner's locked favourite: keep it exactly as it is, its composition, light, colours and "
             "every detail, and change only what differs in the description below.")
# B69: a new frame made as an edit of another shot's finished frame (same people, same places; only the change is new)
EDIT_FROM = {
    'TT-HALL-15': ('TT-HALL-11', "The first attached image shows these same five brothers in this same hall: keep its framing, camera, set, "
                   "light, colours and every brother's face, hair and place exactly as in it; change only their clothes and posture: "
                   "each has thrown off his upper garment, which lies crumpled on the floor before him, so they sit bare-chested in "
                   "their lower garments, bare-headed, with no jewellery; heads bowed, the giant's fists clenched on his knees."),
}


def _cam_id(text):
    t = text.lower()
    for k, v in MOVE_KEYS:
        if k in t:
            return v
    return 'MV_STATIC' if 'still' in t else '?'


def _first(keys, text, default):
    t = text.lower()
    for k, v in keys:
        if k in t:
            return v
    return default


def cam_sentence(mp, look):
    cut = min([i for i in (mp.find(' ' + look), mp.find(' Sound: only')) if i >= 0] or [len(mp)])
    pre = mp[:cut].rstrip().rstrip('.')
    return pre.rsplit('. ', 1)[-1]


def apply_craft(S, A, photo, frame_tail, look, edits):
    """Upgrade prompts in place and attach design columns. edits: lists of shot ids in cut order (teaser, trailer, cut-downs)."""
    order_rows = [x for e in edits for x in e]
    ids = {x['id'] for x in A}
    problems = []
    # 1. character sheets for every non-locked character in two or more shots
    count = {}
    for s in S:
        for r in s['refs'].split(';'):
            count[r] = count.get(r, 0) + 1
    chars = {x['id']: x for x in A if x['type'] == 'char'}
    sheets = []
    for cid in sorted(chars):
        if count.get(cid, 0) >= 2 and chars[cid]['status'] != 'LOCKED' and not cid.startswith('KRS'):
            sid = 'SHEET_' + cid
            if sid not in ids:
                A.append(dict(id=sid, type='sheet', name_en='Turnaround sheet: ' + chars[cid]['name_en'],
                              name_hi=chars[cid]['name_hi'] + ' (टर्नअराउंड)', visual_spec='Five views + four expressions of ' + cid,
                              prompt=sheet_prompt(cid, photo), prompt_full='-', variants='-', status='TO_MAKE',
                              notes='Made after %s is approved; attach %s. Owner approves like a portrait. Goes into every frame stack with %s.' % (cid, cid, cid)))
                ids.add(sid)
            sheets.append(cid)
    # 2. per-shot design
    pos = {sid: i for i, sid in enumerate(dict.fromkeys(order_rows))}
    for a_, b_ in MAKE_BEFORE.items():
        if a_ in pos and b_ in pos:
            pos[a_] = pos[b_] - 0.5
    by = {s['shot']: s for s in S}
    for s in S:
        d = DESIGN.get(s['shot'], (None, None, '', '', '', ''))
        old, new, lt, fadd, ladd, why = d
        if old:
            key = ' ' + old + '. '
            if s['motion_prompt'].count(key) != 1:
                problems.append('%s: camera sentence "%s" not found once' % (s['shot'], old))
            else:
                s['motion_prompt'] = s['motion_prompt'].replace(key, ' ' + new + '. ')
        s['dna'] = dna_of(s)
        dn = DNA[s['dna']]
        cam_text = new or cam_sentence(s['motion_prompt'], look)
        fp = s['frame_prompt'] or s['motion_prompt']
        lens = (re.findall(r'(\d+) ?mm', fp) or ['-'])[0]
        size = _first(SIZE_KEYS, fp.split(',')[0], '?')
        angle = _first(ANGLE_KEYS, fp.split(',')[0] + ' ' + fadd, 'AN_EYE')
        if 'Dutch' in fadd: angle = 'AN_DUTCH'
        if 'above his eye line' in fadd: angle = 'AN_HIGH'
        s['cam_id'] = _cam_id(cam_text)
        if s['cam_id'] == '?':
            problems.append('%s: no camera move found' % s['shot'])
        extra = [x for x in ('CO_FRAME' if 'frame within a frame' in fadd else '', 'CO_REFLECT' if 'reflection' in fadd else '',
                             'CO_SYM' if 'symmetrical' in fadd else '', 'LF_RACK' if 'focus holds' in (new or '') else '',
                             'LF_LAND' if 'plane of focus' in (new or '') else '', 'CO_FG' if 'foreground' in (new or '') + fadd else '') if x]
        s['camera'] = ' · '.join([size, angle, (lens + ' mm') if lens != '-' else 'lens -', s['cam_id']] + extra)
        lights = list(dict.fromkeys(dn[11].split() + lt.split())) if dn[11] != '-' else []
        s['light'] = ' '.join(lights) or '-'
        s['design_why'] = why or '-'
        add = ' '.join(x for x in (fadd, ladd) if x)
        if s['frame_prompt']:
            if frame_tail not in s['frame_prompt']:
                problems.append('%s: frame tail missing' % s['shot'])
            master = dn[13]
            if s['shot'] in KEEP_OWN:
                add = (KEEP_OWN[s['shot']] + ' ' + add).strip()

            if s['shot'] != master and s['shot'] not in NO_ANCHOR:
                add = (add + ' ' + CONT_SENTENCE).strip()
            if add:
                s['frame_prompt'] = s['frame_prompt'].replace(frame_tail, add + ' ' + frame_tail)
            if s['shot'] in EDIT_OWN:   # the edit instruction leads; the shot as it must look follows
                s['frame_prompt'] = EDIT_OWN[s['shot']][0] + ' The shot as it must look: ' + s['frame_prompt']
            elif s['shot'] in FROM_FAV:   # B86
                s['frame_prompt'] = _FAV_EDIT + ' The shot as it must look: ' + s['frame_prompt']
            elif s['shot'] in EDIT_FROM:   # B69
                s['frame_prompt'] = EDIT_FROM[s['shot']][1] + ' The shot as it must look: ' + s['frame_prompt']
    # 3. make order, anchors, chains, reference stacks
    def key(s):
        dn = DNA[s['dna']]
        return (0 if s['shot'] == dn[13] else 1, pos.get(s['shot'], 10000), s['shot'])
    by_dna = {}
    for s in sorted(S, key=key):
        by_dna.setdefault(s['dna'], []).append(s['shot'])
    edit_prev = {}
    for e in edits:
        sh = [x for x in e if x in by]
        for a, b in zip(sh, sh[1:]):
            if b not in edit_prev and a != b:
                edit_prev[b] = a
    for s in S:
        lst = by_dna[s['dna']]
        i = lst.index(s['shot'])
        master = DNA[s['dna']][13]
        anchors = []
        if s['shot'] != master and master in by:
            anchors.append('F-' + master)
        ep = CHAIN_C2.get(s['shot']) or ANCHOR_FROM.get(s['shot']) or edit_prev.get(s['shot'])
        if ep in NO_ANCHOR:
            ep = None  # a shot made alone in its own light never anchors another shot (B56: WAR-14 is dusk, WAR-02 midday)
        if ep and by.get(ep, {}).get('dna') == s['dna'] and ep in lst[:i]:
            anchors.append('F-' + ep)
        prev = [x for x in lst[:i] if x != master and x not in NO_ANCHOR]
        if prev and s['shot'] not in ANCHOR_FROM:
            anchors.append('F-' + prev[-1])
        anchors = [] if s['shot'] in NO_ANCHOR else list(dict.fromkeys(anchors))[:3]
        refs = [r for r in s['refs'].split(';') if r not in ('', '-')]
        chars_in = [r for r in refs if r in chars]
        locs = [l for l in re.findall(r'\[(LOC_[A-Z_]+)\]', DNA[s['dna']][0]) if l not in refs]
        own = ['F-' + s['shot']] if s['shot'] in KEEP_OWN else []
        stack = (own + anchors + ['SHEET_' + c for c in chars_in if c in sheets and c not in NO_SHEET and c not in SHEET_STALE] + chars_in
                 + [c + ':full_length' for c in chars_in if c in NO_SHEET] + [r for r in refs if r not in chars] + locs)
        if s['shot'] in EDIT_OWN:   # B64-B65: the frame itself, then only the new reference of the person who changes
            stack = ['F-' + s['shot']] + EDIT_OWN[s['shot']][1]
        elif s['shot'] in FROM_FAV:   # B86: the owner's image first
            stack = [FROM_FAV[s['shot']]] + [x for x in stack if x != FROM_FAV[s['shot']]]
        elif s['shot'] in EDIT_FROM:   # B69: only the finished frame it is an edit of
            stack = ['F-' + EDIT_FROM[s['shot']][0]]
        s['make_order'] = '%s %d/%d' % (s['dna'], i + 1, len(lst))
        s['anchor'] = ';'.join(anchors) or '-'
        s['ref_stack_frame'] = ';'.join(list(dict.fromkeys(stack))[:14])
        if s['shot'] in NO_ANCHOR:
            s['chain'] = 'J0 made alone, without the scene master: ' + NO_ANCHOR[s['shot']]
        elif s['shot'] in CHAIN_C2:
            s['chain'] = 'J2 continuous action from %s' % CHAIN_C2[s['shot']]
        elif s['shot'] == master:
            s['chain'] = 'M scene master (make first)'
        elif ep and by.get(ep, {}).get('dna') == s['dna']:
            s['chain'] = 'J1 same scene as %s' % ep
        else:
            s['chain'] = 'J0 new scene in the cut' if pos.get(s['shot']) is not None else 'J1 ALT (same scene anchors)'
        if s['shot'] in EDIT_FROM:
            s['chain'] = 'J1 an edit of the finished frame of %s (B69): make it after that frame' % EDIT_FROM[s['shot']][0]
        mot = ['START=F-' + s['shot']]
        refs_m = ['SHEET_' + c for c in chars_in if c in sheets and c not in NO_SHEET and c not in SHEET_STALE][:2] + chars_in[:2]
        if refs_m and s['shot'] not in START_ONLY:
            mot.append('REF=' + ','.join(dict.fromkeys(refs_m)))
        if s['shot'] in CHAIN_C2:
            mot.append('CLIP=last 3 s of %s (Omni only)' % CHAIN_C2[s['shot']])
        s['ref_stack_motion'] = '; '.join(mot)
    return problems


def library_rows(S):
    used = {}
    for s in S:
        for tok in s['camera'].split(' · ') + s['light'].split():
            used.setdefault(tok, []).append(s['shot'][3:])
    cam = [dict(id=c[0], family=c[1], name=c[2], source=c[3], prompt=c[4], story=c[5], use_mb=c[6], ai_risk_fix=c[7],
                used_in_kit=' '.join(used.get(c[0], [])) or '-') for c in CAM]
    lit = [dict(id=c[0], name=c[1], source=c[2], period=c[3], our_version=c[4], prompt=c[5], mood=c[6], use_mb=c[7], risk=c[8],
                used_in_kit=' '.join(used.get(c[0], [])) or '-') for c in LIGHT]
    dna = [dict(zip(DNA_COLS, (k,) + v)) for k, v in DNA.items()]
    return cam, lit, dna
