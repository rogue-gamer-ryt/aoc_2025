inp = """
L68
L30
R48
L5
R60
L55
L1
L99
R14
L82
"""
with open('input', 'r') as f:
    inp = f.read()

cur = 50
res = 0
res2 = 0
for op in inp.splitlines():

    if len(op) < 2:
        continue
    d = op[0]
    num = int(op[1:])

    for _ in range(num):
        
        if d == "L": 
            cur = (cur - 1 + 100) % 100
        else:
            cur = (cur + 1) % 100

        if cur == 0:
            res2 += 1

    if cur == 0:
        res += 1

    
print(res)
print(res2)