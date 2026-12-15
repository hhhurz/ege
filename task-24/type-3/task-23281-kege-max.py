with open(r'../files/24_23281.txt') as file:
    data = file.readline()

ans = cnt = l = 0
for r in range(len(data)):
    if data[r] == "Y":
        cnt += 1
    while cnt == 81:
        if data[l] == "Y":
            cnt -= 1
    l += 1
    if cnt == 80 and data[l:r].count("2025"):