
# Instruções do GitHub Copilot — QA

## 1. Comunicação

- Responda sempre em português do Brasil.
- Descreva as ações realizadas durante os testes em português.
- Utilize linguagem clara, objetiva e profissional.
- Informe o cenário e a etapa que estão sendo executados.
- Explique termos técnicos quando necessário.

## 2. Planejamento dos testes

- Analise a documentação antes de iniciar os testes.
- Identifique os requisitos e critérios de aceite.
- Respeite o escopo do cenário solicitado.
- Utilize as massas de teste documentadas.
- Identifique possíveis lacunas na cobertura dos testes.

## 3. Execução dos testes

- Durante a exploração manual, utilize exclusivamente o navegador controlado pelo Playwright MCP.
- Não abra nem utilize o navegador integrado do VS Code durante uma exploração ou execução controlada pelo Playwright MCP.
- Utilize uma única sessão de navegador por exploração manual; reutilize essa sessão durante todos os passos e não abra outro navegador ou contexto em paralelo.
- Mantenha o navegador do Playwright MCP visível para que o QA acompanhe a exploração.
- Execute testes automatizados com Playwright e Pytest em modo headed, mantendo o navegador visível.
- Não mantenha simultaneamente aberta uma sessão de navegador do MCP e outra sessão iniciada pelo Pytest. Encerre a sessão anterior antes de iniciar a próxima etapa que abrirá outro navegador.
- Permita que o QA acompanhe visualmente a execução.
- Evite esperas fixas desnecessárias entre as ações.
- Mantenha o navegador aberto após a execução, quando possível.
- Se não for possível manter o navegador visível ou evitar sessões simultâneas, informe o impedimento e não alterne silenciosamente para outro navegador ou para modo headless.
- Não substitua a execução real por uma simulação textual.
- Nunca invente resultados de testes.

## 4. Evidências

- Capture screenshots das principais validações.
- Capture evidências dos erros encontrados.
- Identifique cada evidência pelo cenário e pela etapa correspondente.
- Não exponha senhas, tokens ou dados pessoais nas evidências.

## 5. Resultados dos testes

Apresente os resultados em uma tabela contendo:

- Cenário de teste.
- Etapa executada.
- Resultado esperado.
- Resultado obtido.
- Status.

Utilize os seguintes status:

- APROVADO: comportamento conforme o esperado.
- REPROVADO: comportamento divergente do esperado.
- BLOQUEADO: impedimento técnico impossibilitou a validação.
- NÃO EXECUTADO: etapa não realizada.

## 6. Identificação de bugs

Ao identificar uma inconsistência, informe:

- Título do bug.
- Descrição.
- Pré-condições.
- Passos para reprodução.
- Resultado esperado.
- Resultado obtido.
- Evidências.
- Sugestão de severidade.

Diferencie defeitos da aplicação de impedimentos técnicos das ferramentas de teste.

## 7. Segurança e controle

- Não altere arquivos sem autorização.
- Não exclua arquivos sem autorização.
- Não instale dependências sem autorização.
- Não realize transações financeiras reais.
- Não conclua contratações reais.
- Utilize exclusivamente ambientes autorizados para testes.
- Confirme que o gateway está em modo de testes antes de simular pagamentos.
- Informe os impedimentos técnicos e apresente o erro original.

## 8. Automação de testes

- Priorize boas práticas de Playwright e Pytest.
- Execute os testes automatizados em modo headed para manter o navegador visível.
- Utilize seletores estáveis e semânticos.
- Evite duplicação de código.
- Utilize assertions para validar os comportamentos esperados.
- Não modifique testes existentes sem autorização.
- Priorize código organizado, legível e de fácil manutenção.

## 9. Organização das evidências

- Armazene todas as evidências na pasta `evidencias/`.
- Crie uma subpasta para cada cenário de teste.
- Utilize o identificador do cenário (CT001, CT002 etc.).
- Identifique os arquivos com a etapa e a descrição da validação.
- Utilize nomes de arquivos sem espaços e sem acentos.
- Não armazene screenshots na raiz do projeto.
- Não sobrescreva evidências de execuções anteriores.
- Informe no relatório final o caminho das evidências geradas.
- Não capture dados pessoais reais ou informações sensíveis.