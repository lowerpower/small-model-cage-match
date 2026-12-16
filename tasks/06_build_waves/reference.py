import heapq
class CycleError(ValueError):
    def __init__(s,c): super().__init__("cycle"); s.cycle=c
def build_waves(deps,limit=None):
    if limit is not None and limit<1: raise ValueError
    d={k:set(v) for k,v in deps.items()}
    for v in list(d.values()):
        for x in v: d.setdefault(x,set())
    rev={k:[] for k in d}; n={k:len(v) for k,v in d.items()}
    for k,v in d.items():
        for x in v: rev[x].append(k)
    h=sorted(k for k in d if not n[k]); out=[]; done=set()
    while h:
        w=[heapq.heappop(h) for _ in range(min(len(h),limit or len(h)))]
        out.append(w); done|=set(w)
        for x in w:
            for y in rev[x]:
                n[y]-=1
                if not n[y]: heapq.heappush(h,y)
    if len(done)<len(d):
        x=next(k for k in d if k not in done); seen={}; path=[]
        while x not in seen:
            seen[x]=len(path); path.append(x); x=next(y for y in d[x] if y not in done)
        raise CycleError(path[seen[x]:]+[x])
    return out
