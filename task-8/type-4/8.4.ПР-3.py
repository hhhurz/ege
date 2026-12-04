from itertools import *

ans = 0
for val in set(permutations("ЗАПИСЬ")):
    val = "".join(val)
    if val[0] != "Ь":
        for i in "АИ":
            val = val.replace(i,"*")
        if "*Ь" not in val:
            ans += 1
print(ans)