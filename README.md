# MY LIBRARY 📚

## SOBRE O PROJETO

O My Library é um projeto de biblioteca virtual que tem como objetivo facilitar o acompanhamento e a organização das leituras do usuário de maneira simples e prática.

O desenvolvimento do projeto foi realizado como atividade acadêmica do curso Técnico em Desenvolvimento de Sistemas.

## FUNCIONAMENTO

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
- **Definir status de leitura**

### STATUS DE LEITURA

**O usuário pode definir um status de leitura para cada um de seus livros**

- **Quero ler:** livros que o usuário pretender ler
- **Lendo**: livros com a leitura em andamento 
- **Concluído**: livros finalizados

## TECNOLOGIAS UTILIZADAS

- **Python:** linguagem de programação.
- **Django:** framework utilizado no desenvolvimento do sistema.
- **HTML:** estruturação das páginas.
- **CSS:** estilização das páginas.
- **Bootstrap 5:** criação de uma interface responsiva.
- **SQLite:** banco de dados.
- **Git e GitHub:** controle de versão e armazenamento do código.


**Principais arquivos do projeto**

- `models.py`: define os modelos e o banco de dados.
- `views.py`: controla a lógica de funcionamento das páginas.
- `forms.py`: define os formulários do projeto.
- `urls.py`: organiza os endereços das páginas.
- `tests.py`: contém os testes automatizados.
- `templates/`: armazena todos os arquivos HTML.

## TESTES AUTOMATIZADOS

O projeto possui  três testes automatizados:

**GeneroModelTest**
- Nesse teste verifica se é possível um gênero e se o método __str__() irá retornar o seu nome corretamente;

**LivroModelTest**
-Verifica se é possível criar um livro, se o título dele está correto e se ele está relacionado ao gênero certo;

**ListarLivrosViewTest**
- verifica se página de listagem abre corretamente e se usa o HTML esperado;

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
