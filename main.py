import glob,bisect as b
q,=glob.glob('/i*/*')
f=open(f'/out{q[3:-2]}out','w')
for l in[*open(q)][2::2]:
 d=[]
 for x in map(int,l.split()):d[(i:=b.bisect(d,x-1)):i+1]=x,
 print(len(d),file=f)