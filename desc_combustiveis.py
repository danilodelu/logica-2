litros = float(input("Litros vendidos: "))
tipo = input("Tipo (A-Álcool / G-Gasolina): ").upper()

if tipo == 'A':
    preco_litro = 2.89
    desc = 0.03 if litros <= 20 else 0.05
elif tipo == 'G':
    preco_litro = 4.95
    desc = 0.04 if litros <= 20 else 0.06

total = litros * (preco_litro * (1 - desc))
print(f"Total a pagar: R$ {total:.2f}")