# 📄 Documentação de Testes - BabyRefil

## 🌐 Ambiente e Dados de Teste

### URL do Sistema

- **Ambiente de Testes:** `https://babyrefil.vercel.app`

> A identificação da URL como ambiente de testes não comprova, por si só, que o gateway esteja em modo sandbox. Não submeta pagamentos sem confirmação explícita dessa configuração.

### Proteção para execução automatizada

O teste automatizado de navegação do CT002 permanece bloqueado por padrão. Sua execução exige configuração explícita do ambiente autorizado:

- `BABYREFIL_E2E_AUTHORIZED=yes`
- `BABYREFIL_GATEWAY_MODE=test`
- `BABYREFIL_BASE_URL=https://babyrefil.vercel.app`

Configure essas variáveis somente depois de confirmar a autorização do ambiente e o modo sandbox com seu responsável. O teste termina antes de preencher ou submeter dados de pagamento. A validação da recusa continua bloqueada até a confirmação da fixture oficial e autorização específica para submissão.

### Planos Disponíveis

| Plano | Valor (por entrega) | Detalhes Principais |
| --- | --- | --- |
| **Essencial** | R$ 119,90 | 2 pacotes de fralda premium, 4 pacotes de lenço umedecido, 1 pomada |
| **Conforto** (Popular) | R$ 219,90 | 4 pacotes de fralda premium, 6 lenços hipoalergênico, 2 pomadas premium, mimos |
| **Completo** | R$ 319,90 | 6 pacotes de fralda ultra macia, 8 lenços hipoalergênico, 3 pomadas premium, kit cuidados, brinde, frete grátis |

### 📍 Massa de Dados: Endereço de Entrega

| Campo | Valor |
| --- | --- |
| **CEP fictício** | `00000-000` |
| **Logradouro** | Rua Fictícia de Teste |
| **Número** | 1000 |
| **Complemento** | Andar fictício |
| **Bairro** | Bairro Fictício |
| **Cidade** | Cidade Fictícia |
| **Estado** | ZZ |

Esta massa é exclusivamente fictícia e deve ser usada apenas pelo teste automatizado, que intercepta e simula a resposta da consulta de CEP. Ela não corresponde a um endereço de entrega real nem deve ser enviada a um serviço postal externo.

### 💳 Massa de Dados: Cartões de Crédito

| Cenário | Fixture necessária |
| --- | --- |
| **Válido** (Sucesso) | Fixture oficial de sucesso do sandbox do provedor, ainda não documentada |
| **Inválido** (Saldo Insuf.) | Fixture oficial de recusa por saldo insuficiente do sandbox do provedor, ainda não documentada |

O provedor do gateway e suas fixtures oficiais não estão identificados. Não armazene nem use números de cartão ou CVVs reais. Os passos de pagamento dos cenários abaixo são critérios esperados, não autorização para submeter transações. Eles permanecem bloqueados até a confirmação do sandbox e da massa oficial correspondente.

---

## 🧪 Casos de Teste: Fluxo de Adesão

---

### CT001: Adesão de Assinatura com Sucesso (Fluxo Completo)

### **Objetivo**

Validar o fluxo de adesão bem-sucedido, desde a seleção do plano até a confirmação do pagamento.

### **Pré-condições**

1. Usuário possui uma fixture oficial de sucesso do gateway sandbox confirmado.
2. Usuário possui dados pessoais e de endereço válidos.

**Status de execução:** a etapa de submissão permanece bloqueada até a confirmação do modo sandbox e da fixture oficial do provedor.

| Passo | Ação | Resultado Esperado |
| --- | --- | --- |
| 1 | Clicar no botão "Assinar Agora". | O usuário é direcionado para a etapa de seleção de plano. Deve exibir os planos **Essencial, Conforto e Completo.** |
| 2 | Selecionar um plano disponível (ex: "Essencial") e avançar. | O usuário é direcionado para a etapa de seleção de recorrência. |
| 3 | Selecionar uma recorrência (ex: "Mensal") e avançar. | O preço é atualizado conforme a seleção. O usuário é direcionado para a etapa de dados pessoais. |
| 4 | Preencher todos os campos obrigatórios de dados pessoais e endereço com informações válidas e avançar. | O usuário é direcionado para a etapa de pagamento. |
| 5 | Preencher os campos com a fixture oficial de sucesso do sandbox, quando documentada e autorizada. | - |
| 6 | Submeter o formulário de pagamento (clicar em "Confirmar Pagamento"). | 1. O pagamento é processado com sucesso.
2. O usuário é redirecionado para a página de confirmação de assinatura.
3. A página de confirmação exibe o resumo do plano e a data estimada de entrega.
4. Deve ser exibido o numero do pedido no formato **BR1761410590280**. |

---

### CT002: Adesão com Falha de Pagamento (Saldo Insuficiente)

### **Objetivo**

Validar o tratamento de erro do sistema quando um pagamento é recusado por saldo insuficiente.

**Status atual:** a automação valida somente o fluxo até a tela de pagamento e o resumo do pedido. A validação da recusa permanece **BLOQUEADA**; o resultado esperado abaixo é um critério de aceite, não um resultado observado. Não preencha nem submeta dados de pagamento até confirmar o sandbox e a fixture oficial de recusa.

### **Pré-condições**

1. Usuário possui uma fixture oficial de recusa por saldo insuficiente do gateway sandbox confirmado.
2. Usuário possui dados pessoais e de endereço válidos.

| Passo | Ação | Resultado Esperado |
| --- | --- | --- |
| 1 | Clicar no botão "Assinar Agora". | O usuário é direcionado para a etapa de seleção de plano. Deve exibir os planos **Essencial, Conforto e Completo.** |
| 2 | Selecionar um plano disponível (ex: "Essencial") e avançar. | O usuário é direcionado para a etapa de seleção de recorrência. |
| 3 | Selecionar uma recorrência (ex: "Mensal") e avançar. | O preço é atualizado conforme a seleção. O usuário é direcionado para a etapa de dados pessoais. |
| 4 | Preencher todos os campos obrigatórios de dados pessoais e endereço com informações válidas e avançar. | O usuário é direcionado para a etapa de pagamento. |
| 5 | Preencher os campos com a fixture oficial de recusa do sandbox, quando documentada e autorizada. | - |
| 6 | Submeter o formulário de pagamento (clicar em "Confirmar Pagamento"), somente após confirmar o sandbox. | 1. O pagamento é recusado.
2. O usuário permanece na tela de pagamento.
3. Deve ser exibida a seguinte notificação:
”**Transação não autorizada. Entre em contato com o emissor do cartão.**” |

---