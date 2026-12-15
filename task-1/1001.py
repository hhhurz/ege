from itertools import permutations

graphs = "АБ БГ ГЕ ЕЗ ЗД ДВ ВА БВ ГД ЕЗ".split()
matrix = '67 567 456 35 234 123 12'.split()

for line in permutations("АБВГДЗЕ"):
    if all(str(line.index(i) + 1) in matrix[line.index(j)] for i, j in graphs):
        print(*line)
