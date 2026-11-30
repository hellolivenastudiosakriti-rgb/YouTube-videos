import json, re, sys, os
sys.path.insert(0, '.'); sys.path.insert(0, '/home/user/YouTube-videos/Mahabharata_Trilogy/04_Production/tools')
from shots import S
J = '/home/user/YouTube-videos/Mahabharata_Trilogy/kathadeep_bridge/jobs/TEASER60'
EMO = {
'T02':'Rahasya, laalach — ungliyon mein ek sukhad bhookh.','T03':'Saans ruk jaaye — paasa rukta hai, sab kuch tay.',
'T04':'Vismay aur bhay — ek aankh jisne sab dekh liya.','T05':'Vishaalta — do samudra, beech mein maut ki patti.',
'T06':'Atal tyaag — chehra patthar, aankhon mein gehra dukh nahi, sirf nishchay.','T07':'Divya vismay — raaja upar dekhte hain, woh hilta nahi.',
'T08':'Swabhimaan aur chunauti — dheemi garaj, aankh mein ghaav.','T09':'Agni ka janm — shaant, bhayanak sundarta; aankhen seedhi.',
'T10':'Thanda sukh — muskaan jo zeher hai.','T11':'Khokhlapan — dharma ka raaja, haar ki prarthana jaisi awaaz.',
'T12':'Jeet ka zeher — phusphusaahat, aankh mein chamak.','T13':'Agni-saman sannata — gussa jo kaanpta nahi, sirf kaatta hai.',
'T14':'Jwalamukhi — kaanpte hoth, muththi mein muththi.','T15':'Vriddh mahima — udaas, vishaal, phir sher ki dahaad.',
'T16':'Upar se niyati — ek ghoomta chakra.','T17':'Raat mein aag ka jungle — vismay.',
'T18':'Toot-na — duniya ka sabse bada dhanurdhar haar maanta hai.','T19':'Brahmaand — kaal ka roop, aatank aur shraddha.',
'T20':'Punarjanm — dhanush phir chadhta hai; sab kaanp uthte hain.'}
def flow_dur(g): return 6 if g <= 6 else 8
CR = {6: 10, 8: 12}
shots = []
for s in S:
    sid = s[0]
    fr = open(f'{J}/prompts/frames/{sid}.txt', encoding='utf-8').read().split('\n', 2)[2].strip()
    vi = open(f'{J}/prompts/video/{sid}.txt', encoding='utf-8').read().split('\n', 2)[2].strip()
    d = flow_dur(s[10])
    shots.append(dict(id=sid, kind=s[3], who=s[5], line=s[6], src=s[7], refs=s[8] + [s[9]], dur=d, cr=CR[d], screen=s[11], emo=EMO[sid], frame=fr, video=vi))
cb = open(f'{J}/character_bible.md', encoding='utf-8').read()
ports = re.findall(r"## `([A-Z0-9_]+)` — ([^\n]+)\n\*\*Portrait prompt\*\*\n```text\n(.*?)\n```\n\*\*Full-body costume prompt\*\* \(portrait attach karke\)\n```text\n(.*?)\n```", cb, re.S)
crowd = re.findall(r"## `([A-Z0-9_]+)` — ([^\n]+)\n```text\n(.*?)\n```", cb, re.S)
ab = open(f'{J}/assets_bible.md', encoding='utf-8').read()
places = re.findall(r"### `([A-Z0-9_]+)` — ([^\n]*)\n(?:Teaser: [^\n]*\n)?```text\n(.*?)\n```", ab, re.S)
refs = [dict(id=i, name=n, p=p, full=f) for i, n, p, f in ports] + [dict(id=i, name=n, p=p, full='') for i, n, p in crowd if i not in [x[0] for x in ports]] + [dict(id=i, name=n, p=p, full='') for i, n, p in places]
data = json.dumps(dict(shots=shots, refs=refs), ensure_ascii=False).replace('</', '<\\/')
html = open('dash_tpl.html', encoding='utf-8').read().replace('__DATA__', data)
open('../teaser-dashboard.html', 'w', encoding='utf-8').write(html)
print(len(shots), 'shots', len(refs), 'refs', sum(x['cr'] for x in shots), 'credits', sum(x['dur'] for x in shots), 's')
