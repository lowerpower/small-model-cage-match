import math
E=evaluate
def eq(a,b): assert abs(a-b)<1e-9,(a,b)
def bad(t,v=None):
    try: E(t,v)
    except ValueError: return True
    return False
eq(E("1+2*3"),7); eq(E("(1+2)*3"),9); eq(E("-2^2"),-4); eq(E("2^-1"),.5); eq(E("2^3^2"),512)
eq(E("10-4-3"),3); eq(E("100/10/5"),2); eq(E("-7%3"),2); eq(E("2*-3"),-6); eq(E("--3"),3); eq(E("2^-2^2"),2**-4)
eq(E(" 1e3 + .5 "),1000.5); eq(E("2.5E-3"),.0025); eq(E("min(3, 1+1, 5)"),2); eq(E("max(4)"),4)
eq(E("sqrt(abs(-16))+x_1*2",{"x_1":3}),10); eq(E("-(2+3)^2"),-25); eq(E("2--3"),5); eq(E("min",{"min":8}),8)
eq(E("3*-2^2"),-12); eq(E("8/4*2"),4); eq(E("7%4%2"),1)
for t in ["","1+","(1","1)","1 2","foo","foo(1)","sqrt()","sqrt(1,2)","min()","1..2","2 $ 3","*3","min(1,)",",","()","3x"]: assert bad(t),t
for t in ["1/0","5%0","1/(2-2)"]:
    try: E(t); raise SystemExit("no error")
    except ZeroDivisionError: pass
