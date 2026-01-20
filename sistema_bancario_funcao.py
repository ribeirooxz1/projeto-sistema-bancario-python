import textwrap

def menu():
    menu = """\n
    [D] Depositar
    [S] Sacar
    [E] Extrato
    [NU] Novo usuário
    [NC] Nova conta
    [LC] Listar contas
    [Q] Sair

    ➡️   """
    return input(textwrap.dedent(menu)).upper()


def depositar(saldo, valor, extrato, /):
    if valor > 0:
        saldo += valor
        extrato += f'Depósito:\tR$ {valor:.2f}\n'
        print(f'Depósito de R$ {valor:.2f} realizado com sucesso!')
    else:
        print('Operação falhou! O valor informado é inválido.')
    return saldo, extrato


def sacar(*, saldo, valor, extrato, limite, numero_saques, limite_saques):
    excedeu_saldo = valor > saldo
    excedeu_limite = valor > limite
    excedeu_saques = numero_saques >= limite_saques

    if excedeu_saldo:
        print('Operação falhou! Você não tem saldo suficiente.')
    elif excedeu_limite:
        print('Operação falhou! O valor do saque excede o limite.')
    elif excedeu_saques:
        print('Operação falhou! Número máximo de saques excedido.')
    elif valor > 0:
        saldo -= valor
        extrato += f'Saque:\t\tR$ {valor:.2f}\n'
        numero_saques += 1
        print(f'Saque de R$ {valor:.2f} realizado com sucesso!')
    else:
        print('Operação falhou! O valor informado é inválido.')

    return saldo, extrato, numero_saques


def exibir_extrato(saldo, /, *, extrato):
    print('\n================ EXTRATO ================')
    print('Não foram realizadas movimentações.' if not extrato else extrato) 
    print(f'Saldo:\t\tR$ {saldo:.2f}')
    print('========================================')


def filtrar_usuario(cpf, usuarios):
    for usuario in usuarios:
        if usuario['cpf'] == cpf:
            return usuario
    return None 


def criar_usuario(usuarios):
    cpf = input('Informe o CPF (somente números): ')
    if filtrar_usuario(cpf, usuarios):
        print('Já existe usuário com esse CPF!')
        return

    nome = input('Informe o nome completo: ')
    data_nascimento = input('Informe a data de nascimento (dd-mm-aaaa): ')
    endereco = input('Informe o endereço (logradouro, número - bairro - cidade/estado): ')

    usuarios.append({
        'nome': nome,
        'data_nascimento': data_nascimento,
        'cpf': cpf,
        'endereco': endereco
    })
    print('Usuário criado com sucesso!')


def criar_conta(agencia, numero_conta, usuarios):
    cpf = input('Informe o CPF do usuário: ')
    usuario = filtrar_usuario(cpf, usuarios)

    if not usuario:
        print('Usuário não encontrado.')
        return None

    print('Conta criada com sucesso!')
    return {
        'agencia': agencia,
        'numero_conta': numero_conta,
        'usuario': usuario
    }


def listar_contas(contas):
    for conta in contas:
        linha = f"""
        Agência:\t{conta['agencia']}
        Conta:\t\t{conta['numero_conta']}
        Titular:\t{conta['usuario']['nome']}
        """
        print(textwrap.dedent(linha))
        print('-' * 40)


def main():
    LIMITE_SAQUES = 3
    AGENCIA = '0001'

    saldo = 0
    limite = 500
    extrato = ''
    numero_saques = 0
    usuarios = []
    contas = []

    while True:
        opcao = menu()

        if opcao == 'D':
            valor = float(input('Valor do depósito: '))
            saldo, extrato = depositar(saldo, valor, extrato)

        elif opcao == 'S':
            valor = float(input('Valor do saque: '))
            saldo, extrato, numero_saques = sacar(
                saldo=saldo,
                valor=valor,
                extrato=extrato,
                limite=limite,
                numero_saques=numero_saques,
                limite_saques=LIMITE_SAQUES
            )

        elif opcao == 'E':
            exibir_extrato(saldo, extrato=extrato)

        elif opcao == 'NU':
            criar_usuario(usuarios)

        elif opcao == 'NC':
            numero_conta = len(contas) + 1
            conta = criar_conta(AGENCIA, numero_conta, usuarios)
            if conta:
                contas.append(conta)

        elif opcao == 'LC':
            listar_contas(contas)

        elif opcao == 'Q':
            print('Saindo do sistema...')
            break

        else:
            print('Opção inválida!')

 
    main()
