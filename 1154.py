total = 0
count = 0
while True:
    num = int(input())
    if (num < 0):
        break
    total += num
    count += 1
average = total / count
print("%.2f" % average)
