from itertools import *

ans = 0
for val in set(permutations("АМФИБРАХИЙ")):
    val = "".join(val)
    if val[len(val) // 2 - 1: len(val) // 2 + 1] in "БР":
        ans += 1
print(ans)