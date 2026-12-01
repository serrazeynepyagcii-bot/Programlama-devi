[serra ödev.py](https://github.com/user-attachments/files/35699521/serra.odev.py)


n = int(input("N sayısını giriniz: "))

toplam = 0

for i in range(1, n + 1):

    if i % 2 == 0 or i % 5 == 0:

        toplam += i

print("Toplam:", toplam)

