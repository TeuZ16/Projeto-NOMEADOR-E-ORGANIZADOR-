import os

ultimo = 0

""" os.mkdir("teste")      # cria pasta
    os.listdir()           # lista arquivos
    os.path.isdir("x")     # verifica se é pasta"""

for item in os.listdir():
    if os.path.isdir(item) and item.startswith("ex"):
        numero = item[2:]
        if numero.isdigit():
            numero = int(numero)
            if numero > ultimo:
                ultimo = numero

novo = ultimo + 1
nome = f"ex{novo:03}"

# cria pasta
os.mkdir(nome)

# cria arquivo dentro da pasta
arquivo = os.path.join(nome, f"{nome}.py")

with open(arquivo, "w") as f:
    pass

print(f"Pasta {nome} e arquivo {nome}.py criados com sucesso!")