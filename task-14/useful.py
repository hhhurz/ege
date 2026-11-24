# from string import printable as alph
#
# for x in alph[1:13]:
#         num1 = int(f"9{x}AB",13)
#         num2 = int(f"{x}46C",16)
#         num3 = int(f"B7{x}",15)
#         num = num1 + num2 - num3
#         if num % 14 == 0:
#                 print(num // 14)

# from string import printable as alph
# ans = []
# for x in range(2,67):
#         for y in range(0,x):
#                 num1 = 7 * 67 ** 4 + 3* 67 ** 3 +x* 67 ** 2 +1* 67 ** 1 +y* 67 ** 0
#                 num2 = 4 * 67 ** 3 + 9* 67 ** 2 + y* 67 ** 1 + 6* 67 ** 0
#                 num = num1 + num2
#                 ans.append(num)
# print(len(set(ans)))

# from string import printable as alph
# ans = []
# for p in range(10,10000):
#         num1 = 1* p ** 4+ 7* p ** 3+ 4* p ** 2+ 9* p ** 1 + 6* p ** 0
#         num2 = 9 * p ** 4 + 1 * p ** 3 + alph.index("f") * p ** 2 + 8 * p **  1+ 3 * p ** 0
#         num3 = alph.index("d") * p ** 4 + 9 * p ** 3 + 5 * p ** 2 + 4 * p ** 1 + 3 * p ** 0
#         num = num1 + num2 + num3
#         if num % 12 == 0:
#             ans.append(num // 12)
# print(min(ans))




# from string import printable as alph
# ans = []
# for x in alph[:27]:
#     num1 = int(f"8{x}38{x}68",27)
#     num2 = int(f"37{x}3163",27)
#     num = num1 + num2
#     if num % 26 == 0:
#         ans.append(num//26)
# print(max(ans))


# from string import printable as alph
# ans = []
# for x in alph[:16]:
#     num1 = int(f"11{x}73",16)
#     num2 = int(f"94662{x}53{x}",16)
#     num3 = int(f"6{x}41",16)
#     num4 = int(f"31{x}77",16)
#     num5 = int(f"9{x}82{x}{x}181",16)
#     num = num1 + num2 + num3 +num4 + num5
#     if num % 15 == 0:
#         ans.append(num//15)
#
# print(min(ans))\\


print(int("566622",7))