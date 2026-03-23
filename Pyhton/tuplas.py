# Tuplas são estrutura parecidos com LIST com tudo são imutáveis

# Declaraão
anime = ("Dragon Ball","Naruto")
print(anime[0])

carros = ("gol") 
print(isinstance(carros, tuple))
print(isinstance(carros, list))

#
carros = ("gol", "celta", "palio",)
carros.replace("gol", "uno")
print(carros)