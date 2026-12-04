from string import printable as alph

with open(r"../files/24_23206.txt") as file:
    data = file.readline()


for i in alph[:10:2]:
    data = data.replace(i, " *")

data = data.split()

ans = 0
for line in data:
    if line[0] != "*": continue
    len_line = len(line)
    cnt_S = line.count("S")

    if line.count("S") == 35:
        ans = max(ans, len(line))
    elif len_line > ans and cnt_S > 35:
        while cnt_S > 35:
            if line[-1] == 'S':
                cnt_S -= 1
                len_line -= 1
                line = line[:-1]
            ans = max(ans,len_line)
print(ans)

