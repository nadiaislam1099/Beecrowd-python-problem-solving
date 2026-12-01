n = int(input())
for i in range(n):
    a = int(input())

    x = 0
    y = 1
    for j in range(a):
        z = x + y
        x = y
        y = z
    print("Fib(",a, ") = ", x ,sep="")


