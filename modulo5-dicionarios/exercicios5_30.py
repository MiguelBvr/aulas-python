livros = {}

while True:
    opcao_inicio = input('----------------------------\nDigite a opção desejada:' \
    '\nADICIONAR' \
    '\nEMPRESTAR' \
    '\nDEVOLVER' \
    '\nLISTAR' \
    '\nSAIR\n')

    if opcao_inicio.lower() == 'sair':
        break

    ## Adicionar
    if opcao_inicio.lower() == 'adicionar':
        cadastro_titulo = input('Escreva o título do livro: ')

        if cadastro_titulo in livros:
            print('Esse livro já foi adicionado.')
            continue
            
        else:
            cadastro_autor = input('Escreva o autor do livro: ')
            print(f'Livro cadastrado: {cadastro_titulo}')
        livros[cadastro_titulo] = {'autor': cadastro_autor, 'disponivel': True}

    ## Emprestar
    elif opcao_inicio.lower() == 'emprestar':
        empresta_titulo = input('Digite o livro desejado: ')

        if empresta_titulo not in livros or livros[empresta_titulo]['disponivel'] == False:
            print(f'O livro {empresta_titulo} não está disponível')
            continue

        else:
            livros[empresta_titulo]['disponivel'] = False
            print(f'O livro {empresta_titulo} foi emprestado com sucesso!')

    ## Devolver
    elif opcao_inicio.lower() == 'devolver':
        devolve_titulo = input('Digite o livro que vai ser devolvido: ')

        if devolve_titulo not in livros:
            print('Esse livro não existe')
            continue

        elif livros[devolve_titulo]['disponivel'] == True:
            print('Este livro já foi devolvido')
            continue

        else:
            livros[devolve_titulo]['disponivel'] =  True 
            print('Livro devolvido com sucesso')

    ## Listar
    elif opcao_inicio.lower() == 'listar':
        disponivel = ''

        for nome, dados in livros.items():

            if dados['disponivel']:
                disponivel = 'Disponível'
            else:
                disponivel = 'Emprestado'

            print(f'{nome} ({dados["autor"]}) - {disponivel} ')   

            
        
            
