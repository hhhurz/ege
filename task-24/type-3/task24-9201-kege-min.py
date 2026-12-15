with open(r"../files/9201.txt") as file:
    data = file.readline()

#2AB -> 1
# 3AB -> 2 -> -1
# data = "******abc***abc**abc"
# data = "******   ***   ** "
ans = 10 ** 10
data = data.split("ABC")
for i in range(len(data)-108-1):
    line = "ABC" + "ABC".join(data[i:i+109]) + "ABC"
    next_line = data[i+109]
    j, len_next_line = 0 , len(next_line)
    while j < len_next_line and next_line[j] == "C":
        j += 1
    len_line = len(line) + (j if j else 1) + (1 if j == len_next_line else 0)
    ans = min(ans, len_line)
print(ans)



