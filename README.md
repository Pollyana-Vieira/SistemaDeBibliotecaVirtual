# MY LIBRARY 📚

## SOBRE O PROJETO

O My Library é um projeto de biblioteca virtual que tem como objetivo facilitar o acompanhamento e a organização das leituras do usuário de maneira simples e prática.

O desenvolvimento do projeto foi realizado como atividade acadêmica do curso Técnico em Desenvolvimento de Sistemas.

## 

### MODELS

-**Gênero**: armazena todos os gêneros cadastrados
-**Livro**:armazenas os livros cadastrados com informações como título, autor, quantidade de páginas e status de leitura

O models *Livro* possui uma relação de ForeingKey com *Gênero*, permitindo então que cada livro seja relacionado ao seu respectivo gênero. 

### GERENCIAMENTO DE GÊNEROS

- **Cadastro de gêneros**
- **Listagem dos gêneros cadastrados**
- **Editar os gêneros**
- **Excluir os gêneros**
- **Impedir que um gênero seja excluído se houver algum livro relacionado a ele**

### GERENCIAMENTO DE LIVROS 

- **Cadastro de livros**
- **Listagem dos livros cadastrados**
- **Editar livros**
- **Excluir livros**
- **Relacionar cada livro a seu respectivo gênero**
- **Definir status de leitura como 'Quero ler', 'Lendo' e 'Concluído'**
- **Registrar automaticamente a data de início da leitura quando o status escolhido for 'Lendo'**
-**Registrar automaticamente a data de termino do livro quando o status escolhido for 'Concluído'**


# COMO EXECUTAR O PROJETO

Para executar o *My Library* em seu computador, siga os passos abaixo:

### 1. Clonar o repositório

git clone https://github.com/Pollyana-Vieira/SistemaDeBibliotecaVirtual.git


### 2. Acessar a pasta do projeto

cd SistemaDeBibliotecaVirtual

### 3. Criar um ambiente virtual

python -m venv venv

### 4. Ativar o ambiente virtual

No Windows:

venv\Scripts\activate


### 5. Instalar o Django

pip install Django

### 6. Acessar a pasta config

cd config

### 7. Aplicar as migrações do banco de dados

python manage.py migrate

### 8. Iniciar o servidor

python manage.py runserver

### 9. Acessar o sistema

Abra o navegador e acesse:

http://127.0.0.1:8000/

## AUTORA

Projeto realizado por **Pollyana Vieira** para o curso Técnico em Desenvolvimento de Sistemas
