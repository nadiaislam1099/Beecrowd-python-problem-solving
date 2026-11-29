

while True:
    n = int(input())
    if (n == 0):
        break
    sum = 0
    count = 0
    if(n % 2 == 0):
        n += 0
    elif( n % 2 == 1):
        n += 1
    while count < 5:
        sum += n
        count += 1
        n += 2
    print(sum)

