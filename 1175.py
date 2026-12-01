num = []
for i in range (20):
    a = int(input())
    num.append(a)
num.reverse()
for i in range(20):

    print("N[",i, "] = ", num[i] ,sep="")