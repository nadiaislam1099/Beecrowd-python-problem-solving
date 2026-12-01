x = int(input())

a = list(map(int,input().split()))
post = 0
small = min(a)
print("Menor valor:",small)
post = a.index(small)
print("Posicao:",post)
