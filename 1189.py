c = input()
M = []
for i in range(12):
    row = []
    for j in range(12):
        x = float(input())
        row.append(x)
    M.append(row)
    sum = 0

for i in range(12):
    for j in range(12):
        if j < i and i + j < 11:
            sum += M[i][j]
if (c == 'S'):
    print("%.1f" % sum)
elif(c == 'M'):
    print("%.1f" % (sum/30))