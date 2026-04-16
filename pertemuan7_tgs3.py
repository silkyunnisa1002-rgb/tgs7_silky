def pangkat(a, b):
    if b == 0:
        return 1
    else:
        return a * pangkat(a, b - 1)

def fib(n):
    if n == 1 or n == 2:
        return 1
    return fib(n-1) + fib(n-2)


def deret(n):
    if n == 1:
        return 1
    else:
        suku = ((-1)**(n-1)) * (fib(2*n - 1) / fib(2*n))
        return deret(n-1) + suku


while True:
    print("Menu: ")
    print("1. A pangkat B")
    print("2. Hitung 1 - 2/3 + 5/8 - 13/21 +")
    print("0. Keluar")

    pilihan = input("Masukkan pilihan: ")

    if pilihan == "1":
        a = int(input("Masukkan bilangan bulat: "))
        b = int(input("Masukkan pangkat: "))
        hasil = pangkat(a, b)
        print(f"Hasil {a}^{b} = {hasil}")

    elif pilihan == "2":
        n = int(input("Masukkan jumlah N: "))
        hasil = deret(n)
        print("Hasil:", hasil)

    elif pilihan == "0":
        print("Program selesai")
        break

    else:
        print("Pilihan tidak valid")
