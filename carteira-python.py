def mostra_menu():
    print("\n=== Minha Carteira ===")
    print("1. Registrar Entrada")
    print("2. Registrar Saída")
    print("3. Consultar Saldo")
    print("4. Resgatar Dinheiro")
    print("0. Sair")

def ler_valor(mensagem):
    while True:
        try:
            entrada = input(mensagem).replace(",", ".")
            valor = float(entrada)
            if valor <= 0:
                print("Digite um valor maior que zero.")
            else:
                return valor
        except ValueError:
            print("Erro: digite apenas números válidos (ex: 50.00)")

# variáveis principais
saldo_disponivel = 0.0
dinheiro_guardado = 0.0
extrato = []

while True:
    mostra_menu()
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        valor = ler_valor("Valor da entrada: R$ ")
        descricao = input("Descrição (ex: Salário, Venda, etc.): ")
        saldo_disponivel += valor
        extrato.append(f"[+] Entrada: R$ {valor:.2f} - {descricao}")
        print("Entrada registrada com sucesso!")

    elif opcao == "2":
        valor = ler_valor("Valor da saída: R$ ")
        descricao = input("Descrição (ex: Conta de luz, Compra, etc.): ")
        if valor <= saldo_disponivel:
            saldo_disponivel -= valor
            extrato.append(f"[-] Saída: R$ {valor:.2f} - {descricao}")
            print("Saída registrada com sucesso!")
        else:
            print("Saldo insuficiente para realizar a saída.")

    elif opcao == "3":
        valor = ler_valor("Valor a guardar: R$ ")
        if valor <= saldo_disponivel:
            saldo_disponivel -= valor
            dinheiro_guardado += valor
            extrato.append(f"[G] Guardado: R$ {valor:.2f}")
            print("Dinheiro guardado com sucesso!")
        else:
            print("Saldo insuficiente para guardar o valor.")

    elif opcao == "4":
        print("\n--- Resumo da Carteira ---")
        print(f"Saldo disponível: R$ {saldo_disponivel:.2f}")
        print(f"Dinheiro guardado: R$ {dinheiro_guardado:.2f}")
        print(f"Valor total: R$ {(saldo_disponivel + dinheiro_guardado):.2f}")
        print("\n--- Extrato ---")
        if len(extrato) == 0:
            print("Não foram realizadas movimentações.")
        else:
            for item in extrato:
                print(item)

    elif opcao == "5":
        valor = ler_valor("Quanto deseja resgatar?: R$ ")
        if valor > dinheiro_guardado:
            print("Você não tem esse dinheiro guardado.")
        else:
            dinheiro_guardado -= valor
            saldo_disponivel += valor
            extrato.append(f"[R] Resgatado: R$ {valor:.2f}")
            print("Dinheiro resgatado com sucesso!")

    elif opcao == "0":
        print("Saindo da carteira. Até logo!!")
        break

    else:
        print("Opção inválida. Digite novamente.")