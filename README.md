# Projeto – Teste para Estágio em TI (Vobys)

##  Descrição do Projeto

Este projeto foi desenvolvido como parte do **teste técnico para a vaga de Estágio em TI da empresa Vobys**. O objetivo principal é demonstrar conhecimentos básicos em **consumo de API pública**, **manipulação de dados**, **banco de dados relacional** e **operações SQL fundamentais** (CREATE, INSERT, SELECT e DELETE).

A aplicação consome dados de países a partir de uma **API pública do IBGE**, armazena essas informações em um banco de dados **SQLite** e exibe os dados salvos no terminal.

---

##  Tecnologias Utilizadas

* **Python 3**
* **Biblioteca requests** (para consumo da API)
* **SQLite** (banco de dados local)
* **SQL** (operações básicas: CREATE, INSERT, SELECT e DELETE)

---

##  API Utilizada

* **IBGE – Países**
  [https://servicodados.ibge.gov.br/api/v1/paises](https://servicodados.ibge.gov.br/api/v1/paises)

A API fornece informações públicas sobre países, como nome, capital e região.

---

##  Funcionalidades Implementadas

* Consumo de dados de uma API pública
* Conversão da resposta para formato JSON
* Criação automática da tabela no banco de dados
* Inserção de múltiplos países no banco
* Tratamento de campos ausentes (ex: capital ou região não informadas)
* Remoção de registros duplicados utilizando comando **DELETE**
* Consulta (**SELECT**) e exibição dos dados no terminal

---

##  Estrutura do Banco de Dados

Tabela: **paises**

| Campo   | Tipo    | Descrição                       |
| ------- | ------- | ------------------------------- |
| id      | INTEGER | Chave primária (autoincremento) |
| nome    | TEXT    | Nome do país                    |
| capital | TEXT    | Capital do país                 |
| regiao  | TEXT    | Região do país                  |

---

## ▶ Como Executar o Projeto Localmente

### 1️ Pré-requisitos

* Python 3 instalado
* Acesso à internet (para consumo da API)

### 2️ Instalação das dependências

No terminal, dentro da pasta do projeto, execute:

```
pip install requests
```

### 3️ Executar a aplicação

```
python main.py
```

Ao executar, o programa irá:

1. Buscar dados da API do IBGE
2. Criar o banco de dados SQLite (caso não exista)
3. Inserir os países no banco
4. Remover registros duplicados
5. Exibir os dados salvos no terminal

---

##  Tratamento de Dados Duplicados

Durante os testes, o mesmo país pode ser inserido mais de uma vez. Para resolver isso, foi utilizado o comando SQL abaixo:

```
DELETE FROM paises
WHERE id NOT IN (
    SELECT MIN(id)
    FROM paises
    GROUP BY nome, capital, regiao
)
```

Esse comando garante que apenas **um registro único por país** seja mantido no banco de dados.

---

##  Etapa de Deploy

Este projeto foi versionado e disponibilizado no GitHub como forma de deploy,
permitindo que qualquer pessoa possa acessar o código e executá-lo localmente.
Por se tratar de um script de coleta e persistência de dados (e não uma API web),
a aplicação foi pensada para execução direta via terminal.
O projeto também pode ser executado em ambientes de nuvem que suportem Python,
como o Render, apenas para fins de demonstração técnica.

---

##  Considerações Finais

Este projeto tem como foco demonstrar lógica de programação, organização de código e conhecimentos básicos em dados e banco de dados, compatíveis com o nível de um estágio em TI.

Desenvolvido para o processo seletivo da **Vobys – Gestão de Pessoas e Desenvolvimento de Talentos**.
