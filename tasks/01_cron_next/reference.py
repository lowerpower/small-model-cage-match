from datetime import datetime, timedelta
def _f(s,lo,hi):
    out=set()
    for part in s.split(","):
        body,_,st=part.partition("/")
        step=int(st) if _ else 1
        if step<1: raise ValueError
        if body=="*": a,b=lo,hi
        elif "-" in body: a,b=map(int,body.split("-"))
        else:
            a=int(body); b=a
        if a<lo or b>hi or a>b: raise ValueError
        out|=set(range(a,b+1,step))
    return out
def next_run(expr,after):
    f=expr.split()
    if len(f)!=5: raise ValueError
    mi,h,dm,mo,dw=[_f(x,l,u) for x,(l,u) in zip(f,[(0,59),(0,23),(1,31),(1,12),(0,7)])]
    dw={x%7 for x in dw}; rd=f[2]!="*"; rw=f[4]!="*"
    t=after.replace(second=0,microsecond=0)+timedelta(minutes=1)
    end=after.replace(second=0,microsecond=0)+timedelta(days=5*366)
    while t<=end:
        d=t.day in dm; w=(t.isoweekday()%7) in dw
        ok=t.month in mo and ((d or w) if rd and rw else d if rd else w if rw else True)
        if not ok: t=t.replace(hour=0,minute=0)+timedelta(days=1); continue
        if t.hour not in h: t=t.replace(minute=0)+timedelta(hours=1); continue
        if t.minute not in mi: t+=timedelta(minutes=1); continue
        return t
    raise ValueError
