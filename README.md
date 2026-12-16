# Sistema de Análise de Indicadores Hospitalares

Sistema web desenvolvido para monitoramento, visualização e análise de indicadores hospitalares, com foco no acompanhamento do desempenho operacional, fluxo de pacientes e eficiência dos serviços de atendimento.

A aplicação centraliza indicadores estratégicos em um painel visual, permitindo acompanhar métricas assistenciais e operacionais por meio de gráficos e indicadores de desempenho (KPIs).

## Objetivo do Projeto

Desenvolver uma plataforma que facilite a análise de dados hospitalares, oferecendo uma visão consolidada dos principais indicadores utilizados na gestão de atendimento e fluxo de pacientes.

O sistema busca tornar o acompanhamento dos indicadores mais acessível, organizado e visual, auxiliando na identificação de tendências e possíveis gargalos operacionais.

## Indicadores Monitorados

O projeto contempla os seguintes indicadores:

| Indicador | Descrição |
|---|---|
| NEDOCS | Avaliação do nível de superlotação do pronto-socorro. |
| LOS com internação | Tempo de permanência dos pacientes que necessitam de internação. |
| LOS sem internação | Tempo de permanência dos pacientes sem necessidade de internação. |
| Tempo Porta-Médico | Intervalo entre a chegada do paciente e o primeiro atendimento médico. |
| Giro de Leitos | Frequência de utilização dos leitos hospitalares em determinado período. |
| TMP PS | Tempo médio de permanência no pronto-socorro. |
| Fator de Utilização | Relação entre a utilização e a capacidade disponível do serviço. |

## Tecnologias Utilizadas

### Back-end
- **Python:** linguagem utilizada no desenvolvimento da API.
- **FastAPI:** framework para construção da API REST.
- **SQLite:** banco de dados relacional utilizado na primeira fase do projeto.

### Front-end
- **HTML5:** estrutura da interface.
- **CSS3:** estilização e organização visual.
- **JavaScript (Vanilla):** manipulação dos dados e integração com a API.
- **Apache ECharts:** criação e renderização dos gráficos interativos.

## Arquitetura do Projeto

A aplicação utiliza uma arquitetura dividida em duas camadas principais:

- **Back-end:** responsável pelo gerenciamento dos dados, comunicação com o banco de dados e disponibilização das informações por meio de endpoints REST.
- **Front-end:** responsável pela apresentação dos indicadores, consumo da API e renderização dos gráficos.

O SQLite é utilizado como solução de armazenamento na fase inicial, permitindo desenvolver e validar as funcionalidades antes de uma possível migração para um banco de dados mais robusto.

## Estrutura de Diretórios

```text
SistemaAtendimento/
│
├── backend/
│   ├── main.py
│   └── requirements.txt
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── app.js
│
├── .gitignore
├── README.md
└── ROADMAP.md
```

### Responsabilidade dos arquivos

| Arquivo | Responsabilidade |
|---|---|
| `backend/main.py` | Implementação das rotas da API e integração com o banco de dados. |
| `backend/requirements.txt` | Lista de dependências do back-end. |
| `frontend/index.html` | Estrutura da interface e organização das abas. |
| `frontend/style.css` | Estilização do painel, cards e componentes visuais. |
| `frontend/app.js` | Consumo da API e atualização dos gráficos. |
| `.gitignore` | Define arquivos e diretórios que não devem ser versionados. |
| `ROADMAP.md` | Planejamento das funcionalidades e evoluções futuras. |

## Como Executar Localmente

### Pré-requisitos

Antes de iniciar, certifique-se de possuir:

- Python 3.10 ou superior.
- pip.
- Git.
- Visual Studio Code (recomendado).
- Extensão Live Server para o front-end (opcional).

### 1. Clonar o repositório

```bash
git clone https://github.com/BielKauan/SistemaAtendimento.git
```

Entre no diretório:

```bash
cd SistemaAtendimento
```

### 2. Configurar o Back-end

Acesse a pasta:

```bash
cd backend
```

Crie um ambiente virtual:

```bash
python -m venv venv
```

Ative o ambiente virtual no Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

### 3. Iniciar a API

Execute:

```bash
uvicorn main:app --reload
```

Após a inicialização, a API estará disponível em:

- **API:** http://127.0.0.1:8000
- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

### 4. Executar o Front-end

Em outra janela do VS Code, abra a pasta `frontend`.

Você pode executar a interface de duas maneiras:

**Opção 1 — Live Server**

Abra o arquivo `index.html` e clique em `Open with Live Server`.

**Opção 2 — Navegador**

Abra diretamente o arquivo `frontend/index.html` no navegador.

> Certifique-se de que a API esteja em execução e que a configuração de CORS permita a origem utilizada pelo front-end.

## Banco de Dados

Na primeira fase do desenvolvimento, o projeto utiliza SQLite para armazenamento dos indicadores.

O banco de dados é representado pelo arquivo:

```text
indicadores.db
```

Essa abordagem simplifica a configuração do ambiente de desenvolvimento e permite validar a estrutura de armazenamento e consulta dos dados.

## Próximas Etapas

O desenvolvimento será realizado de forma incremental, conforme definido no arquivo [ROADMAP.md](ROADMAP.md).

Entre as possíveis evoluções estão:

- Aprimoramento do dashboard e dos componentes visuais.
- Implementação de filtros por período.
- Comparação histórica dos indicadores.
- Importação de dados por planilhas.
- Implementação de autenticação e controle de acesso.
- Histórico de atualizações dos indicadores.
- Migração para PostgreSQL.
- Preparação para implantação em ambiente de produção.

## Status do Projeto

**Em desenvolvimento — Fase 1: Protótipo funcional.**

Atualmente, o foco está na construção da estrutura da aplicação, integração entre front-end e back-end e implementação dos mecanismos de armazenamento e visualização dos indicadores.

---

## Autor

**Gabriel Kauan**

- GitHub: [@BielKauan](https://github.com/BielKauan)

Desenvolvido como projeto de tecnologia voltado à análise de dados e indicadores hospitalares.