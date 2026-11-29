num = []
for i in range (10):
    a = int(input())
    num.append(a)
for i in range (10):
   if(num[i] <= 0):
    num[i] = 1

   print("X[",i, "] = ", num[i] ,sep="")











