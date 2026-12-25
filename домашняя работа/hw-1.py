# from string import printable as alph
# def convert(num,sys):
#         res = ""
#         while num:
#                 res += alph[num % sys]
#                 num //= sys
#         return res[::-1] if res else "0"
#
#
#
#
# ans = []
# for n in range(1,100000):
#         n1 = convert(n,3)
#
#         if n % 3 == 0:
#                 r =  n1 + n1[-2:]
#         else:
#                 sum1 = (n1.count("1") + n1.count("2") * 2) * 2
#
#                 sum1 = convert(sum1,3)
#
#                 r = n1 + sum1
#
#         r = int(r,3)
#         if r % 2 != 0 and r > 520:
#                 ans.append(r)
# print(min(ans))

# num = 2 * 2187 ** 567 + 729 ** 566 - 2 * 243 ** 565 + 81 ** 564 - 2 * 27 ** 563 - 6561
# cnt = 0
# while num:
#         num = int(num) % 27
#         int(num) // 27
# print(num)

# from turtle import *
#
# tracer(0)
# lt(90)
# m = 10
# for i in range(2):
#     fd(3* m)
#     rt(90)
#     fd( 20 * m)
#     rt(90)
# up()
# bk(8 * m)
# rt(90)
# fd(9 * m)
# lt(90)
# down()
# for i in range(2):
#     fd(16 * m)
#     rt(90)
#     fd( 8 * m)
#     rt(90)
#
# for x in range(9,18):
#     for y in range(0,4):
#         teleport( x * m, y * m)
#         dot(3,"red")
#
# print((4 * 21)  + (17 * 9) - ( 9*4 ))
#
#
# update()
# done()



# from string import printable as alph
# def convert(num,sys):
#     res = ""
#     while num:
#         res += alph[num % sys]
#         num //= sys
#     return res[::-1] if res else "0"
# ans = []
# for n in range(1,10000):
#     r = convert(n,3)
#     if n % 3 == 0:
#         r = r + r[-2:]
#     else:
#         sum1 = (r.count("1") + r.count("2") * 2) *3
#         r = r + convert(sum1,3)
#     if int(r,3) % 2 != 0 and int(r,3) > 208 :
#         ans.append(int(r,3))
# print(min(ans))

# ans = []
# for n in range(1,10000):
#     r = f"{n:b}"
#     if n % 3 == 0:
#         r = r + r[-3:]
#         r = int(r,2)
#     else:
#         sum1 = f"{(n % 3) * 3:b}"
#         r = r + sum1
#         r = int(r,2)
#     ans.append([abs(130-r),n])
# print(min(ans, key = lambda x: (x[0], -x[1])))




# num = 3 * 3125 ** 8 + 2 * 625 ** 7 - 4 * 625 ** 6 + 3 * 125 ** 5 - 2 * 25 ** 4 -2025
# cnt = 0
# while num:
#     if num % 25 == 0:
#         cnt += 1
#     num //= 25
# print(cnt)
# from string import printable as alph
# ans = []
# for x in alph[:22]:
#     num1 = int(f"27{x}98876",22)
#     num2 = int(f"26{x}51",22)
#     num3 = int(f"711{x}5",22)
#     num = num1 + num2 + num3
#     if num % 21 == 0:
#         ans.append(num // 21)
# print(min(ans))

# ans = []
# for n in range(1,100000):
#     r = f"{n:b}"
#     if n % 2 == 0:
#         r = r + "0"
#     else:
#         r = r + "1"
#     if r.count("1") % 3 == 0:
#         r = r[2:]
#         r = "11" + r
#     else:
#         r = r[2:]
#         r = "10" + r
#     if int(r,2) >= 26:
#         ans.append(int(n))
# print(min(ans))
# ans = []
# for n in range(1,100000):
#     r = f"{n:o}"
#     if (r.count("0") + r.count("2") +r.count("4") +  r.count("6") ) % 2 != 0:
#         r = r[-3:] + "46"
#     else:
#        r1 = f"{ (n % 8) * 5:o}"
#        r = r1 + r
#     if int(r,8) == n :
#         print(n)
#         break
#
#
#
#
# num  = 5 ** 2022 - 2 * 5 ** 1010 + 25 ** 850 + 2500
# cnt = 0
# while num:
#     if num % 5 == 4:
#         cnt += 1
#     num //= 5
# print(cnt)



