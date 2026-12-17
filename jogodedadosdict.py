from time import sleep
from random import randint
from operator import itemgetter
import sys
jogadores = {}
print('-' * 22)
print('JOGO DE DADOS')
print('-' * 22)
jogadores['jogador1'] = randint(1, 6)
jogadores['jogador2'] = randint(1, 6)
jogadores['jogador3'] = randint(1, 6)
jogadores['jogador4'] = randint(1, 6)
for key, valor in jogadores.items():
    sleep(0.5)
    print(f'> {key} tirou {valor}')
ordenado = list()
ordenado = sorted(jogadores.items(), key=itemgetter(1), reverse=True)
sleep(1)
cont = 0
simbol = ['/', '|', '\\']
pont = ['.', '.', '.', '.']
sub = '-' * 22
palavra = 'FIM DO PROGRAMA'
palavra1 = 'TELA DE CARREGAMENTO'
sub1 = '-' * 22
sleep(1.5)
for hifen in sub1:
    sys.stdout.write(hifen)
    sys.stdout.flush()
    sleep(0.1)
print()
sleep(1.2)
for letra in palavra1:
    sys.stdout.write(letra)
    sys.stdout.flush()
    sleep(0.1)
print()
while cont < 15:
    cont += 10
    for c in pont:
        sys.stdout.write('.')
        sys.stdout.flush()
        sleep(0.2)
    for indice in simbol:
        sys.stdout.write("\r" + 'processando dados' + indice)
        sys.stdout.flush()
        sleep(0.3)
    print()
for p in sub:
    sys.stdout.write(p)
    sys.stdout.flush()
    sleep(0.1)
print()
for i, v in enumerate(ordenado):
    sleep(0.5)
    print(f'>{v[0]} ficou em {i+1}°')
print('-' * 22)
print('FIM DO PROGRAMA!')