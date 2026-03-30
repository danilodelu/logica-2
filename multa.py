velocidade = float(input("Digite a velocidade em Km/h: "))
limite = 80

if velocidade > limite:
    excedido = velocidade - limite
    multa = excedido * 50
    print(f"Usuário multado! Limite = {limite}Km/h")
    print(f"Excedeu {excedido}Km/h")
    print(f"Valor da multa: R$ {multa:.2f}")
else:
    print("Velocidade dentro do limite.")