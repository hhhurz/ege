from itertools import *

ans = 0
for val in set(permutations("ПРОБНИК",r=7)):
    val = "".join(val)
    if val[0] in "ПРБНК" and val[-1] in "ПРБНК" and "ОИ" not in val and "ИО" not in val:
        ans += 1
print(ans)