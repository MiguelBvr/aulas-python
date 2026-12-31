partidas = [
        {'jogador': 'Ana', 'pontos': 30},
        {'jogador': 'Beto', 'pontos': 20},
        {'jogador': 'Ana', 'pontos': 15},
        {'jogador': 'Cris', 'pontos': 60},
        {'jogador': 'Beto', 'pontos': 25}
]

pontos_pessoa = {}

for item in partidas:
    if item['jogador'] in pontos_pessoa:
        pontos_pessoa[item['jogador']] += item['pontos']  

    else:
        pontos_pessoa[item['jogador']] = item['pontos']

    pontos_ordenados = sorted(pontos_pessoa, key=pontos_pessoa.get, reverse=True)


placar = 1

for i in pontos_ordenados:
    print(f'{placar}º {i} - {pontos_pessoa.get(i)} pontos')
    placar += 1