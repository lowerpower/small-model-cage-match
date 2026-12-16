B=build_waves
assert B({})==[] and B({"a":[]})==[["a"]]
assert B({"app":["lib","util"],"lib":["core"],"util":["core","core"]})==[["core"],["lib","util"],["app"]]
assert B({"z":["a"],"b":[],"c":[],"d":[]},limit=2)==[["a","b"],["c","d"],["z"]]
assert B({"b":["a"],"y":[],"x":[]},limit=1)==[["a"],["b"],["x"],["y"]]
def cyc(d):
    try: B(d)
    except CycleError as e: c=e.cycle
    else: raise SystemExit("no cycle raised")
    assert isinstance(CycleError("x") if False else ValueError(), ValueError) and issubclass(CycleError, ValueError)
    assert len(c)>=2 and c[0]==c[-1] and len(set(c[:-1]))==len(c)-1
    assert all(c[i+1] in d.get(c[i],[]) for i in range(len(c)-1))
    return c
assert cyc({"a":["a"]})==["a","a"]
cyc({"a":["b"],"b":["c"],"c":["a"]}); cyc({"s":["a"],"a":["b"],"b":["a","x"],"t":["s"]})
cyc({"r":["q"],"q":["m","n"],"n":["q"],"m":[]})
try: B({"a":[]},limit=0); raise SystemExit("no error")
except CycleError: raise SystemExit("wrong error")
except ValueError: pass
big={f"n{i:05d}":[f"n{i-1:05d}"] if i else [] for i in range(5000)}
assert len(B(big))==5000
