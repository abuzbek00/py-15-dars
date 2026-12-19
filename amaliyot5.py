import random

number = random.randint(1, 10)

urinish = 3
while urinish > 0:
    taxmin = int(input("1 dan 10 gacha bo'lgan sonni taxmin qildim: "))
    if taxmin < number:
        print("Sizning taxminim kichikroq. Yana urinib ko'ring.")
    elif taxmin > number:
        print("Sizning taxminim kattaroq. Yana urinib ko'ring.")
    else:
        print(f"Tabriklaymiz! Siz {number} sonini topdingiz!")
        break
    urinish -= 1
else:
    print(f"Yutqazdingiz! To'g'ri javob {number} edi.")