id_global = 5219623  #número inteiro e meu ru
lista_funcionarios = []

def cadastrar_funcionario(id): #cadatra o funcionario
    print(f'ID do funcionário: {id}')
    while True:
        nome = input('Digite o nome do funcionário: ').strip()
        if not all(palavra.isalpha() for palavra in nome.split()):
            print('Nome inválido. O nome não pode conter números ou caracteres especiais.')
            continue
        else:
            break
    while True:#laco para pedir o setor e verificalo permitindo apenas nomes
        setor = input('Digite o setor referente ao funcionário: ').strip()
        if all(palavra.isalpha() for palavra in setor.split()):
            break
        print('Setor inválido. Não use números ou caracteres especiais. Tente novamente.')

    while True: #verifica por meio de try se o salario digitado esta valido
        try:
            salario = float(input('Digite o salário do funcionário: '))
            break
        except ValueError:
            print('Digite um valor válido para o salário.')

    funcionario = {
        'id': id,
        'nome': nome,
        'setor': setor,
        'salario': salario
    }

    lista_funcionarios.append(funcionario.copy())

def consultar_funcionarios(): #funcao para consultar os funcionarios
    while True: #laço para consulta, permitindo q o usuario consulte quantas vezes quiser até selecionar a opção 4 para retornar
        print('1 - Consultar Todos os Funcionários')
        print('2 - Consultar Funcionário por Id')
        print('3 - Consultar Funcionário(s) por setor')
        print('4 - Retornar')

        opcao = input('>> ').strip()

        if opcao not in ('1', '2', '3', '4'):
            print('Opção inválida. Tente novamente.')
            continue

        if opcao == '1':
            if not lista_funcionarios:
                print('Nenhum funcionário cadastrado.')
                continue
            else:
                print('\nLista de todos os funcionários:')
                for i in lista_funcionarios:
                    print(f'ID: {i["id"]}')
                    print(f'Nome: {i["nome"]}')
                    print(f'Setor: {i["setor"]}')
                    print(f'Salário: R$ {i["salario"]:.2f}')
                    print('----------------------------')
                continue

        elif opcao == '2':
            try:
                idProcurado = int(input('Digite o id do funcionário: '))
            except ValueError:
                print('ID inválido. Tente novamente.')
                continue
            encontrado = False
            for i in lista_funcionarios:
                if i['id'] == idProcurado:
                    print(f'ID: {i["id"]}')
                    print(f'Nome: {i["nome"]}')
                    print(f'Setor: {i["setor"]}')
                    print(f'Salário: R$ {i["salario"]:.2f}')
                    print('----------------------------')
                    encontrado = True
                    break
            if not encontrado:
                print(f'Funcionário com ID {idProcurado} não foi encontrado.')

        elif opcao == '3':
            setorProcurado = input('Digite o setor do funcionário: ').strip().lower()
            encontrado = False
            for i in lista_funcionarios:
                if i['setor'].lower() == setorProcurado:
                    print(f'ID: {i["id"]}')
                    print(f'Nome: {i["nome"]}')
                    print(f'Setor: {i["setor"]}')
                    print(f'Salário: R$ {i["salario"]:.2f}')
                    print('----------------------------')
                    encontrado = True
            if not encontrado:
                print(f'Não foi possível achar o setor: {setorProcurado}.')
        elif opcao == '4':
            return

def remover_funcionario(): #funcao para remover um funcionario da cadastrado
    while True:
        try:
            idProcurado = int(input('Digite o id do funcionário: '))
        except ValueError:
            print('ID inválido. Tente novamente.')
            continue
        encontrado = False
        for i in lista_funcionarios:
            if i['id'] == idProcurado:
                lista_funcionarios.remove(i)
                print(f'Funcionário com ID {idProcurado} foi removido com sucesso.')
                encontrado = True
                break
        if not encontrado:
            print(f'Id inválido. Funcionário com ID {idProcurado} não foi encontrado.')
            continue
        return

#codigo princial
print ('Bem vindo a Empresa de Rafael Cruz dos Santos')
while True:
    print('---------------- MENU PRINCIPAL ----------------')
    print('Escolha a opção desejada:')
    print('1 - Cadastrar Funcionários')
    print('2 - Consultar Funcionário(s)')
    print('3 - Remover Funcionário')
    print('4 - Sair')
    print('------------------------------------------------')

    opcao = input('>> ').strip()

    if opcao == '1':
        cadastrar_funcionario(id_global)#chama a funcao de cadastrar funcionario
        id_global += 1  # incrementa o ID para o próximo funcionário
    elif opcao == '2':
        consultar_funcionarios()#chama a funcao de consultar funcionario
    elif opcao == '3':
        remover_funcionario()#chama a funcao de renover funcionario
    elif opcao == '4':
        print('Encerrando o programa. Até mais!')#encerra o programa
        break
    else:
        print('Opção inválida. Tente novamente.')# verifica se o numero digitado está entre 1 e 4
