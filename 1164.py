n = int(input())
for i in range (n):
    div = 1
    sum = 0
    a = int(input())

    while( div < a):
       
       if (a % div == 0):
          sum += div
       div += 1
    if a == sum :
        print(a , "eh perfeito")
    else:
       print(a, "nao eh perfeito")
    