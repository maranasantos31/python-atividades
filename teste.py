
nomes = ["Thyzin", "Marianna", "Celine", "Sarah"]   

print(nomes[0])

numeroCLi = int(input("Quantos clientes você quer cadastrar? "))


cliente = []

vetor = [0 for i in range(numeroCLi)]

for i in range(numeroCLi):
 print("Digite os dados")
cliente.insert(i, input("Nome: "))
print(cliente)

cliente = ["Thyzin", "Marianna", "Celine", "Sarah"],
[15, 16, 15, 15],
["Roxo", "Rosa", "Marrom", "Ciano" ]
#              ]


print(cliente[0][0])
print(cliente[1][0])
print(cliente[2][0])

numeroCLi = int(input("Quantos clientes você quer cadastrar? "))

vetor = [0 for i in range(numeroCLi)]

for i in range(numeroCLi):
   print("\n digite os dados da pessoa {i}" )
   nome = input("Nome: ")
   idade = input("Idade: ")
   sexo = input("Sexo: ")

   vetor[i] = {
       "nome": nome,
       "idade": idade,
       "sexo": sexo
   }

print("\n Lista de Pessoas Cadastradas")
for pessoas in vetor:
   print(pessoas)


print(vetor[0]["nome"])

from random import randint

computador = randint(0, 5)

print( computador )