def calculate(p, r, t):
    ci = p * (1 + r / 100) ** t - p
    print("Compound Interest:", ci)

calculate(1000, 5, 2)