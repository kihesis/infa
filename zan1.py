from itertools import*
t='13 17 24 25 27 31 36 37 42 45 46 47 52 54 56 63 64 65 67 71 72 73 74 76'
g='аб ба бе еб аг га бг гб вг гв гд дг де ед ав ва бд дб еж же вд дв дж жд'
for p in permutations('абвгдеж'):
    vt=t
    for i in range(1, 8):
        vt=vt.replace(str(i),p[i-1])
        if set(vt.split()) == set(g.split()):
            print('1 2 3 4 5 6 7')
            print(*p)
