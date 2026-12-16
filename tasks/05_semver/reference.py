def _p(v):
    c,_,pre=v.partition("-"); t=tuple(map(int,c.split(".")))
    k=tuple((0,int(x),"") if x.isdigit() else (1,0,x) for x in pre.split(".")) if _ else None
    return t,k
def _k(v): t,k=v; return (t,(1,) if k is None else (0,k))
def satisfies(version,range_):
    v=_p(version); kv=_k(v)
    for s in range_.split("||"):
        ok=True; pre=v[1] is None
        for c in s.split():
            for op in (">=","<=",">","<","=","^","~",""):
                if c.startswith(op): break
            w=_p(c[len(op):]); kw=_k(w); a,b,d=w[0]
            if w[1] is not None and w[0]==v[0]: pre=True
            if op in("^","~"):
                if op=="~": u=(a,b+1,0)
                else: u=(a+1,0,0) if a else (0,b+1,0) if b else (0,0,d+1)
                ok&=kv>=kw and kv<_k((u,None))
            else: ok&={">=":kv>=kw,"<=":kv<=kw,">":kv>kw,"<":kv<kw,"=":kv==kw,"":kv==kw}[op]
        if ok and pre: return True
    return False
