# 4. vurma cedveli

b = int(input("Eded daxil edin:"))
for i in range(1, 11):
    print(f"{b}*{i}={b*i}")
# ----------------------------------------------
# 5. sifre yoxlamasi

correct_password = "python123"
password = input("Parol daxil edin:")
while password != correct_password:
    print("Parol sehvdir.")
    password = input("Yeniden cehd edin:")
    if password == correct_password:
        print("Giris ugurludur.")
# ----------------------------------------------
# 6. ededlerin cemi

cem = 0
n = int(input("Nece eded daxil edeceksiz?:"))
for i in range(n):
    eded = int(input("eded daxil edin:"))
    cem+=eded
    print("Cem:", cem)
# ----------------------------------------------
# 7-ni anlamadim
# -------
# 8. ulduz fiquru

for i in range(1, 6):
    print("*" * i)