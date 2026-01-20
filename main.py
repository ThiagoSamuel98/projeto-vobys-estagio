import requests  # importando a biblioteca para acessar a API
import sqlite3  # importando a biblioteca para o banco de dados SQLite

def main(): # Função principal do programa
    # URL da API do IBGE (países)
    url = "https://servicodados.ibge.gov.br/api/v1/paises"

    # Fazendo a requisição para a API
    resposta = requests.get(url)

    # Configurações para o banco de dados, se deseja limpar a tabela ou acumular dados
    LIMPAR_TABELA = False    # True = limpa | False = acumula
    LIMITE_PAISES = 11        # Quantos países inserir

    # Verificando se a requisição deu certo
    if resposta.status_code == 200:
        dados = resposta.json()  # convertendo para JSON
        print("Dados recebidos com sucesso!\n")
        
        conexao = sqlite3.connect("dados.db") # conectando ao banco de dados SQLite
        cursor = conexao.cursor()  # criando um cursor para executar comandos SQL

        # Criando a tabela (se não existir)
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS paises (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT,
        capital TEXT,
        regiao TEXT
        )
        """)

        # Limpando a tabela se a configuração estiver ativada
        if LIMPAR_TABELA:
            cursor.execute("DELETE FROM paises")
            conexao.commit()

        # Loop para inserir vários países
        for pais in dados[:LIMITE_PAISES]: # Limitando a quantidade de países inseridos
            nome_pais = pais['nome']['abreviado']
            capital_pais = pais['governo'].get('capital', {}).get('nome', 'Não informada') # Pega o nome da capital, se não houver, ele retorna "Não informada"
            regiao_pais = pais['localizacao'].get('regiao', {}).get('nome', 'Não informada') # Pega o nome da regiao, se não houver, ele retorna "Não informada"

            # Aqui estou Exibindo os dados de forma organizada
            print("País:", nome_pais)
            print("Capital:", capital_pais)
            print("Região:", regiao_pais)
            print("-" * 30) # Replico em 30 vezes a linha "-"

            # Inserindo os dados no banco
            cursor.execute("""
            INSERT INTO paises (nome, capital, regiao)
            VALUES (?, ?, ?)
            """, (nome_pais, capital_pais, regiao_pais))

        # Salvando as alterações, criando um ponto de salvamento 
        conexao.commit()

        # Comando DELETE – removendo registros duplicados
        cursor.execute("""
        DELETE FROM paises
        WHERE id NOT IN (
            SELECT MIN(id)
            FROM paises
            GROUP BY nome, capital, regiao
        )
        """)
        conexao.commit()

        # Buscando os dados salvos
        cursor.execute("SELECT nome, capital, regiao FROM paises") # SELECT * FROM paises
        resultados = cursor.fetchall() # fetchall(): Significa "Busque todos". Ele coleta todas as linhas que o comando SQL retornou.

        print("\nDados salvos no banco:")
        for linha in resultados: 
            print(linha)

        # Fechando a conexão com o banco
        conexao.close()

    else:
        print("Erro ao acessar a API")

if __name__ == "__main__": # Verifica se o arquivo main.py foi executado diretamente
    main()                 # Chama a função main() para executar o programa