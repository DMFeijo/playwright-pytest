# 🚀 Automação de Testes com Playwright, Python e IA

## 📌 Sobre o projeto

Este projeto foi desenvolvido com o objetivo de aprimorar conhecimentos em automação de testes de software, utilizando Playwright, Python e Pytest, integrados a ferramentas de inteligência artificial.

A proposta é aplicar a inteligência artificial como apoio ao processo de qualidade de software, desde a exploração de cenários e identificação de inconsistências até a implementação de testes automatizados.

O projeto utiliza o GitHub Copilot e o Playwright MCP para auxiliar nas atividades de QA, mantendo a supervisão humana e a validação dos resultados.

## 🎯 Objetivos

- Desenvolver testes automatizados End-to-End (E2E).
- Aplicar inteligência artificial ao processo de QA.
- Explorar funcionalidades antes da implementação da automação.
- Validar comportamentos e regras de negócio.
- Identificar bugs e inconsistências.
- Capturar e organizar evidências de testes.
- Aplicar boas práticas de automação.
- Integrar ferramentas de IA ao fluxo de trabalho de qualidade de software.

## 🛠️ Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python | Linguagem de programação |
| Playwright | Automação de testes web |
| Pytest | Framework de execução de testes |
| Playwright MCP | Exploração de aplicações com auxílio de IA |
| GitHub Copilot | Assistência inteligente no processo de QA |
| Visual Studio Code | Ambiente de desenvolvimento |
| Git | Controle de versão |
| GitHub | Versionamento e portfólio |
| Markdown | Documentação técnica |

## 🧠 Inteligência artificial aplicada ao QA

O projeto utiliza inteligência artificial como ferramenta de apoio às seguintes atividades:

- Análise de cenários de testes.
- Exploração de aplicações web.
- Identificação de elementos e localizadores.
- Comparação entre resultados esperados e obtidos.
- Identificação de possíveis defeitos.
- Geração de código de automação.
- Captura de evidências.
- Documentação dos resultados.
- Análise de impedimentos técnicos.

A inteligência artificial atua como assistente, mantendo o profissional de QA responsável pela análise crítica, aprovação e validação dos resultados.

## 📋 Metodologia de testes

O processo foi dividido em duas fases.

### Fase 1 — Exploração manual assistida por IA

- Análise da documentação do cenário.
- Execução individual das etapas utilizando Playwright MCP.
- Identificação dos elementos da interface.
- Validação dos comportamentos esperados.
- Captura de evidências.
- Registro de inconsistências e impedimentos.
- Revisão dos resultados pelo QA.

### Fase 2 — Automação de testes

- Implementação dos testes com Playwright e Pytest.
- Utilização de localizadores estáveis e semânticos.
- Implementação de assertions.
- Execução dos testes com navegador visível.
- Captura de evidências.
- Análise dos resultados.

A implementação da automação ocorre mediante autorização do QA, após a exploração e análise do cenário.

## 📂 Estrutura do projeto

```text
playwright-pytest/
│
├── .github/
│   └── copilot-instructions.md
│
├── docs/
│   └── test-cases.md
│
├── evidencias/
│   └── CT002/
│
├── playwright/
│   ├── e2e/
│   │   ├── test_home.py
│   │   └── test_ct002_payment_declined.py
│   └── conftest.py
│
├── prompts/
│   └── sdet-automator.prompt.md
│
├── .gitignore
├── pytest.ini
├── requirements.txt
└── Readme.md
```

## 🤖 Instruções personalizadas para IA

### copilot-instructions.md

Arquivo responsável por estabelecer instruções permanentes para o GitHub Copilot durante as atividades do projeto.

Entre as principais diretrizes estão:

- Comunicação em português do Brasil.
- Identificação dos cenários e etapas executadas.
- Apresentação dos resultados esperados e obtidos.
- Captura de evidências.
- Identificação de bugs e impedimentos técnicos.
- Proibição de inventar resultados.
- Autorização prévia para alterações de arquivos.
- Proteção de dados sensíveis.

### sdet-automator.prompt.md

Prompt especializado para orientar a inteligência artificial na exploração e implementação de testes automatizados.

O arquivo estabelece regras relacionadas a:

- Exploração manual antes da automação.
- Utilização do Playwright MCP.
- Automação com Python e Pytest.
- Seleção de localizadores.
- Implementação de assertions.
- Organização do código.
- Execução com navegador visível.
- Segurança e integridade dos testes.

## 🧪 Testes automatizados

| Teste | Objetivo | Status |
|---|---|---|
| Validação da página inicial | Validar o carregamento e o título da aplicação SauceDemo | Não executado nesta execução |
| CT002 — Fluxo até a etapa de pagamento | Validar a navegação e o resumo do pedido, sem preencher ou submeter pagamento | Não executado após a atualização da massa fictícia |
| CT002 — Pagamento recusado | Validar o comportamento diante da recusa do pagamento | Bloqueado |

A automação do CT002 valida o fluxo somente até a tela de pagamento. A recusa não foi validada e permanece bloqueada até a confirmação de que o gateway opera em ambiente de testes.

