estoque = {'pocao': 5, 'espada': 2, 'escudo': 1}
precos = {'pocao': 10, 'espada': 50, 'escudo': 35}
moedas = 100
compras = None
comprados = []
total = dict()

while True:
    compras = input('Digite o item que vc quer comprar: ')

    if compras.lower() == 'sair':

        for c in comprados:
            print(f'Comprou: {c[0]} ({c[1]} moedas)')
            if c[0] in total:
                  total[c[0]] += 1
            else:
                total[c[0]] = 1
            print(f'Saldo final: {moedas}')
            print(f'Itens comprados: {total}')

        break

    else:
        if moedas >= precos[compras]:
            if estoque[compras] > 0:
                estoque[compras] -= 1
            
            else:
                print('Produto sem estoque')
                continue
            moedas = moedas - precos[compras]
            comprados.append((compras, precos[compras]))

            

        else:
            for c in comprados:
                print(f'Comprou: {c[0]} ({c[1]} moedas)')
                if c[0] in total:
                    total[c[0]] += 1
                else:
                    total[c[0]] = 1
            print(f'Moedas insuficientes para: {compras}')
            print(f'Saldo final: {moedas}')
            print(f'Itens comprados: {total}')
            break
