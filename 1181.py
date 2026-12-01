l = int(input())
t = input()
M = []
for i in range(12):
    row = []
    for j in range(12):
        x = float(input())
        row.append(x)

    M.append(row)
sum = 0

for j in range(12):
    sum += M[l][j]
if (t == 'S'):
    print("%.1f" % sum)
elif(t == 'M'):
    print("%.1f" % (sum/12))