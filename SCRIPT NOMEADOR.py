import os

codigo = """import os
arquivo = os.path.basename(os.getcwd())
numero = arquivo[2:]
print(f'--- Exercício {numero} ---')
"""

raiz = os.getcwd()

for pasta in os.listdir(raiz):
    caminho_pasta = os.path.join(raiz, pasta)

    if os.path.isdir(caminho_pasta) and pasta.startswith("ex"):

        for arquivo in os.listdir(caminho_pasta):
            if arquivo.endswith(".py"):

                caminho_arquivo = os.path.join(caminho_pasta, arquivo)

                with open(caminho_arquivo, "r", encoding="utf-8") as f:
                    conteudo = f.read()

                # Evita duplicar
                if "--- Exercício" not in conteudo:

                    with open(caminho_arquivo, "w", encoding="utf-8") as f:
                        f.write(codigo + conteudo)

                    print(f"Atualizado: {pasta}/{arquivo}")