# Every spoken line and card of Handoff 1. One source of truth: shots, screenplays, sound manifests and dubs read from here.
# flag: V = verbatim meaning of the CE verse(s); T = trimmed or condensed, meaning kept (CANON_KEEPER signs); NR = our own wording (cards, joins)
# kind: ON = lip-sync on screen (model speech -> STS -> STT); OFF = voice over other picture (TTS); CARD = title card text; WALLA = crowd layer
# pace: words per second used for timing checks (OFF lament 1.8; ON slow drama 1.6; whisper 1.4)

L = []
def line(id_, spk, kind, text, src, flag, delivery, pace=1.6, sub=None, note='', v3=''):
    L.append(dict(id=id_, speaker=spk, kind=kind, text_hi=text, source=src, flag=flag, delivery=delivery,
                  pace=pace, subtitle=sub or '', notes=note, v3=v3))

# ---------- TEASER "प्रश्न" ----------
line('L01', 'SHK_B', 'ON', 'जितम्।', '2.54.11', 'V', 'soft, silky, almost bored; an early win; then a thin wicked half-smile and one low chuckle through the nose (2.54.11 prahasann iva: as if laughing)', 1.2,
     sub='जीत लिया!', note='Single Sanskrit word: Hindi subtitle, no spoken meaning (U5).')
line('L02', 'YUD_D', 'ON', 'ऐसी पांचाली को दाँव पर लगाकर — मैं खेलता हूँ, सौबल।', '2.58.37', 'V',
     'hollow, quiet, each word costs him; eyes lift only on "सौबल"', 1.9)
line('L03', 'SHK_B', 'ON', 'जितम्!', '2.58.43', 'V', 'a triumphant whisper, eyes flicking up; then a slow wicked smile and a soft, low laugh (2.58.43 jitakāśī madotkaṭaḥ: flushed with victory, drunk with pride; both are our reading)', 1.2, sub='जीत लिया!')
line('L04', 'DRP_C', 'ON', 'सभा में उस जुआरी से पूछो — पहले तुमने किसे हारा था — स्वयं को, या मुझे?', '2.60.7', 'V',
     'fierce and fast, her voice shaking with fury: rising to a shout on "पहले तुमने किसे हारा था", then the last three words a burning cry, slow and separate; never sobbing (B69: the owner wants it more intense)', 2.0,
     v3='[furious, her voice shaking] सभा में उस जुआरी से पूछो — [shouting] पहले तुमने किसे हारा था? [a burning cry, slow] स्वयं को… या… मुझे?')
line('L04b', 'DRP_C', 'ON', 'पहले तुमने किसे हारा था — स्वयं को, या मुझे?', '2.60.7', 'V', 'tail of L04 (same take, cut at the first dash)', 2.0,
     note='Not a new recording: the edit starts the HALL-06 take at the first dash.')
line('L04c', 'DRP_C', 'ON', 'स्वयं को, या मुझे?', '2.60.7', 'V', 'last three words of the L04 take', 2.0, note='Bumper cut.')
line('L05', 'BHS_C', 'ON', 'धर्म सूक्ष्म है… मैं तुम्हारे प्रश्न का उत्तर नहीं दे सकता।', '2.60.40', 'T',
     'deep, slow, ashamed; a long breath after "है"', 1.8, note='Trim of "subhage" and "yathāvat"; meaning kept.')
line('L06', 'BHM_D', 'ON', 'इस पापी की छाती चीरकर — मैं इसका रक्त पीऊँगा!', '2.61.45-46', 'T',
     'a roar that starts low and rises; fist strikes chest on the last word', 1.4,
     note='The CE oath is conditional ("may I not reach my forefathers\' path if I do not..."); condensed to its promise. The full oath stays for Film 1.')
line('L07', 'ARJ_H', 'ON', 'राज्य से हमें क्या, गोविंद? भोगों से क्या — जीवन से भी क्या?', '6.23.32', 'V',
     'breaking with grief, fast at first then slowing; hands open', 2.0)
