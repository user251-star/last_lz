import sympy as sp

x = sp.symbols("x")
f = 23*x**10 + 18*x**8 - 15*x**6 + 10*x**15

print("Исходная функция:", f)

# Порядок производной и подпись для вывода
for order, label in [(1, "Первая"), (2, "Вторая"), (10, "10-я")]:
    print(f"{label} производная:", sp.diff(f, x, order))