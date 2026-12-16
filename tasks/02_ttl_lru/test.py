class C:
    t=0.0
    def __call__(self): return self.t
c=C(); k=TTLCache(2,10,c)
k.put("a",1); k.put("b",2); assert k.get("a")==1
k.put("c",3); assert "b" not in k and k.get("a")==1 and k.get("c")==3
c.t=10; assert k.get("a") is None and len(k)==0 and k.get("a","x")=="x"
c=C(); k=TTLCache(2,10,c)
k.put("a",1,ttl=100); k.put("b",2,ttl=5); k.get("b"); c.t=5
k.put("c",3); assert k.get("a")==1 and k.get("c")==3 and len(k)==2
c=C(); k=TTLCache(2,10,c); k.put("a",1); k.put("b",2)
assert "a" in k; k.put("c",3); assert "a" not in k and "b" in k
c=C(); k=TTLCache(2,10,c); k.put("a",1); k.put("b",2); k.put("a",9); k.put("c",3)
assert k.get("a")==9 and k.get("b") is None
c=C(); k=TTLCache(1,10,c); k.put("a",None); assert "a" in k and k.get("a","d") is None
assert k.delete("a") is True and k.delete("a") is False
k.put("z",1); c.t=9; assert k.get("z")==1; c.t=10; assert k.get("z") is None and k.delete("z") is False
k.put("q",1,ttl=0); assert "q" not in k
try: TTLCache(0,1,c); raise SystemExit("no error")
except ValueError: pass
