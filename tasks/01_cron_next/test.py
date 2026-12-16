from datetime import datetime as D
def bad(f):
    try: f()
    except ValueError: return True
    return False
assert next_run("* * * * *", D(2026,1,1,0,0,30)) == D(2026,1,1,0,1)
assert next_run("0 0 * * *", D(2026,1,1,0,0)) == D(2026,1,2)
assert next_run("*/15 9-17 * * 1-5", D(2026,12,18,17,45)) == D(2026,12,21,9,0)
assert next_run("0 12 13 * 5", D(2026,12,13,12,0)) == D(2026,12,18,12,0)
assert next_run("0 12 13 * 5", D(2026,12,12,0,0)) == D(2026,12,13,12,0)
assert next_run("30 6 * * 7", D(2026,12,15)) == D(2026,12,20,6,30)
assert next_run("30 6 * * 0", D(2026,12,15)) == D(2026,12,20,6,30)
assert next_run("0 0 29 2 *", D(2026,1,1)) == D(2028,2,29)
assert next_run("5,10-20/5,50 3 1 1,7 *", D(2026,1,1,3,10)) == D(2026,1,1,3,15)
assert next_run("5,10-20/5,50 3 1 1,7 *", D(2026,1,1,3,50)) == D(2026,7,1,3,5)
assert next_run("0 0 * * 5-7", D(2026,12,19,0,0)) == D(2026,12,20)
assert next_run("59 23 31 12 *", D(2026,12,31,23,59)) == D(2027,12,31,23,59)
assert bad(lambda: next_run("0 0 30 2 *", D(2026,1,1)))
assert bad(lambda: next_run("60 0 * * *", D(2026,1,1)))
assert bad(lambda: next_run("0 0 * *", D(2026,1,1)))
assert bad(lambda: next_run("0 0 0 * *", D(2026,1,1)))
