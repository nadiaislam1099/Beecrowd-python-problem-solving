n = int(input())
for i in range(n):
    a = int(input())
    div = 2
    if a == 1:
        print(a , "nao eh primo")
        continue
    while div < a:
        if(a % div == 0):
            print(a , "nao eh primo")
            break
        div += 1
    else:
        print(a , "eh primo")


         