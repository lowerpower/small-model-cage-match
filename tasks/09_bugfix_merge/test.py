import itertools
M=merge_sorted
assert list(M([[1,4],[2,3],[]]))==[1,2,3,4] and list(M([]))==[]
a=[{"k":1,"s":"a"},{"k":2,"s":"a"}]; b=[{"k":1,"s":"b"},{"k":2,"s":"b"}]; 
assert [(d["k"],d["s"]) for d in M([a,b],key=lambda d:d["k"])]==[(1,"a"),(1,"b"),(2,"a"),(2,"b")]
aa=[{"k":1,"s":"a1"},{"k":1,"s":"a2"}]; assert [d["s"] for d in M([aa,b],key=lambda d:d["k"])]==["a1","a2","b","b"]
assert list(M([[None,1],[0,2]],key=lambda x:-1 if x is None else x))==[None,0,1,2]
assert list(itertools.islice(M([itertools.count(0,2),itertools.count(1,2)]),5))==[0,1,2,3,4]
assert list(dedupe([1,1,2,1,3,1],2))==[1,2,3,1] and list(dedupe([1,1,1],0))==[1,1,1]
assert list(dedupe([1,2,2,2,1,3,1],2))==[1,2,3,1] and list(dedupe([[1],[1]],1))==[[1]]
B=lambda *a:list(batched(*a))
assert B([],2,10)==[] and B(["a","b","c"],2,10)==[["a","b"],["c"]]
assert B(["aaa","bbb","cc"],9,6)==[["aaa","bbb"],["cc"]] and B(["aaa","bbb","cc","d","ee"],9,5)==[["aaa"],["bbb","cc"],["d","ee"]]
assert B(["x"*20,"a","y"*20,"b"],9,5)==[["x"*20],["a"],["y"*20],["b"]]
assert B(["a"]*7,3,100)==[["a"]*3,["a"]*3,["a"]]
