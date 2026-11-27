lista = [[], [], []]
pares = []
colun_tres = []
mai = 0
print('-' * 30)
for cont in range(1, 10):
    valor = int(input(f'digite o {cont}° valor: '))
    if cont <= 3:
        lista[0].append(valor)
    if cont > 3 and cont <= 6:
        lista[1].append(valor)
    if cont > 6:
        lista[2].append(valor)
print(f'os valores digitados foram {lista[0]}')
print(f'{lista[1]}')
print(f'{lista[2]}')
print('-' * 30)
print('impressoes em formas de matriz:')
for linha in lista:
    for numero in linha:
        print(numero, end=' ')
    print()
print('-' * 30)
for caixa in lista:
    for numero in caixa:
        if numero % 2 == 0:
            pares.append(numero)
print(f'a soma dos pares da lista é {sum(pares)}')
print('-' * 30)
print('os itens da terceira coluna são: ')
for linha in range(3):
    print(lista[linha][2], end=' ')
    colun_tres.append(lista[linha][2])
print()
print(f'a soma deles é {sum(colun_tres)}')
print(f'o maior valor da segunda linha é o {max(lista[1])}')