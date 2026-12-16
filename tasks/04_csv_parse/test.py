import re, inspect
def bad(t):
    try: parse_csv(t)
    except ValueError: return True
    return False
P=parse_csv
assert P("")==[] and P("a,b\n")==[["a","b"]] and P("a,b")==[["a","b"]]
assert P("a,b\r\nc,d\re,f\n")==[["a","b"],["c","d"],["e","f"]]
assert P("a\n\nb")==[["a"],[""],["b"]]
assert P("\n")==[[""]] and P(",")==[["",""]] and P("a,\n")==[["a",""]]
assert P('"x,""y""\r\nz",2')==[['x,"y"\r\nz',"2"]]
assert P('""')==[[""]] and P('"",""\n')==[["",""]]
assert P(' a , b ')==[[" a "," b "]] and P("a;b,c",";")==[["a","b,c"]]
assert P('a,"b"')==[["a","b"]] and P('"a"\r\n"b"')==[["a"],["b"]]
assert bad('a"b') and bad('"a"b') and bad('"abc') and bad('"a" ,b') and bad(' "a"')
assert bad('a,"')
