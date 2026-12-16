# Roadmap de Desenvolvimento

## Etapa 1: Estrutura Base (Concluída)
- [x] Criação da estrutura de pastas (`backend` e `frontend`)
- [x] Configuração do FastAPI com `CORSMiddleware`
- [x] Criação das rotas iniciais (`POST /api/registros` e `GET /api/visao-geral`)
- [x] Configuração do banco SQLite inicial para validação de estrutura
- [x] Interface base com cards de KPI e gráfico misto (barras + linha) no Apache ECharts

## Etapa 2: Testes de API e Cadastro de Dados (Próxima)
- [ ] Validar inserção e leitura das rotas usando **Postman**
- [ ] Criar tela/modal de cadastro no front-end para inserir indicadores mensais reais
- [ ] Implementar cálculo automático de variações percentuais (vs mês anterior e vs inicial) no back-end

## Etapa 3: Expansão do Painel e Banco Definitivo
- [ ] Migrar banco de dados de SQLite para **MySQL**
- [ ] Implementar as demais abas (*Pronto-Socorro*, *Unidades de Internação*, *Diagnóstico Inicial*)
- [ ] Adicionar linhas de referência (média/mediana) e marcadores de ciclo nos gráficos

## Etapa 4: Infraestrutura e Deploy
- [ ] Criar `Dockerfile` para o back-end FastAPI
- [ ] Criar `docker-compose.yml` integrando **MySQL + FastAPI + Front-end**
