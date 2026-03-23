# Maiuscula , Minusculas , Titulo 
 

curso = "Python" 
print(curso[::-1])
PI = 3.14159 
print(f"Valor de PI: {PI:.2f}")

print(curso.upper())
print(curso.lower())
print(curso.title())

# Elimanação de Espaço
nome = " Rafael "

print(nome.strip())
print(nome.lstrip())
print(nome.rstrip())

# Junção e Centralização
time = "Cruzeiro"
print(time.center(10,"*"))
print(time.ljust(10,"*"))
print(time.rjust(10,"*"))
print("*".join(time))
 
 # Interpolação String
linguagem = "Python"
tempo_experiencia = 30
programador = "Rafael"

print("Olá , me chamo %s , programo em %s por %d anos" %(programador,linguagem,tempo_experiencia))
print("Olá , me chamo {} , programo em {} por {} anos".format(programador,linguagem,tempo_experiencia))
print(f"Olá , me chamo {programador} , programo em {linguagem} por {tempo_experiencia} anos")