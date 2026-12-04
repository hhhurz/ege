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

from itertools import product

alph = sorted("ЦВЕТОК")
ans = 0
for pos, val in enumerate(product(alph,repeat = 6), start = 1):
    val = "".join(val)
    if pos % 2 == 1:
        if "В" not in val and "Е" not in val and "К" not in val and val.count("Т") == 2 and val.count("Ц") == 1:
           ans += 1
print(ans)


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

for x in range(1,27000):
    num = 3 * 27 ** 9 + 2 * 27 ** 6 - x

