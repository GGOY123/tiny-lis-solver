import bisect,glob
f,=glob.glob('/input/*')
a=map(int,open(f).read().split());n=next
o=open(f'/out{f[3:-2]}out','w')
for _ in[0]*n(a):
 d=[]
 for x in map(n,[a]*n(a)):i=bisect.bisect(d,x-1);d[i:i+1]=x,
 print(len(d),file=o)