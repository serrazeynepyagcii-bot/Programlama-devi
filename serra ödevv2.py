n = int(input("Sayı girin: "))

if n <= 0:

    print("Geçersiz değer, pozitif bir sayı girin.")

else:

    toplam = 0

    cift_toplam = 0

    besin_kati_toplam = 0

    faktoriyel = 1

    a = 0

    b = 1

    fib_n = 0

    altin_oran = 0.0

    for i in range(1, n + 1):

        toplam = toplam + i

        if i % 2 == 0:

            cift_toplam = cift_toplam + i

        if i % 5 == 0:

            besin_kati_toplam = besin_kati_toplam + i

        faktoriyel = faktoriyel * i

        fib_n = a

        c = a + b

        a = b

        b = c

        if i >= 2:

            altin_oran = b / a

    print("Tüm sayıların toplamı:", toplam)

    print("Çift sayıların toplamı:", cift_toplam)

    print("5'in katlarının toplamı:", besin_kati_toplam)

    print(n, "! =", faktoriyel)

    print("Fibonacci (", n, ") =", fib_n)

    if n >= 2:

        print("Altın oran:", altin_oran)

    else:

        print("Altın oran hesaplanamaz.")