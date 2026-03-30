print("*" * 30)
print("CÁLCULO DE GRANDEZAS ELÉTRICAS")
print("*" * 30)
print("1. Tensão (em Volt)\n2. Resistência (em Ohm)\n3. Corrente (em Ampére)\n4. Sair do programa")
print("*" * 30)

opcao = input("Qual grandeza deseja calcular? ")

if opcao == '1':
    r = float(input("Informe a Resistência (R): "))
    i = float(input("Informe a Corrente (I): "))
    print(f"Tensão (U) = {r * i} V")
elif opcao == '2':
    u = float(input("Informe a Tensão (U): "))
    i = float(input("Informe a Corrente (I): "))
    print(f"Resistência (R) = {u / i} Ώ")
elif opcao == '3':
    u = float(input("Informe a Tensão (U): "))
    r = float(input("Informe a Resistência (R): "))
    print(f"Corrente (I) = {u / r} A")
elif opcao == '4':
    print("Saindo...")
else:
    print("Opção inválida!")