c = int(input())
t = input()
M = []
for j in range (12):
    column = []
    for i in range (12):
        x = float(input())
        column.append(x)
    M.append(column)
sum = 0
for i in range(12):
    sum += M[i][c]
if (t == 'S'):
    print("%.1f" % sum)
elif(t == 'M'):
    print("%.1f" % (sum/12))