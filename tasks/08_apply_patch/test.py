import difflib, random
A=apply_patch
def bad(o,p):
    try: A(o,p)
    except ValueError: return True
    return False
o="a\nb\nc\nd\n"
assert A(o,"--- x\n+++ y\n@@ -2,2 +2,2 @@ ctx\n b\n-c\n+C\n")=="a\nb\nC\nd\n"
assert A(o,"")==o and A(o,"@@ -0,0 +1 @@\n+top\n")=="top\na\nb\nc\nd\n"
assert A(o,"@@ -2,0 +3,2 @@\n+x\n+y\n")=="a\nb\nx\ny\nc\nd\n"
assert A(o,"@@ -1 +0,0 @@\n-a\n@@ -4 +3,2 @@\n d\n+e\n")=="b\nc\nd\ne\n"
assert A("a\nb","@@ -1,2 +1,2 @@\n a\n-b\n\\ No newline at end of file\n+c\n")=="a\nc\n"
assert A("a\nb\n","@@ -1,2 +1,2 @@\n a\n-b\n+c\n\\ No newline at end of file\n")=="a\nc"
assert A("a\nb\nc","@@ -1 +1 @@\n-a\n+A\n")=="A\nb\nc"
assert A("","@@ -0,0 +1,2 @@\n+x\n+y\n")=="x\ny\n"
assert A("a\n\nb\n","@@ -1,3 +1,3 @@\n a\n\n-b\n+B\n")=="a\n\nB\n"
assert A("a\n--- q\n","@@ -2 +2 @@\n---- q\n+++ z\n")=="a\n++ z\n"
assert bad(o,"@@ -2 +2 @@\n-X\n+Y\n") and bad(o,"@@ -2,2 +2 @@\n-b\n+Y\n") and bad(o,"@@ -5 +5 @@\n-e\n+f\n")
assert bad(o,"@@ -3 +3 @@\n-c\n+C\n@@ -1 +1 @@\n-a\n+A\n")
for seed in range(80):
    r=random.Random(seed); x=[r.choice("abcdef") for _ in range(r.randint(0,25))]; y=list(x)
    for _ in range(r.randint(0,6)):
        if y and r.random()<.5: del y[r.randrange(len(y))]
        else: y.insert(r.randint(0,len(y)),r.choice("uvwxyz"))
    X=[l+"\n" for l in x]; Y=[l+"\n" for l in y]
    p="".join(difflib.unified_diff(X,Y,"a","b",n=r.randint(0,3)))
    assert A("".join(X),p)=="".join(Y),seed