line('L12', 'DRP_C', 'ON', 'गोविंद!', '5.58.21', 'V',
     'one desperate, piercing cry to the one who is far away, the voice cracking at its height; eyes shut, face lifted; never sobbing', 1.0,
     v3='[a desperate, piercing cry to someone far away] गोविंदा!',
     note='B69. CE 5.58.21: Kṛṣṇa says this debt never leaves his heart, that Kṛṣṇā cried "Govinda!" to him while he was far away. '
          'The Sabhā text does not place the cry; we place it as Duḥśāsana pulls at her garment (2.61.40). Her long prayer (2.544*) is '
          'NOT CE and is never used; no Kṛṣṇa and no miracle on screen in the teaser. The temp take says गोविंदा, the last vowel held as one '
          'calls to someone far away; the subtitle keeps गोविंद.')
line('L13', 'DRP_C', 'ON', 'मैं आज रजस्वला हूँ… एक ही वस्त्र है… मुझे सभा में मत ले जा!', '2.60.25', 'V',
     'low, bent, breathless with fury and shame, then breaking into a desperate plea on the last words; never sobbing', 2.6,
     v3='[breathless, furious and ashamed, then a desperate plea] मैं आज रजस्वला हूँ… एक ही वस्त्र है… मुझे सभा में मत ले जा!',
     note='B89 (owner: the Draupadi scene must bring tears, through the truth). CE 2.60.25: she is in her period and in one garment and begs not to be taken into the hall, while Duhshasana drags her by the hair (2.60.22-24). The screenplay keeps "मूर्ख — अनार्य"; the teaser keeps the plea.')
line('L08', 'KRISHNA', 'OFF', 'कालोऽस्मि लोकक्षयकृत् प्रवृद्धः।', '6.33.32', 'V',
     'calm, vast, unhurried; light reverb; never shouted', 1.2)
line('L09', 'KRISHNA', 'OFF', 'मैं काल हूँ — लोकों का नाश करने वाला, बढ़ा हुआ।', '6.33.32', 'V',
     'same voice and space as L08, a touch closer', 2.0, note='Hindi meaning of L08 in the same voice (U5).')
line('L10', 'DHR_C', 'OFF', 'धर्मक्षेत्रे कुरुक्षेत्रे… किमकुर्वत, संजय?', '6.23.1', 'V',
     'a dry old whisper, close to the microphone', 0.78, sub='धर्मक्षेत्र, कुरुक्षेत्र में… उन्होंने क्या किया, संजय?', note='Abridged verse (pādas a, b, d). Pace from the locked voice: the tool take ran 5.6 s; keep a take of 5.6 s or less (B44). In the teasers it ends the film alone, its Hindi meaning only in the subtitle (B69, the owner: a spoken meaning drags the end).')
line('L11', 'DHR_C', 'OFF', 'धर्मक्षेत्र, कुरुक्षेत्र में… उन्होंने क्या किया, संजय?', '6.23.1', 'V',
     'the same whisper, breaking on "क्या किया"', 1.56, note='Not in the teasers (B69, the owner): L10 ends them with its meaning in the subtitle. Hindi meaning of L10 in the same voice (U5). Pace from the locked voice: the audition take ran 6.0 s; the picked take (B66) runs 4.86 s; keep a take of 5.0 s or less (B44, B68: the sung title needs the time).')
line('W01', 'X_KINGS', 'WALLA', 'धिक्… धिक्…', '2.58.38', 'V', 'three or four old men, low, overlapping, under the picture', 1.0,
     note='Layer of 3-4 elder voices (TTS), at -30 LUFS under HALL-04.')

# ---------- TRAILER "यदाश्रौषम्" (the blind king's lament, CE 1.1.95-161) ----------
line('TL01', 'DHR_C', 'OFF', 'मैं अंधा हूँ, संजय।', '1.1.98', 'T', 'flat, almost a confession', 1.4)
line('TL02', 'DHR_C', 'OFF', 'पर मैंने जो-जो सुना — वह सुनो।', '1.1.101', 'T', 'leaning in; a secret', 1.6,
     note='"पर" is our join (NR).')
line('TL03', 'DHR_C', 'OFF', 'जब मैंने सुना कि अर्जुन ने लक्ष्य बेध दिया —',
     '1.1.102', 'T', 'remembering; rising wonder and envy', 1.8, note='The bride and the kings are in the picture (RISE-04).')
