import sys

def main():    
    arquivo = ler_variavel()
    read(arquivo)

def read(nome_arquivo):
    try:
        with open(nome_arquivo , 'r' , encoding='utf-8') as arquivo:
            print(arquivo.read())
    except FileNotFoundError:
        print(nome_arquivo + "nao encontrado")

def ler_variavel():
    if len(sys.argv) != 2:
        print("uso correto\n python3 main.py <nomeDoArquivo.txt>")
        sys.exit(1)

    arquivo_do_usuario = sys.argv[1]
    return arquivo_do_usuario


if __name__ == "__main__":
    main()