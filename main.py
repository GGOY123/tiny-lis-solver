import bisect
import glob
f, = glob.glob('/input/*')
a = map(int, open(f).read().split())
out = open(f'/out{f[3:-2]}out', 'w')
for _ in range(next(a)):
    d = []
    for x in map(next, [a] * next(a)):
        i = bisect.bisect_left(d, x)
        d[i:i + 1] = x,
    print(len(d), file=out)