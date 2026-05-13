# 1. geriye sayma

for i in range(10, 0, -1):
    print(i)
# ------------------------------------------ 
# 2. faktorial hesablayici

n = int(input("Eded daxil edin:"))
netice = 1
for i in range(1, n + 1):
    netice *= i
    print(netice)
# ------------------------------------------
# 3. ededlerin orta qiymeti

n = int(input("Nece eded daxil edilecek?:"))
cem = 0
for i in range(n):
    eded = int(input("Eded daxil edin:"))
    cem += eded
cem = cem / n
print(f"Orta qiymet: {cem}")