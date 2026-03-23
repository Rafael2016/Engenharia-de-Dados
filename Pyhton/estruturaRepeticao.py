# FOR
texto   = input("Digite um texto: ")
VOGAIS  = "AEIOU"
 
for letra in texto:
    if letra.upper() in VOGAIS:
        print(letra, end="")
print()

# FUNÇÃO RANGE

for number in range(0,11.5):
    print(number, end=" ")
print()

# WHILE

menuOpcao= -1

while menuOpcao != 0:
    menuOpcao = int(input("Digite Opção de Menu: "))

    if menuOpcao == 1:
        print("Opção 1")
    elif menuOpcao == 2:
        print("Opção 2")
    elif menuOpcao == 0:
        print("Logoff do Sistema")
    else:
        print("Opção Inválida")