# from itertools import product
#
# alph = sorted("АКЛМНЯ")
# ans = []
#
# for pos, val in enumerate(product(alph , repeat = 5), start=1):
#     val = "".join(val)
#     if val[:2] == "КМ":
#         ans.append(pos)
# print(min(ans))




# from itertools import product
#
# alph = sorted("ПОБЕДА")
# ans = []
#
# for pos,val in enumerate(product(alph, repeat = 6),start = 1):
#     val = "".join(val)
#     if val[0] == "О" and val.count("П") == 1 and val.count("О") == 1 and val.count("Б") == 1 and val.count("Е") ==1 and val.count("Д") == 1 and val.count("А") == 1:
#         if pos % 2 == 0:
#             ans.append(pos)
# print(max(ans))

#
# from itertools import product
#
# alph = sorted("ЯНВАРЬ")
# ans = []
#
# for pos, val in enumerate(product(alph , repeat = 5), start = 1):
#     val = "".join(val)
#     if val[0] != "Я" and val.count("Ь") <= 1 and "ЯЯ" not in val:
#                 ans.append(pos)
#
# print(max(ans))

# from turtle import *
#
#
# tracer(0)
# screensize(100000,10000)
# m = 10
# lt(90)
# for i in range(3):
#     fd(27 * m)
#     rt(90)
#     fd(12 * m)
#     rt (90)
# up()
# fd(4 * m )
# rt(90)
# fd(6 * m)
# lt(90)
# down()
# for i in range(4):
#     fd(83 * m )
#     rt(90)
#     fd(77 * m)
#     rt(90)
#
# for x in range(0,7):
#     for y in range(0,24):
#         teleport(x*m,y*m)
#         dot(3,"red")
#
# print((28*13)+(84*78)-(7*24))
#
#
#
#
# update()
# done()

# for n in range(1,10000):
#     r = f"{n:b}"
#     if r.count("1")% 2== 0:
#         r = r + "0"
#         r = r[2:]
#         r = "10" + r
#     else:
#         r = r + "1"
#         r = r[2:]
#         r = "11" + r
#     if int(r,2) <= 19:
#         print(n)

# from string import printable as alph
# def convert(num,sys):
#     res =""
#     while num:
#         res += alph[num%sys]
#         num //= sys
#     return res[::-1] if res else "0"
#
# for n in range(1,10000):
#     r = convert(n,3)
#     if n % 3 == 0:
#         r = "1" + r + "02"
#     else:
#         sum1 = convert((n%3) * 5,3)
#         r = r + sum1
#     if int(r,3) >= 177:
#         print(n)
#         break


# num = 3 * 3125 ** 8 + 2 * 625 ** 7 - 4 * 625 ** 6 +3 * 125 ** 5 - 2 * 25 ** 4 - 2025
# cnt = 0
# while num:
#     if num % 25 == 0:
#         cnt += 1
#     num //= 25
# print(cnt)



# from string import printable as alph
#
# for x in alph[:22]:
#     num1 = int(f"12313{x}57",22)
#     num2 = int(f"1{x}34561",22)
#     num = num1 + num2
#     if num % 21 == 0:
#         print(int(num//21))




#
# from itertools import permutations
# ans = 0
# for val in set(permutations("КИДАЛА", r =5)):
#     val = "".join(val)
#     if "АА" not in val:
#         ans += 1
# print(ans)
#
# from itertools import product
# from string import printable as alph
# ans = 0
# for val in product(alph[:12], repeat = 7):
#     val = "".join(val)
#     if val.count("b") == 2 and val[0] != "0":
#         for i in alph[:12:2]:
#             val = val.replace(i,"*")
#         for i in alph[1:12:2]:
#             val = val.replace(i,"!")
#         if "**" not in val and "!!" not in val:
#             ans += 1
# print(ans)