line('TL04', 'DHR_C', 'OFF', 'जब मैंने सुना कि अर्जुन ने इंद्र की वर्षा रोक दी —', '1.1.104', 'T', 'awe turning to fear', 1.8,
     note='ALT: only with RISE-05/06.')
line('TL05', 'DHR_C', 'OFF', 'तभी, संजय… मुझे विजय की आशा न रही।', '1.1.102 (refrain)', 'V', 'R1: quiet, almost to himself', 1.6)
line('TL06', 'DHR_C', 'OFF', 'जब मैंने सुना कि शकुनि ने द्यूत में युधिष्ठिर का राज्य छीन लिया —', '1.1.105', 'T',
     'a guilty speed, as if hurrying past it', 1.8, note='ALT (not in the main cut: the dice speak for themselves).')
line('TL07', 'DHR_C', 'OFF', 'जब मैंने सुना कि एक-वस्त्रा द्रौपदी को सभा में लाया गया —', '1.1.106', 'T',
     'slowing, ashamed', 1.8, note='Omits "weeping", "rajasvalā" (decency) and "as if without husbands" (time).')
line('TL08', 'DHR_C', 'OFF', 'जब मैंने सुना — वन को जाते पाण्डवों की तरह-तरह की चेष्टाएँ —', '1.1.107', 'T', 'heavy', 1.8, note='ALT (not in the main cut).')
line('TL09', 'DHR_C', 'OFF', 'तभी, संजय… मुझे विजय की आशा न रही।', '1.1.107 (refrain)', 'V', 'R2: heavy, a long pause after "संजय"', 1.5)
line('TL10', 'DHR_C', 'OFF', 'जब मैंने सुना कि अर्जुन ने शिव को युद्ध में संतुष्ट किया —', '1.1.109', 'T',
     'wonder and dread', 1.8)
line('TL11', 'DHA_A', 'OFF', 'पृथ्वी से भारी क्या है?', '3.297.40', 'T',
     'deep as a cloud, slow, from everywhere; cave reverb', 1.4, note='First of the four questions in the verse; the answer is withheld (curiosity).')
line('TL12', 'DHR_C', 'OFF', 'जब मैंने सुना कि केशव ने — स्वयं को अनेक रूपों में दिखाया —', '1.1.119', 'T',
     'a whisper of terror', 1.7, note='Omits the plot to capture him (time).')
line('TL13', 'DHR_C', 'OFF', 'जब मैंने सुना कि कृष्ण ने अर्जुन को — अपने शरीर में सब लोक दिखाए —', '1.1.124', 'T',
     'awe; slower', 1.7, note='ALT: the main cut lets Krishna speak (L08, L09) instead.')
line('TL14', 'DHR_C', 'OFF', '…भाइयों के उस संग्राम में — जिसका रहस्य देवताओं से भी छिपा था —', '1.1.146', 'T',
     'breaking', 1.6, note='ALT. Excerpt; Karna\'s death is not said (spoiler rule).')
line('TL15', 'DHR_C', 'ON', 'हाय… युद्ध में केवल दस बचे।', '1.1.157-158', 'T',
     'horror; hands raised as if counting', 1.5)
line('TL16', 'SNJ_B', 'ON', 'काल प्राणियों को पकाता है… काल प्रजाओं का संहार करता है।', '1.1.188', 'V',
     'calm, low, merciful and merciless at once', 1.8)
line('TL17', 'DHR_C', 'ON', 'तभी, संजय… मुझे विजय की आशा न रही।', '1.1.102ff (refrain)', 'V', 'R3: broken into a sob', 1.4)
line('TL18', 'VAI', 'OFF', 'जो यहाँ है, वही अन्यत्र है; जो यहाँ नहीं, वह कहीं नहीं।', '1.56.33', 'V',
     'locked narrator: calm, certain, warm', 1.8, note='ALT: over NGT-07 and an ember plate before the title if the runtime allows.')
line('TL19', 'DUR_D', 'ON', 'सुई की नोक जितनी भूमि भी… हम पाण्डवों को नहीं देंगे।', '5.57.18', 'T',
     'cold, quiet, absolutely certain; no shouting', 1.6, note='CE wording: "as much land as a sharp needle\'s tip can pierce".')
