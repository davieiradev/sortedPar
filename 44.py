from random import randint

def sorteia(lista):
    for cont in range(0,5):
        n = randint(1,10)
        lista.append(n)
        print(f'os numeros escolhidos foram {n}')
    print(f'os colocando em uma lista se tem {numeros}')

def somaPar(lista):
    soma = 0
    for valor in lista:
        if valor % 2 == 0:
            soma += valor
    print(f' somando os valores pares da lista {numeros}, tem o total de {soma}')


#Programa Principal
numeros = list()
sorteia(numeros)
somaPar(numeros)
