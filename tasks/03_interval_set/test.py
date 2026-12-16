import random
s=IntervalSet(); s.add(1,5); s.add(5,8); assert s.intervals()==[(1,8)]
s.add(10,12); s.remove(3,11); assert s.intervals()==[(1,3),(11,12)]
assert s.gaps(0,15)==[(0,1),(3,11),(12,15)] and s.gaps(1,3)==[] and s.gaps(5,5)==[]
s.add(7,7); s.remove(2,1); assert s.total()==3
for seed in range(60):
    r=random.Random(seed); s=IntervalSet(); m=set()
    for _ in range(60):
        a=r.randint(-30,30); b=a+r.randint(-2,14)
        if r.random()<.55: s.add(a,b); m|=set(range(a,b))
        else: s.remove(a,b); m-=set(range(a,b))
        iv=[tuple(x) for x in s.intervals()]
        assert iv==sorted(iv) and all(x<y for x,y in iv) and all(iv[i][1]<iv[i+1][0] for i in range(len(iv)-1))
        assert {v for x,y in iv for v in range(x,y)}==m and s.total()==len(m)
    a=r.randint(-35,0); b=r.randint(1,40); g=[tuple(x) for x in s.gaps(a,b)]
    assert {v for x,y in g for v in range(x,y)}==set(range(a,b))-m and all(g[i][1]<g[i+1][0] for i in range(len(g)-1))
    assert all((v in s)==(v in m) for v in range(-50,60))
