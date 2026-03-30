import math

def main():
    Lstar = float(input("Введите болометрический показатель звезды: "))
    Lsun = float(input("Введите болометрический показатель Солнца: "))

    r = lambda Lstar, Lsun: math.sqrt(Lstar/Lsun)

    print(f"Средний радис обитаемой зоны вокруг звезды: {r(Lstar , Lsun)}")

if __name__ == "__main__":
    main()