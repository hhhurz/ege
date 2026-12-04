from itertools import *

ans = 0
for val in set(permutations("РОСОМАХА", r = 8)):
    val = "".join(val)
    if "ОА" not in val and "АО" not in val and "ОО" not in val and "АА" not in val:
        for i in "РСМХ":
            val = val.replace(i,"*")
        if "**" not in val:
            ans += 1
print(ans)
