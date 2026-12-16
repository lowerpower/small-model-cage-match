import heapq
from collections import deque
def merge_sorted(streams,key=lambda x:x):
    h=[]
    for i,s in enumerate(streams):
        it=iter(s)
        for x in it: h.append((key(x),i,x,it)); break
    heapq.heapify(h)
    while h:
        k,i,x,it=heapq.heappop(h); yield x
        for y in it: heapq.heappush(h,(key(y),i,y,it)); break
def dedupe(items,window):
    r=deque(maxlen=window)
    for x in items:
        if x in r: continue
        r.append(x); yield x
def batched(items,size,max_bytes,size_of=len):
    b=[]; t=0
    for x in items:
        n=size_of(x)
        if b and (len(b)>=size or t+n>max_bytes): yield b; b=[]; t=0
        b.append(x); t+=n
    if b: yield b