# ans = 0
# from itertools import permutations
#
# for val in set(permutations("ПАРИЖАНКА")):
#     val = "".join(val)
#     for i in "АИ":
#         val = val.replace(i,"*")
#     if val.count("**") == 1 and "***" not in val:
#         ans += 1
# print(ans)
#
# from itertools import product
#
# alph = sorted("БМЮРН")
#
# for pos, val in enumerate(product(alph,repeat = 6), start = 1):
#     val = "".join(val)
#     if pos % 2 == 1:
#         if val[0] != "М" and "Ю" not in val and val.count("Р") >= 2:
#             print(pos)

#
# from itertools import permutations
#
# ans = 0
# for val in set(permutations("СОРТИРОВКА")):
#     val = "".join(val)
#     for i in "СРТКВ":
#         val = val.replace(i,"*")
#     for i in "ОИА":
#         val = val.replace(i,"!")
#     if "!!!" not in val and "***" not in val:
#         ans += 1
# print(ans)
#
# from itertools import product
# ans = 0
# for val in product("01",repeat = 16):
#     val = "".join(val)
#     if val.count("1") % 3 == 0 and val[0] != "0":
#         ans += 1
# print(ans)

# from itertools import product
#
# alph = sorted("АПРЕЛЬ")
#
# for pos, val in enumerate(product(alph, repeat = 6), start = 1):
#     val = "".join(val)
#     if pos % 2 == 1:
#          if val[0] not in "АЛ" and val.count("П") >= 2:
#              print(pos)


# from itertools import product
# from string import printable as alph
# ans = 0
# for val in product(alph[:7],repeat = 5):
#     val = "".join(val)
#     if val[0] != "0" and val.count("0") == 1 and val.count("1") <= 2:
#         ans += 1
# print(ans)

# from itertools import product
# from string import printable as alph
# ans = 0
# for val in product(alph[:7],repeat = 6):
#     val = "".join(val)
#     if val[0] != "0" and val.count("6") == 1:
#         for i in alph[:7:2]:
#             val = val.replace(i, "*")
#         for i in alph[1:7:2]:
#             val = val.replace(i,"!")
#         if "!!" not in val and "**" not in val:
#             ans += 1
# print(ans)

# from itertools import product
#
# alph = sorted("ЦВЕТОК")
# ans = 0
# for pos, val in enumerate(product(alph,repeat = 6), start = 1):
#     val = "".join(val)
#     if pos % 2 == 1:
#         if "В" not in val and "Е" not in val and "К" not in val and val.count("Т") == 2 and val.count("Ц") == 1:
#            ans += 1
# print(ans)


# from itertools import product
# alph = "ДГИАШЭ"
# ans = 0
# for val in product(alph,repeat = 5):
#     val = "".join(val)
#     if val[0] not in "ИАЭ" and val[-1] not in "ДШГ":
#         ans += 1
# print(ans)


# from itertools import product
# from string import printable as alph
# ans= 0
# for val in product(alph[:7],repeat = 7):
#     val = "".join(val)
#     if val[0] != "0":
#         for i in alph[:7:2]:
#             val = val.replace(i, "*")
#         if val.count("*") == 2:
#             ans += 1
# print(ans)

# for n in range(1,10000):
#     r = f"{n:b}"
#     if n % 2 == 0:
#         r = "10" + r
#     else:
#         r = "1" + r + "01"
#     if int(r,2) >= 190:
#         print(n)
#         break


# num = 2 * 729** 1021 - 2 * 243 ** 1022 + 81 ** 1023 - 2 * 27 ** 1024 - 1025
# cnt = 0
# while num:
#     if num % 3 == 0:
#         cnt += 1
#     num //= 3
# print(cnt)

# from string import printable as alph
#
# for x in alph[:29]:
#     num1 = int(f"923{x}874",29)
#     num2 = int(f"524{x}6152", 29)
#     num = num1 + num2
#     if num % 28 == 0:
#         print(num // 28)


from string import printable as alph

