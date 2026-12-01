c = input()
M = []
for i in range(12):
    row = []
    for j in range(12):
        x = float(input())
        row.append(x)
    M.append(row)
sum = 0
count = 0
for i in range(12):
    for j in range(12):
        if i + j < 11:
            sum += M[i][j]
            count += 1


if (c == 'S'):
    print("%.1f" % sum)
elif(c == 'M'):
    print("%.1f" % (sum/count))
