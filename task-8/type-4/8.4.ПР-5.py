from itertools import *
from string import printable as alph
ans = 0
for val in set(permutations(alph[:10],r=6)):
    val = "".join(val)
    if int(val) % 4 == 0 and val[0] != "0":
        for i in alph[:10:2]:
           val = val.replace(i,"*")
        if "**" not in val:
            ans += 1
print(ans)