import sys,glob,collections
pat=sys.argv[1]
h=collections.Counter();s=0;br=set();sec=0;pr=0;dp=0
for fn in glob.glob(pat):
    for l in open(fn):
        t=l.split()
        if t[-1]!='END': continue
        assert int(t[1]) not in br; br.add(int(t[1]))
        s+=int(t[3]);dp+=int(t[11]) if t[10]=='degpass' else 0;pr+=int(t[7]);sec+=float(t[9])
        for kv in t[t.index('hist')+1:-1]:
            k,v=kv.split(':');h[int(k)]+=int(v)
print('branches',len(br),'stars',s,'pruned nodes',pr,'cpu sec',round(sec))
print('stars passing |C|>=need and cell-degree test:',dp)
print('max |C|',max(h) if h else None)
thr=int(sys.argv[2])
print('stars with |C|>=',thr,':',sum(v for k,v in h.items() if k>=thr))
print('hist',sorted(h.items()))
