# Um dicionário em Python (dict) é uma estrutura de dados que armazena informações em pares de chave: valor. Diferente das listas, onde você acessa itens por posição (índice 0, 1, 2...), nos dicionários você usa chaves personalizadas, como nomes ou códigos.

mailling = {
    "1":{"nome":"Teste 01","telefone":"111111111111111"},
    "2":{"nome":"Teste 02","telefone":"222222222222222"},
    "3":{"nome":"Teste 03","telefone":"333333333333333"},
    "4":{"nome":"Teste 04","telefone":"444444444444444"},
    "5":{"nome":"Teste 05","telefone":"555555555555555"},
}

for key, value in mailling.items():
    print(key, value)   