# for x in range(1,27000):
#     num = 3 * 27 ** 9 + 2 * 27 ** 6 - x
#
# from itertools import permutations
#
# graphs = "BH HF FD DC EC AE AH EG GF GC AB".split()
# matrix = "567 348 278 27 168 15 134 235".split()
#
# for line in permutations("BHFDCGEA"):
#     if all(str(line.index(i)+ 1) in matrix[line.index(j)] for i, j in graphs):        print(*line)
#
#  graphs = "DA AC AG CG GE FE HF CB BH HD".split()
#  matrix = "368 34 126 27 67 135 45 17".split()
#
#  for line in permutations("DACEGFHB"):
#      if all(str(line.index(i)+ 1) in matrix[line.index(j)] for i,j in graphs):
#          print(*line)
# from string import printable as alph
# def convert(num, sys):
#     res = ""
#     while num:
#         res += alph[num%sys]
#         num //= sys
#     return res[::-1] if res else "0"
#
# for n in range(1,100000):
#     r = convert(n,3)
#     if n % 3 == 0:
#         r = "1" + r + "02"
#     else:
#         num1 = convert((n % 3) * 4, 3)
#         r = r + num1
#     if int(r,3 ) < 199:
#         print(n)


# from itertools import product
# from string import printable as alph
# ans = 0
# for val in product(alph[:9], repeat = 5):
#     val = "".join(val)
#     if val[0] != "0" and val.count("5") == 1 and "11" not in val and "22" not in val and "33" not in val and "44" not in val and "55" not in val and "66" not in val and "77" not in val and "88" not in val and "99" not in val and "00" not in val :
#         ans += 1
# print(ans)

# from itertools import product
#
# alph = sorted("ПЛАНЕР")
#
# for pos, val in enumerate(product(alph, repeat = 6), start = 1):
#     if pos % 2 == 1:
#         if val.count("П") == 0 and val.count("Р") == 0 and val.count("А") == 2 and val.count("Н") == 1:
#             print(pos)

from string import printable as alph


#
# from itertools import permutations
#
# graphs = "АБ ВЕ ЕК КД ДБ БА ДГ ГК ЕГ БВ".split()
# matrix = "457 346 24 123 167 257 156".split()
#
# for line in permutations("АБВГДЕК"):
#     if all(str(line.index(j)+1) in matrix[line.index(i)] for i,j in graphs):
#         print(*line)


# from itertools import product, permutations
#
# def f(x,y,z,w):
#     return (x or y) and not(y == z) and not w
#
#
# for x1,x2,x3,x4 in product([0,1],repeat = 4):
#     table = [(1,x1,1,x2),
#              (0,1,x3,0),
#              (x4,1,1,0)]
#     if len(set(table)) == len(table):
#         for p in permutations("xyzw"):
#             if [f(**dict(zip(p,t))) for t in table] == [1,1,1]:
#                 print(*p,sep = "")

from math import log2, ceil

n = 62 + 963
for l in range(1,10000):
    i = ceil(log2(n))
    I = ceil(i*n/8)
    if I * 2000 <= 693:
        print(l)










# from string import printable as alph
# from itertools import product
#
# for val in product(alph[:7],repeat = 5):
#     val = "".join(val)
#     if val[0] != "0":
#         if val.count("6") == 1:
#             if [i  + for i in val[::2]]





# from string import printable
# cnt = 0
# num = 1331 ** 650 - 55 * 121 ** 610 + 77 * 11 **510 - 3 * 11 ** 100 - 221
# while num:
#     if num % 11 == 10:
#         cnt += 1
#     num //= 11
# print(cnt)

#
# from string import printable as alph
# for x in alph[:23]:
#     num1 = int(f"761{x}035",23)
#     num2 = int(f"338{x}932",23)
#     num = num1 + num2
#     if num % 22 == 0:
#         print(num//22)


# from itertools import permutations
# graphs = "HD DA AC CB HB HF FE EG GA GC".split()
# matrix = "258 17 56 68 13 347 26 145".split()
#
# for line in permutations("HDACGEFB"):
#     if all(str(line.index(i) + 1) in matrix[line.index(j)] for j,i in graphs):
#         print(*line)

#
# from itertools import permutations
#
# graphs = "EA AH HB BF FG GE EG GD CH CA CF".split()
# matrix = "247 148 467 123 68 358 13 256".split()
#
#
# for line in permutations("AHBFGEDC"):
#     if all(str(line.index(i) + 1) in matrix[line.index(j)] for i,j in graphs):
#         print(*line)

