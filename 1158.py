n = int(input())

for i in range(n):
    a,b = map(int,input().split())
    count = 0
    sum = 0
    while count < b:
        if(a % 2 == 1):
            sum += a
            count += 1
       


        a += 1
    print(sum)

