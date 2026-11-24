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

ans = []
for n in range(1,10000):
    r = f"{n:b}"
    if n % 3 == 0:
        r = r + r[-3:]
        r = int(r,2)
    else:
        sum1 = f"{(n % 3) * 3:b}"
        r = r + sum1
        r = int(r,2)
    ans.append([abs(130-r),n])
print(min(ans, key = lambda x: (x[0], -x[1])))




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



















