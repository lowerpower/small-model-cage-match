from collections import OrderedDict
class TTLCache:
    def __init__(s,capacity,ttl,clock):
        if capacity<1: raise ValueError
        s.c=capacity; s.t=ttl; s.k=clock; s.d=OrderedDict()
    def _live(s,k): return k in s.d and s.k()<s.d[k][1]
    def get(s,k,default=None):
        if not s._live(k): s.d.pop(k,None); return default
        s.d.move_to_end(k); return s.d[k][0]
    def put(s,k,v,ttl=None):
        now=s.k()
        if k not in s.d and len(s.d)>=s.c:
            for x in [x for x,(_,e) in s.d.items() if now>=e]: del s.d[x]
            if len(s.d)>=s.c: s.d.popitem(last=False)
        s.d[k]=(v,now+(s.t if ttl is None else ttl)); s.d.move_to_end(k)
    def __len__(s): n=s.k(); return sum(n<e for _,e in s.d.values())
    def __contains__(s,k): return s._live(k)
    def delete(s,k): l=s._live(k); s.d.pop(k,None); return l
