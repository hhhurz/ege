# Формирует все возможные комбинации с повторениями


from itertools import *

for val in product("ФОКУС", repeat = 5):
    val = " ".join(val)


for pos,val in enumerate(product("ФОКУС", repeat = 5)):
    val = "".join(val)


# Варианты проверки, что символы в строке уникальные

eval(' and '.join(map(str, [val.count(i) == 1 for i in 'ПОБЕДА']))) or \
                sum(val.count(i) == 1 for i in 'ПОБЕДА') == 6 or \
                all(val.count(i) == 1 for i in 'ПОБЕДА') or \
                len(set(val)) == len(val)

# Буквы в алфавитном пордке
alph = sorted("АЛВОР")
# Буквы в алфавитном порядке наоборот
alph = sorted("АЛВОР", reverse = True)

# Формирует все возможные перестановки
for val in set(permutations("123")):
    val = "".join(val)
