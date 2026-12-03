Fitmanager

Sistema de gestão de ginásios desenvolvido em Python e MySQL com interface em linha de comandos (CLI), projetado para administrar clientes, planos, inscrições, mensalidades e pagamentos.

📋 Sobre o Projeto

O Fitmanager tem como objetivo centralizar e automatizar a gestão diária de um ginásio. O projeto segue uma arquitetura modular dividida por responsabilidades (modelos de dados, serviços de negócio, menus de interação e persistência em base de dados relacional).

Estado atual do desenvolvimento: Estrutura base de diretórios e modelo relacional da base de dados (database/schema.sql) definidos. Os módulos Python (models, services, menus) e a documentação técnica (docs) encontram-se estruturados e prontos para implementação.

✨ Funcionalidades Planeadas

[ ] Gestão de Clientes (menu_clientes.py / cliente_service.py): registo, consulta, atualização e remoção de membros (nome, email, telefone, data de nascimento e data de inscrição).

[ ] Gestão de Planos e Inscrições: associação de clientes a planos mensais, controlo de datas de início/fim e estado da inscrição (ativa).

[ ] Gestão de Mensalidades e Pagamentos (menu_pagamentos.py / mensalidade_service.py / pagamento_service.py): geração de mensalidades e registo de pagamentos efetuados.

[ ] Documentação Técnica (docs/): especificação de requisitos, casos de uso e planos de testes.

🛠️ Tecnologias Utilizadas

Linguagem: Python 3

Base de Dados: MySQL (utf8mb4 / utf8mb4_unicode_ci)

Arquitetura: Separação em camadas (models, services, menus) + SQL relacional

📁 Estrutura do Projeto

Fitmanager/
├── database/
│   └── schema.sql              # Script SQL para criação da base de dados e tabelas
├── docs/
│   ├── casos_de_uso.md         # Especificação dos casos de uso do sistema
│   ├── requisitos.md           # Levantamento de requisitos funcionais e não funcionais
│   └── testes.md               # Plano e registo de testes
├── menus/
│   ├── menu_clientes.py        # Interface CLI para gestão de clientes
│   ├── menu_pagamentos.py      # Interface CLI para gestão de mensalidades e pagamentos
│   └── menu_principal.py       # Menu principal da aplicação
├── models/
│   ├── cliente.py              # Entidade/Modelo Cliente
│   ├── mensalidade.py          # Entidade/Modelo Mensalidade
│   └── pagamento.py            # Entidade/Modelo Pagamento
├── services/
│   ├── cliente_service.py      # Regras de negócio e operações de base de dados para clientes
│   ├── mensalidade_service.py  # Regras de negócio para mensalidades
│   └── pagamento_service.py    # Regras de negócio para pagamentos
├── config.py                   # Configurações e credenciais de ligação ao MySQL
├── main.py                     # Ponto de entrada da aplicação
├── requirements.txt            # Dependências Python do projeto
└── README.md                   # Documentação principal do repositório


🗄️ Base de Dados

O ficheiro database/schema.sql define a estrutura da base de dados fitmanager com as entidades principais:

clientes: armazena dados de identificação, contacto, data de nascimento e data de inscrição.

planos: define os planos disponíveis no ginásio, o respetivo preço mensal e descrição.

inscricoes: relaciona os clientes aos planos contratados, gerindo datas de início/fim e o estado da inscrição (ativa).

Mensalidades e Pagamentos: entidades destinadas ao controlo financeiro e histórico de liquidações.

🚀 Como Executar o Projeto

1. Pré-requisitos

Python 3.10+ instalado

Servidor MySQL ativo

2. Clonar o Repositório

git clone https://github.com/RianToste/Fitmanager.git
cd Fitmanager


3. Instalar Dependências

pip install -r requirements.txt


4. Configurar a Base de Dados

Importa e executa o script database/schema.sql no teu servidor MySQL para criar a base de dados fitmanager.

Configura os dados de acesso ao servidor MySQL no ficheiro config.py.

5. Executar a Aplicação

python main.py


📖 Documentação Complementar

docs/requisitos.md — Requisitos do sistema

docs/casos_de_uso.md — Casos de uso

docs/testes.md — Testes do sistema

👤 Autor
rian toste 
fabio ferreira
