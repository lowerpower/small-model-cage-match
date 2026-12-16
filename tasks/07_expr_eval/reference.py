import re, math
def evaluate(expr,variables=None):
    V=variables or {}; T=[]; i=0
    rx=re.compile(r"\s*(?:((?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?)|([A-Za-z_]\w*)|([-+*/%^(),]))")
    expr=expr.rstrip()
    while i<len(expr):
        m=rx.match(expr,i)
        if not m: raise ValueError
        T.append(("n",float(m[1])) if m[1] else ("i",m[2]) if m[2] else ("o",m[3])); i=m.end()
    T.append(("e",None)); p=[0]
    def pk(): return T[p[0]]
    def nx(): p[0]+=1; return T[p[0]-1]
    def is_(c): return pk()[0]=="o" and pk()[1] in c
    def need(c):
        if not is_(c): raise ValueError
        nx()
    def add():
        v=mul()
        while is_("+-"): v=v+mul() if nx()[1]=="+" else v-mul()
        return v
    def mul():
        v=un()
        while is_("*/%"):
            o=nx()[1]; w=un(); v=v*w if o=="*" else v/w if o=="/" else v%w
        return v
    def un():
        if is_("+-"): return un() if nx()[1]=="+" else -un()
        return pw()
    def pw():
        b=at()
        if is_("^"): nx(); return b**un()
        return b
    def at():
        k,v=nx()
        if k=="n": return v
        if k=="o" and v=="(": r=add(); need(")"); return r
        if k!="i": raise ValueError
        if not is_("("):
            if v not in V: raise ValueError
            return V[v]
        nx(); a=[]
        if not is_(")"):
            a.append(add())
            while is_(","): nx(); a.append(add())
        need(")")
        if v in("min","max") and a: return (min if v=="min" else max)(a)
        if v in("sqrt","abs") and len(a)==1: return math.sqrt(a[0]) if v=="sqrt" else abs(a[0])
        raise ValueError
    r=add()
    if pk()[0]!="e": raise ValueError
    return r
