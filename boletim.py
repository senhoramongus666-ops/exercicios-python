#programadecores
from colorama import Fore, init
init(autoreset=True)
#cores normais
verde = Fore.GREEN
#cores claras
branco_claro = Fore.LIGHTWHITE_EX
azul_claro = Fore.LIGHTBLUE_EX
amare_claro = Fore.LIGHTYELLOW_EX
verme_claro = Fore.LIGHTRED_EX
verde_claro = Fore.LIGHTGREEN_EX
cinza_claro = Fore.LIGHTBLACK_EX
roxo_claro = Fore.LIGHTMAGENTA_EX
print(f'{cinza_claro}-' * 30)
print(f'{verde} PROGRAMA-DE-BOLETINS')
#listas
boletins = list()
cont = 0
while True:
    nome = str(input(f'{branco_claro}digite o nome do aluno: '))
    nota_um = float(input(f'{branco_claro}digite a 1° nota de {nome}: '))
    nota_dois = float(input(f'{branco_claro}agora digite a 2° nota de {nome}: '))
    boletins.append([nome, [nota_um, nota_dois]])
    escolha = str(input('deseja continuar?[s/n]: ')).upper()
    if escolha == 'N':
        break
print(f'{cinza_claro}-' * 22)
print(f'{azul_claro}{"Nº":<4}{"NOME":<12}{"MÉDIA":>6}')
print(f'{cinza_claro}-' * 22)
#ainda estou estudando sobre essa parte
for c, aluno in enumerate(boletins):
    media = (aluno[1][0] + aluno[1][1]) / 2
    print(f'{amare_claro}{c:<4}{aluno[0]:<12}{media:>6.1f}')
print(f'{cinza_claro}-' * 22)
#resto do codigo
while True:
    escolha_dois = int(input(f'{roxo_claro}deseja mostrar qual nota individual?[999 para parar]: '))
    if escolha_dois == 999:
        break
    if escolha_dois >= len(boletins) or escolha_dois < 0:
        print(f'{verme_claro}aluno nao encontrado,tente novamente')
        continue
    else:
        print(f'{amare_claro}as notas individuais de {boletins[escolha_dois][0]} são: {boletins[escolha_dois][1]}')
print(f'{cinza_claro}-' * 30)
print(f'{verde_claro}FIM DO PROGRAMA')