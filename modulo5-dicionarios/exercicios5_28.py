
## Certo está pra baixo

pergunta = input("Digite aqui: ")

## Formação do dicionário principal
armazena_palavra = {}

for palavra in pergunta.lower().split():
    if palavra.isalpha():
        if palavra in armazena_palavra:
            armazena_palavra[palavra] += 1
        else:
            armazena_palavra[palavra] = 1

# Terceira Questão
por_tamanho = {}

for palavra in armazena_palavra:
    if len(palavra) not in por_tamanho:
        por_tamanho[len(palavra)] = [palavra]

    else:
        por_tamanho[len(palavra)].append(palavra)

## Segunda questão

palavra_mais_frequente = ''
quantidade = 0

for palavra in armazena_palavra:
    if armazena_palavra[palavra] > quantidade:
        palavra_mais_frequente = palavra
        quantidade = armazena_palavra[palavra]


## Primeira questão
print(f'Total de palavras: {len(pergunta.split())}')

print(f'Mais frequente: {palavra_mais_frequente} ({quantidade} vezes)')
print(f'Por tamanho: {por_tamanho}')