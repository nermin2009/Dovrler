# 4. en boyuk ve en kicik eded

# max_number = None
# min_number = None

# for i in range(5):
#     number = int(input("Eded daxil edin:"))
#     if max_number is None or number > max_number:
#         print(f"En boyuk eded: {number}")
# -----------------------------------------------------
# 4-u anlamadiiimmmm

# 5. Metn analizi

cumle = input("Cumle daxil edin:")
saitler = "aıeəiuüoöAIEƏİUÜOÖ"

simvol_sayi = 0
bosluq_sayi = 0

for simvol in cumle:
    if simvol in saitler:
        simvol_sayi += 1
        
    if simvol == " ":
        bosluq_sayi += 1
        
        print("Simvol sayi:", len(cumle))
        print("Sait sayi:", simvol_sayi)
        print("Bosluq sayi:", bosluq_sayi)
# -----------------------------------------------------
# 6. 3 cehdli parol sistemi

correct_password = 123

parol = int(input("Parol daxil edin:"))
if parol == correct_password:
    print("Giris ugurludur.")

else:
    for attempt in range(2):
        print("Parol sehvdir.")
        parol = int(input("Yeniden cehd edin:"))
    else:
        print("Hesab bloklandi.")