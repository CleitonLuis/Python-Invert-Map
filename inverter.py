# Função para inverter o arquivo byte por byte
def inverter_arquivo(src, dst):
    with open(src, 'rb') as f:
        data = f.read()  # Lê o conteúdo binário
    with open(dst, 'wb') as f:
        f.write(data[::-1])  # Escreve os dados invertidos

# Usar a função
if __name__ == "__main__":
    arquivo_origem = r'C:\Users\clt37\Links\python_script_mod\certo.epr'  # Substitua pelo caminho do seu arquivo de entrada
    arquivo_destino = r'C:\Users\clt37\Links\python_script_mod\invertido.epr'  # O arquivo de saída

    inverter_arquivo(arquivo_origem, arquivo_destino)
    print(f"Arquivo invertido salvo como {arquivo_destino}")