#
# from itertools import product,permutations
# def f(x,y,z,w):
#     return (z <= (not(y <= x)) or w)
#
#
# for x1,x2,x3,x4,x5,x6,x7 in product([0,1],repeat = 7):
#     table = [(x1,1,x2,x3),
#              (x4,x5,0,0),
#              (x6,0,1,x7)]
#     if len(set(table)) == len(table):
#         for p in permutations("xyzw"):
#             if [f(**dict(zip(p,t))) for t in table] == [0,0,0]:
#                 print(*p,sep = "")


# from itertools import product,permutations
#
# def f(x,y,z,w):
#     return ((x == (not y)) <= (not(w <= x)) or not z)
#
# for x1,x2,x3,x4,x5 in product([0,1],repeat = 5):
#     table = [(x1,0,1,0),
#              (0,x2,x3,0),
#              (x4,1,1,x5)]
#     if len(set(table)) == len(table):
#         for p in permutations("xzyw"):
#             if [f(**dict(zip(p,t))) for t in table] == [0,0,0]:
#                 print(*p,sep = "")


# from itertools import product
# from string import printable as alph
# cnt = 0
# for val in product(alph[:14], repeat = 5):
#     val = "".join(val)
#     if val[0] != "0":
#         if val.count("9") == 1:
#             for i in val:
#                 if i > "a" :
#                     val = val.replace(i,"*")
#             if val.count("*") <= 3:
#                 cnt += 1
# print(cnt)


#
# from itertools import product
#
# alph = sorted("АКЦЕНТ")
#
# for pos,val in enumerate(product(alph, repeat = 5), start = 1):
#     val = "".join(val)
#     if pos % 2 == 0:
#         if val[0] not in ["А","Е","К"]:
#             if val.count("Ц") >= 2:
#                 print(pos)
#                 break


# for n in range(1,10000):
#     r = f'{n:b}'
#
#     sum1 = r.count("1")
#     ost = sum1 % 2
#     r = r + str(ost)
#
#     sum2 = r.count("1")
#
#     ost2 = sum2 % 2
#
#     r = r + str(ost2)
#     if int(r,2) > 253:
#         print(n)
#         break

# cnt = 0
# num = 4 ** 2022 - 6 * 4 ** 522 + 5 * 64 ** 510 - 3 * 2 ** 330 - 100
# while num:
#     if num % 8 == 7:
#         cnt += 1
#     num //= 8
# # print(cnt)



# from itertools import permutations
# graphs = "BE EF FA AD DB BE BC EC".split()
# matrix = "36 456 145 236 236 23 124".split()
#
#
# for line in permutations("BEFADC"):
#     if all(str(line.index(i) + 1) in matrix[line.index(j)] for i,j in graphs):
#         print(*line)


# from itertools import product,permutations
#
# def f(x,z,w,y):
#     return (not z and y and x and not w) or (not z and y and not x and not w) or (z and y and x and not w)
#
# for x1,x2,x3,x4,x5,x6,x7 in product([0,1],repeat = 7):
#     table = [(x1,1,x2,x3),
#              (x4,0,1,x5),
#              (0,x6,0,x7)]
#     if len(set(table)) == len(table):
#         for p in permutations("xzyw"):
#             if [f(**dict(zip(p,t))) for t in table] == [1,1,1]:
#                 print(*p,sep ="")

# from itertools import product,permutations
#
# def f(x,z,w,y):
#     return ((x or y) <= z) or (y == w) or z
#
# for x1,x2,x3,x4 in product([0,1], repeat = 4):
#     table = [(0,1,x1,x2),
#              (1,x3,1,0),
#              (x4,1,1,0)]
#     if len(set(table)) == len(table):
#         for p in permutations("xyzw"):
#             if [f(**dict(zip(p,t))) for t in table] == [0,0,0]:
#                 print(*p,sep = "")


# from itertools import product
#
# alph = sorted("СИМВОЛ")
#
# for pos, val in enumerate(product(alph, repeat = 5), start = 1):
#     val = "".join(val)
#     if pos % 2 == 1:
#         if val[0] not in ["О","С"]:
#             if val.count("В") == 1 and val.count("С") <= 1:
#                 print(pos)


