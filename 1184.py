t = input()
M = []
for i in range (12):
    row = []
    for j in range(12):
        x = float(input())
        row.append(x)
    M.append(row)
sum = 0
count = 0
for i in range (12):
    for j in range(12):
     if j < i:
      sum += M[i][j]
      count += 1
if (t == 'S'):
    print("%.1f" % sum)
elif(t == 'M'):
    print("%.1f" % (sum/count))