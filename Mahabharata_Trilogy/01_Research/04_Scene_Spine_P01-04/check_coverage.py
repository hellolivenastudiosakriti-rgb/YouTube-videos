# Usage: python3 check_coverage.py SCENE_SPINE_P0N_X.md <BORI e-text MBh0N_UR.txt> <parva number>
# Prints any adhyaya or verse of the parva not covered by a card header's CE reference.
import re,sys
spine,etext,parva=sys.argv[1],sys.argv[2],int(sys.argv[3])
last={}
for l in open(etext,encoding='utf-8',errors='replace'):
    m=re.match(r'^%02d(\d{3})(\d{3})'%parva,l)
    if m:
        a,v=int(m.group(1)),int(m.group(2)); last[a]=max(last.get(a,0),v)
whole=set(); verses={}
hdr=re.compile(r'^\*\*([A-Z]{2}-\d\d-\d\d) · .*?\*\* · `[^`]*`.*? · CE (.+)$')
def add(a,v1,v2):
    verses.setdefault(a,set()).update(range(v1,v2+1))
n=0
for line in open(spine,encoding='utf-8'):
    m=hdr.match(line.strip())
    if not m: continue
    n+=1
    for part in m.group(2).split(','):
        part=part.strip().replace('—','–')
        r=re.match(r'^(\d+)\.(\d+)(?:\.(\d+))?(?:–(?:(\d+)\.(\d+)(?:\.(\d+))?|(\d+)))?$',part)
        if not r or int(r.group(1))!=parva:
            print('UNPARSED',m.group(1),repr(part)); continue
        a=int(r.group(2)); v=r.group(3)
        if r.group(4):  # range to another adhyaya
            b=int(r.group(5)); w=r.group(6)
            if v: add(a,int(v),last[a])
            else: whole.add(a)
            for x in range(a+1,b): whole.add(x)
            if w: add(b,1,int(w))
            else: whole.add(b)
        elif r.group(7):
            add(a,int(v),int(r.group(7))) if v else [whole.add(x) for x in range(a,int(r.group(7))+1)]
        else:
            if v: add(a,int(v),int(v))
            else: whole.add(a)
print('cards',n)
missing=[a for a in sorted(last) if a not in whole and a not in verses]
print('adhyayas with no card:',missing)
for a in sorted(verses):
    if a in whole: continue
    gap=sorted(set(range(1,last[a]+1))-verses[a])
    if gap:
        # compress
        rs=[];s=p=gap[0]
        for x in gap[1:]:
            if x==p+1: p=x
            else: rs.append((s,p)); s=p=x
        rs.append((s,p))
        print(f'{parva}.{a} (of {last[a]}) uncovered:',', '.join(f'{x}' if x==y else f'{x}-{y}' for x,y in rs))
