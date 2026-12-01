
while True :
    x= int(input())
    if x == 0:
        break
    for i in range(x):
        
        for j in range(x):
            val = min(i, j, x-1-i, x-1-j) + 1
            
            if j == x-1:
                print("%3d" % val, end="")
            else:
                print("%3d " % val, end="")
        print()

    print()

