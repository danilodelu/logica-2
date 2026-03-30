preco = float(input("Preço total da venda: R$ "))
print("1-Espécie | 2-Débito | 3-Crédito | 4-PIX")
forma = int(input("Forma de pagamento: "))

if forma == 1:
    desc = 0.10
elif forma == 2:
    desc = 0.05
elif forma == 3:
    desc = 0.03
elif forma == 4:
    desc = 0.075
else:
    desc = 0
    print("Opção inválida!")

valor_final = preco * (1 - desc)
print(f"Valor final a pagar: R$ {valor_final:.2f}")