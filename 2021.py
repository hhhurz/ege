from itertools import product,permutations

def f(x,y,z,w):
    return (x<=(z == w)) or not(y<= w)

for x1,x2,x3,x4,x5,x6,x7 in product([0,1], repeat = 7):
    table = [(x1,1,x2,x3),
             (0,x4,0,x5),
             (x6,0,0, x7)]
    if len(set(table)) == len(table):
        for p in permutations("xyzw"):
            if [f(**dict(zip(p,t))) for t in table] == [0,0,0]:
                print(*p,sep = "")