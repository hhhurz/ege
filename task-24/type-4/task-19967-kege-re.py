from re import finditer
from string import printable as alph


with open(r"../files/24_19967.txt") as file:
    data = file.readline().lower()


num1 = fr"([1-9]\d*|0)"
pattern = rf"(AFD({num1})[*+])+ {num1}"

matches = [match.group() for match in finditer(pattern, data)]

print(len(max(matches, key = len)))