# from itertools import product
# from string import printable as alph
# cnt = 0
# for val in product(alph[:12], repeat = 5):
#     val = "".join(val)
#     if val[0] != "0":
#         if val.count("7") == 1:
#             for i in val:
#                 if i > "8":
#                     val = val.replace(i,"*")
#             if val.count("*") <= 3:
#                 cnt += 1
# print(cnt)





#
# from itertools import permutations
#
# graphs = "BA AH HF FE EG GB BC CD DF GC".split()
# matrix= "47 458 67 125 246 35 138 27".split()
#
# for line in permutations("ABHFEGCBD"):
#     if all(str(line.index(i) + 1) in matrix[line.index(j)] for j,i in graphs):
#         print(*line)


# from math import ceil,log2
# l = 257
# for n in range(1,100000):
#     i = ceil(log2(n))
#     I = ceil(i*l/8)
#     if I * 295740 <= 33 * 1024 * 1024:
#         print(n)

# from itertools import permutations,product
#
# def f(x,y,z,w):
#     return ((z <= x)) <= (x == y) or not w
#
# for x1,x2,x3,x4,x5 in product([0,1],repeat = 5):
#     table = [(x1,0,1,0),
#              (0,x2,x3,0),
#              (x4,1,1,x5)]
#     if len(set(table)) == len(table):
#         for p in permutations("xzyw"):
#             if [f(**dict(zip(p,t))) for t in table] == [0,0,0]:
#                 print(*p, sep = "")


# for n in range(1,10000):
#     r = f"{n:b}"
#     if n % 3 == 0:
#         r = r + r[-3:]
#     else:
#         r = r + f'{((n % 3) + 1) * 3:b}'
#     # r = int(r,2)
#     # if n in (12,4):
#     #     print(n,r)
#     if int(r,2) <= 416:
#         print(int(r,2))

# num = 4 * 25 ** 2022 - 2 * 5 ** 2000 + 125 ** 1011 - 3 * 5 ** 100 - 660
# cnt = 0
# while num:
#     if num % 5 == 4:
#         cnt += 1
#     num //= 5
# print(cnt)

# from string import printable as alph
# for x in alph[:15]:
#     num1 = int(f"97968{x}13",15)
#     num2 = int(f"7{x}213",15)
#     num = num1 + num2
#     if num % 14 == 0:
#         print(num // 14)
#         break

from string import printable as alph

# for x in range(1,2401):
#     num = 7 * 9  ** 210  + 6 * 9 ** 110 - x
#     cnt = 0
#     while num:
#         if num % 9 == 0:
#             cnt += 1
#         num //= 9
#     if cnt == 100:
#         print(x)


#
# from turtle import *
#
# tracer(0)
# screensize(10000,10000)
# m = 10
#
# for i in range(2):
#     fd(1 *m)
#     lt(270)
#     fd(16 * m)
#     rt(90)
# up()
# bk(4 *m)
# rt(90)
# fd(10*m)
# lt(90)
# down()
# for i in range(2):
#     fd(17 *m)
#     rt(90)
#     fd(7*m)
#     rt(90)
#
# for x in range(0,2):
#     for y in range(-16,-9):
#         teleport(x *m, y *m)
#         dot(3,"red")
#
# update()
# done()


# from itertools import permutations
# graphs = "ГВ ВБ БА БД ДК КЕ ЕГ ЕВ ВД ДЕ".split()
# matrix ="27 1567 67 5 246 2357 1236".split()
#
# for line in permutations("ГВБАДКЕ"):
#     if all(str(line.index(i) + 1) in matrix[line.index(j)] for i,j in graphs):
#         print(*line)

# from itertools import product,permutations
#
# def f(x,y,z,w):
#     return not((x <= w) <= (w ==z))
# for x1,x2,x3,x4,x5 in product([0,1], repeat = 5):
#     table = [(x1,0,1,0),
#              (0,x2,x3,0),
#              (x4,1,1,x5)]
#     if len(set(table)) == len(table)
