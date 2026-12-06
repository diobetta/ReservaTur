# ReservaTur

## Sobre o projeto

O ReservaTur é um sistema de gerenciamento de reservas de pacotes turísticos desenvolvido em Python e Django.

O sistema permite cadastrar, consultar, atualizar e excluir clientes, pacotes turísticos e reservas por meio do painel administrativo do Django.

## Contexto acadêmico

- Instituição: Faculdade Senac RJ
- Curso: Análise e Desenvolvimento de Sistemas
- Disciplina: Estrutura de Dados
- Período: 2026.2
- Avaliação: AV2
- Autora: Diovanna Oliveira Betta Costa

## Tecnologias utilizadas

- Python 3.14.3
- Django 6.1.4
- SQLite
- Django ORM
- Django Admin
- Git e GitHub

## Funcionalidades

### Clientes

- Cadastro e gerenciamento de clientes;
- Identificação por CPF único;
- Busca por nome, sobrenome e CPF;
- Controle de registros ativos e inativos.

### Pacotes turísticos

- Cadastro e gerenciamento de pacotes;
- Registro de destino, descrição, valor e duração;
- Busca por nome e destino;
- Controle de pacotes ativos e inativos.

### Reservas

- Associação entre clientes e pacotes turísticos;
- Registro da quantidade de passageiros;
- Registro da data da reserva;
- Controle de status:
  - Pendente;
  - Confirmada;
  - Cancelada;
  - Realizada.
- Registro de observações;
- Filtros por status e pacote turístico.

## Modelagem de dados

O sistema possui três Models:

| Model | Responsabilidade |
|---|---|
| Cliente | Armazenar os dados dos clientes |
| Pacote | Armazenar os dados dos pacotes turísticos |
| Reserva | Relacionar clientes e pacotes turísticos |

Relacionamentos:

- Cliente 1:N Reserva
- Pacote 1:N Reserva

Os relacionamentos utilizam ForeignKey com exclusão em cascata (CASCADE).

## Instalação e execução

### 1. Clonar o repositório

```bash
git clone https://github.com/diobetta/ReservaTur.git
cd ReservaTur
```

### 2. Criar o ambiente virtual

```bash
python -m venv .venv
```

### 3. Ativar o ambiente virtual

Windows (Git Bash):

```bash
source .venv/Scripts/activate
```

Linux ou macOS:

```bash
source .venv/bin/activate
```

### 4. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 5. Aplicar as migrations

```bash
python manage.py migrate
```

### 6. Carregar os dados demonstrativos (opcional)

```bash
python manage.py loaddata dados_demo
```

O projeto disponibiliza dados fictícios para demonstração, incluindo clientes, reservas e pacotes turísticos para Caraíva e Fernando de Noronha.

### 7. Criar um superusuário

```bash
python manage.py createsuperuser
```

### 8. Iniciar o servidor

```bash
python manage.py runserver
```

Acessar o painel administrativo:

http://127.0.0.1:8000/admin/

## Testes

As operações de CRUD foram testadas em três níveis:

- Testes manuais pelo Django Admin;
- Testes pelo Django Shell;
- Testes automatizados com Django TestCase.

| Model | Create | Read | Update | Delete | Testes automatizados |
|---|---|---|---|---|---|
| Cliente | OK | OK | OK | OK | 5 |
| Pacote | OK | OK | OK | OK | 5 |
| Reserva | OK | OK | OK | OK | 7 |

Também foram realizados testes de exclusão lógica, relacionamentos e exclusão em cascata.

Para executar os testes automatizados:

```bash
python manage.py test
```

Resultado obtido durante o desenvolvimento:

- 17 testes executados;
- 17 testes aprovados;
- Nenhuma falha.

## Considerações finais

Projeto desenvolvido individualmente para a segunda avaliação da disciplina de Estrutura de Dados, com foco em modelagem de dados, persistência, relacionamentos, operações CRUD e testes utilizando o framework Django.

## Validação de reprodutibilidade

O projeto foi validado em um ambiente independente, por meio de uma clonagem limpa do repositório GitHub.

Durante a validação, foram verificados:

- Criação de um novo ambiente virtual;
- Instalação das dependências pelo requirements.txt;
- Aplicação das migrations;
- Importação dos seis registros demonstrativos;
- Execução dos 17 testes automatizados, sem falhas;
- Criação de um novo superusuário;
- Acesso ao painel administrativo;
- Integridade dos registros e seus relacionamentos.

O arquivo de dados demonstrativos utiliza codificação UTF-8, preservando os caracteres especiais da língua portuguesa.