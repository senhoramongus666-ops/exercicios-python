from random import randint
from time import sleep
#jogo de megasena
print('-' * 30)
print('MEGA SENA')
print('-' * 30)
temp = []
quant =  int(input('quantos jogos deseja gerar?:  '))
cont = 0
for c in range(quant):
    temp.append([])
while cont < len(temp):
    while len(temp[cont]) < 6:
        num = randint(1, 60)
        if num not in temp[cont]:
            temp[cont].append(num)
    temp[cont].sort()
    cont += 1
print('-' * 30)
tempo = 1
print('JOGOS')
for c, v in enumerate(temp):
    print(f'jogo {c + 1}:  {v}')
    tempo = max(0.1, tempo - 0.1)
    sleep(tempo)
print('-' * 30)