class IntervalSet:
    def __init__(s): s.v=[]
    def add(s,a,b):
        if a>=b: return
        o=[]
        for x,y in s.v:
            if y<a or x>b: o.append((x,y))
            else: a=min(a,x); b=max(b,y)
        o.append((a,b)); s.v=sorted(o)
    def remove(s,a,b):
        if a>=b: return
        o=[]
        for x,y in s.v:
            if x<min(y,a): o.append((x,min(y,a)))
            if max(x,b)<y: o.append((max(x,b),y))
        s.v=sorted(set(o))
    def intervals(s): return list(s.v)
    def __contains__(s,x): return any(a<=x<b for a,b in s.v)
    def total(s): return sum(b-a for a,b in s.v)
    def gaps(s,a,b):
        o=[]
        for x,y in s.v:
            if y<=a: continue
            if x>=b: break
            if x>a: o.append((a,x))
            a=max(a,y)
        if a<b: o.append((a,b))
        return o
