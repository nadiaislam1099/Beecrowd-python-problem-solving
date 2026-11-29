num =[]
for i in range(3):
    a = float(input())
    num.append(a)
for i in range(3):
    if (num[i] <= 10):
        print(f"A[{i}] = {num[i]:.1f}")