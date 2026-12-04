from itertools import *

ans = 0
for val in set(permutations("ВОРОТА")):
    val = "".join(val)
    if "АО" not in val and "ОА" not in val and "ОО" not in val:
        ans +=1
print(ans)


