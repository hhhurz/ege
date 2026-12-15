for x in 1,0:
    for y in range(2):
        for z in [0, 1]:
            for w in (0 , 1):
                f = (x or y) and (not (y == z)) and (not w)
                if f == 1:
                    print(x,y,z,w)

