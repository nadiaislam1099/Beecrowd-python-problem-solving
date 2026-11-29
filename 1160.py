n = int(input())
for i in range(n):
    pa,pb,ga,gb = input().split()
    pa = int(pa)
    pb = int(pb)
    ga = float(ga)
    gb = float(gb)
    years = 0
    while pa <= pb and years < 100:
        pa = pa + int(pa * ga/ 100)
        pb = pb + int(pb * gb /100)
        years += 1
    if(pa > pb):
        print(years , "anos.")
    else:
        print("Mais de 1 seculo.")