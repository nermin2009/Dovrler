# 1. 1den 20ye qeder ededler

for i in range(0, 21):
    if i < 20:
        i += 1
        print(i)
# -------------------------------------------------
# 2. cut ededler

number = 2
if number % 2 == 0:
    while number < 51:
        print(number)
        number += 2

# ikinci usul:

for i in range(2, 51, 2):
    print(i)
# ------------------------------------------------
# 3. tek ededlerin cemi

number = 0
for number in range(0, 100 ,1):
    if number % 2 != 1:
        number += 1
        print(number)