line('TL20', 'DHR_C', 'ON', 'संजय… मेरी सारी बात सुनो। और मुझमें दोष मत ढूँढो।', '1.1.96', 'V', 'pleading', 1.5,
     note='ALT (NGT-01).')

# ---------- CARDS (on the ember plate, molten-gold type) ----------
C = []
def card(id_, text, src, flag, note=''):
    C.append(dict(id=id_, text=text, source=src, flag=flag, notes=note))
card('CARD-1', 'एक प्रश्न,', '-', 'NR')
card('CARD-2', 'जिसका उत्तर…', '-', 'NR')
card('CARD-3', '…अठारह अक्षौहिणी ने दिया।', '1.1.158; 1.2.10', 'NR', 'Marketing line built on the CE count.')
card('CARD-4', 'हर युद्ध एक प्रश्न से शुरू होता है।', '-', 'NR')
card('TITLE', 'महाभारत', '-', 'NR', 'Hand-lettered title; five drum hits म-हा-भा-र-त. The teaser: sung, on four hits, र and त together (B68).')
card('CARD-5', 'भाग १ — जल्द', '-', 'NR', 'Under it, small: "महाभारत के समीक्षित संस्करण (BORI) पर आधारित". Film-1 subtitle only after owner OK.')
card('CARD-A', 'अठारह अक्षौहिणी।', '1.2.10', 'NR')
card('CARD-R', 'महाभारत · भाग १ · जल्द', '-', 'NR', 'Trailer release card; add the date when fixed.')
DISC_HI = ('यह महाभारत का एक नाट्य-रूपांतर है, जो महाभारत के समीक्षित संस्करण (Critical Edition) पर आधारित है।\n'
           'इसके दृश्य, संगीत और आवाज़ें AI (कृत्रिम बुद्धि) उपकरणों की सहायता से बनाई गई हैं; कोई भी चेहरा किसी वास्तविक व्यक्ति का नहीं है; कुछ आवाज़ें वॉइस-कलाकारों की लाइसेंस-प्राप्त AI आवाज़ें हैं।\n'
           'इसका उद्देश्य किसी की धार्मिक भावना को ठेस पहुँचाना नहीं है।')
DISC_EN = ('A dramatisation of the Mahābhārata, based on its Critical Edition.\n'
           'Visuals, music and voices were created with the help of AI tools; no face belongs to a real person; some voices are licensed AI voices of voice artists.\n'
           'No offence to any faith or sentiment is intended.')
card('DISC', DISC_HI + '\n\n' + DISC_EN, '-', 'NR',
     '5 s after the last frame of the teaser, trailer and the 60/45 s cuts. Verbatim from 04_Production/Legal/DISCLAIMERS.md §1. '
     'Plain black, white type, Hindi above English, room tone only (no music).')
card('DISC-S', 'महाभारत (समीक्षित संस्करण) का नाट्य-रूपांतर · AI उपकरणों की सहायता से निर्मित\n'
     'A dramatisation of the Mahābhārata (Critical Edition) · made with AI tools', '-', 'NR',
     '2 s card for the 15 s and 30 s cuts; the full text goes in the description. The 6 s bumper has no card: platform AI label + description.')


# eleven_v3 text for OFF lines whose LOCKED voice runs on eleven_v3 (B44). make_kit builds the rest from the delivery column
# ("[delivery] text"); these three need a tag inside the line or match the take the owner picked (audition take 5, B40).
V3_EXACT = {
    'L10': '[a dry old whisper, trembling] धर्मक्षेत्रे कुरुक्षेत्रे… किमकुर्वत, संजय?',
    'L11': '[voice breaking] धर्मक्षेत्र, कुरुक्षेत्र में, उन्होंने क्या किया, संजय?',   # a comma, not the ellipsis: the take must fit 5.0 s (B68)
    'TL09': '[heavy] तभी, संजय… [a long pause] मुझे विजय की आशा न रही।',
}
for _x in L:
    if _x['id'] in V3_EXACT:
        _x['v3'] = V3_EXACT[_x['id']]
