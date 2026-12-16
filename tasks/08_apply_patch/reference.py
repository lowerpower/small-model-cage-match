import re
def apply_patch(original,patch):
    end=original.endswith("\n"); L=original.split("\n")
    if L[-1]=="": L.pop()
    old=[(x,True) for x in L]
    if old and not end: old[-1]=(old[-1][0],False)
    P=patch.split("\n")
    if P[-1]=="": P.pop()
    out=[]; pos=0; i=0; any_=False
    while i<len(P):
        m=re.match(r"@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@",P[i])
        if not m:
            if any_: raise ValueError
            i+=1; continue
        any_=True; a=int(m[1]); b=int(m[2] or 1) if m[2] is None or m[2]!="0" else 0; d=1 if m[4] is None else int(m[4])
        s=a if b==0 else a-1; i+=1; o=[]; n=[]
        if s<pos or s>len(old): raise ValueError
        while i<len(P) and (len(o)<b or len(n)<d or P[i].startswith("\\")):
            c=P[i][:1] or " "; t=P[i][1:]; i+=1
            nl=True
            if i<len(P) and P[i].startswith("\\"): nl=False; i+=1
            if c not in " +-": raise ValueError
            if c in " -": o.append((t,nl))
            if c in " +": n.append((t,nl))
        if len(o)!=b or len(n)!=d or old[s:s+b]!=o: raise ValueError
        out+=old[pos:s]+n; pos=s+b
    out+=old[pos:]
    return "".join(x+("\n" if nl else "") for x,nl in out)
