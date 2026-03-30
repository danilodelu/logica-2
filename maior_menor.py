n1 = float(input("num1 = "))
n2 = float(input("num2 = "))
n3 = float(input("num3 = "))

numeros = [n1, n2, n3]
soma = sum(numeros)

print("*" * 10)
print(f"maior = {max(numeros)}")
print(f"menor = {min(numeros)}")
print(f"soma = {soma}")
print(f"media = {soma / 3}")