O teste automatizado do CT002 usa dados fictícios e simula a resposta da consulta de CEP. Nenhum teste executável da árvore atual submete um pagamento. Nenhuma transação financeira real deve ser realizada durante a execução dos testes.

Esta garantia se aplica aos testes da árvore atual. Não execute testes encontrados apenas em referências ou histórico Git sem revisão e confirmação explícita do sandbox.

## 📊 Resultados da execução

Última execução conhecida do arquivo CT002, realizada antes da substituição do CEP real pela resposta mockada:

| Resultado | Quantidade |
|---|---:|
| Testes coletados | 2 |
| Aprovados — fluxo até o pagamento | 1 |
| Reprovados | 0 |
| Ignorados por bloqueio do gateway (skipped) | 1 |

```text
1 passed, 1 skipped in 3.49s
```

O teste ignorado representa o bloqueio da validação de recusa, não uma aprovação do cenário. O teste de página inicial não fez parte dessa execução direcionada. Como a massa e o mock do CEP foram alterados depois dessa execução, esses resultados não validam a versão atual; nenhum teste foi executado após a alteração.

## 📸 Evidências

As evidências são organizadas por cenário de teste no diretório:

```text
evidencias/
└── CT002/
```

As capturas de tela auxiliam na rastreabilidade das validações, análise dos comportamentos e documentação dos resultados.

Dados pessoais e informações sensíveis devem ser removidos ou mascarados antes da publicação das evidências.

## ⚙️ Instalação e configuração

### Pré-requisitos

- Python 3
- Git
- Visual Studio Code

### Criar ambiente virtual

```bash
python3 -m venv .venv
```

### Ativar ambiente virtual no Linux

```bash
source .venv/bin/activate
```

### Instalar dependências

```bash
pip install -r requirements.txt
```

### Instalar navegadores do Playwright

```bash
playwright install
```

## ▶️ Executando os testes

### Proteção dos testes que acessam aplicações externas

Os testes que navegam para BabyRefil e SauceDemo são ignorados por padrão. Antes de habilitar cada um, confirme com o responsável que o ambiente correspondente está autorizado. Para o CT002/BabyRefil, confirme também que o gateway está em modo de testes e configure:

```bash
export BABYREFIL_E2E_AUTHORIZED=yes
export BABYREFIL_GATEWAY_MODE=test
export BABYREFIL_BASE_URL=https://babyrefil.vercel.app
```

Para o teste da página inicial do SauceDemo, configure explicitamente:

```bash
export SAUCEDEMO_E2E_AUTHORIZED=yes
export SAUCEDEMO_BASE_URL=https://www.saucedemo.com/
```

Cada teste verifica a autorização e a URL configurada antes de navegar; configuração ausente ou divergente mantém o teste bloqueado. As variáveis de ambiente não substituem a confirmação de que o ambiente está autorizado. O CT002 valida somente o fluxo até a tela de pagamento e não submete dados de cartão. A validação da recusa continua bloqueada até que a fixture oficial e a autorização específica para submissão sejam confirmadas.

### Executar todos os testes

```bash
pytest
```

### Executar com navegador visível

```bash
pytest --headed
```

### Executar com informações detalhadas

```bash
pytest -v --headed
```

### Executar apenas os testes E2E

```bash
pytest -m e2e --headed
```

### Executar o arquivo de testes do CT002

```bash
pytest playwright/e2e/test_ct002_payment_declined.py --headed
```

## ✅ Boas práticas aplicadas

- Separação entre exploração e automação.
- Organização dos cenários de testes.
- Utilização de localizadores semânticos.
- Assertions para validação dos comportamentos.
- Captura e organização de evidências.
- Documentação técnica.
- Controle de versão.
- Supervisão humana das atividades realizadas por IA.
- Distinção entre defeitos da aplicação e impedimentos técnicos.
- Preservação dos critérios de aceite.

## 📚 Aprendizados

Durante o desenvolvimento deste projeto, foram trabalhados conhecimentos relacionados a:

- Automação de testes web.
- Testes End-to-End.
- Python e Pytest.
- Playwright MCP.
- Engenharia de prompts aplicada ao QA.
- GitHub Copilot.
- Documentação de testes.
- Análise crítica de resultados gerados por inteligência artificial.
- Segurança na execução de testes.

## 👨‍💻 Autor

**Daniel Feijó**

Analista de Qualidade de Software | QA Engineer

Projeto de desenvolvimento profissional com foco em automação de testes e inteligência artificial aplicada à qualidade de software.

## 🙏 Créditos

Projeto desenvolvido como parte dos estudos de automação de testes com Playwright MCP, a partir do treinamento de Fernando Papito — TestBeyond.

Repositório original:

https://github.com/TestBeyond/playwright-pytest

## 📌 Considerações finais

Este projeto possui finalidade educacional e de desenvolvimento profissional.

A utilização de inteligência artificial no processo de QA busca aumentar a produtividade, ampliar a capacidade de análise e apoiar a automação, sem substituir o pensamento crítico e a responsabilidade do profissional de qualidade.

---

**Qualidade de software | Automação de testes | Inteligência artificial**
