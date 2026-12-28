import os
import re
from datetime import datetime
from pathlib import Path

import pytest
from playwright.sync_api import expect


BABYREFIL_BASE_URL = "https://babyrefil.vercel.app"
_REQUIRED_ENVIRONMENT = {
    "BABYREFIL_E2E_AUTHORIZED": "yes",
    "BABYREFIL_GATEWAY_MODE": "test",
    "BABYREFIL_BASE_URL": BABYREFIL_BASE_URL,
}
_MISSING_ENVIRONMENT = tuple(
    name
    for name, expected in _REQUIRED_ENVIRONMENT.items()
    if os.environ.get(name) != expected
)


@pytest.mark.e2e
@pytest.mark.skipif(
    bool(_MISSING_ENVIRONMENT),
    reason=(
        "BLOQUEADO: configure explicitamente o ambiente BabyRefil autorizado "
        "e o gateway de testes. Configuração ausente ou divergente: "
        f"{', '.join(_MISSING_ENVIRONMENT)}"
    ),
)
def test_ct002_reaches_payment_without_submitting(page):
    """
    CT002 - Validação do fluxo de assinatura BabyRefil.

    Valida a exibição dos planos, a seleção da recorrência,
    o preenchimento dos dados pessoais, a consulta de endereço
    e a apresentação do resumo do pedido.

    O teste encerra na etapa de pagamento, sem realizar
    nenhuma transação financeira.
    """

    # Configuração do diretório de evidências.
    evidence_dir = Path("evidencias/CT002")
    evidence_dir.mkdir(parents=True, exist_ok=True)

    # Identificador único para evitar sobrescrever evidências.
    run_id = datetime.now().strftime("%Y%m%d-%H%M%S-%f")

    # Intercepta o CEP fictício para não consultar um serviço postal externo.
    page.route(
        re.compile(r".*00000-?000.*"),
        lambda route: route.fulfill(
            status=200,
            json={
                "cep": "00000-000",
                "logradouro": "Rua Fictícia de Teste",
                "bairro": "Bairro Fictício",
                "localidade": "Cidade Fictícia",
                "uf": "ZZ",
            },
        ),
    )

    # ==========================================================
    # ETAPA 01 - Acessar a aplicação e validar os planos
    # ==========================================================

    page.goto(BABYREFIL_BASE_URL)

    page.get_by_role("banner").get_by_role(
        "link", name="Assinar Agora"
    ).click()

    # Valida a exibição da tela de seleção de planos.
    expect(
        page.get_by_role("heading", name="Escolha o seu plano")
    ).to_be_visible()

    # Valida a disponibilidade dos três planos de assinatura.
    expect(
        page.get_by_text("Plano Essencial", exact=True)
    ).to_be_visible()

    expect(
        page.get_by_text("Plano Conforto", exact=True)
    ).to_be_visible()

    expect(
        page.get_by_text("Plano Completo", exact=True)
    ).to_be_visible()

    # Registra a evidência dos planos disponíveis.
    page.screenshot(
        path=str(evidence_dir / f"ct002-etapa1-planos-{run_id}.png")
    )

    # ==========================================================
    # ETAPA 02 - Selecionar o plano e a recorrência
    # ==========================================================

    # Confirma o plano previamente selecionado na interface.
    page.get_by_role(
        "button", name="Plano Selecionado"
    ).click()

    expect(
        page.get_by_text("Frequência da Entrega")
    ).to_be_visible()

    # Seleciona a recorrência mensal.
    monthly = page.get_by_role(
        "radio", name="Mensal A cada 30 dias"
    )

    monthly.check()

    # Confirma que a recorrência mensal foi selecionada.
    expect(monthly).to_be_checked()

    page.get_by_role("button", name="Avançar").click()

    # Valida o avanço para a etapa de dados pessoais.
    expect(page.get_by_text("Seus Dados")).to_be_visible()

    # ==========================================================
    # ETAPA 03 - Preencher os dados pessoais
    # ==========================================================

    # Utiliza somente dados fictícios destinados à execução do teste.
    page.get_by_role(
        "textbox", name="Nome Completo"
    ).fill("Teste QA CT002")

    page.get_by_role(
        "textbox", name="E-mail"
    ).fill("qa.ct002@example.com")

    page.get_by_role(
        "textbox", name="Telefone"
    ).fill("00000000000")

    page.get_by_role(
        "textbox", name="Nome do Bebê"
    ).fill("Bebe Teste")

    # Seleciona a faixa etária do bebê.
    page.get_by_role(
        "combobox", name="Idade do Bebê"
    ).click()

    page.get_by_role(
        "option", name="0-3 meses"
    ).click()

    # ==========================================================
    # ETAPA 04 - Consultar e validar o endereço
    # ==========================================================

    # Preenche o CEP fictício; a resposta da consulta é interceptada pelo teste.
    page.get_by_role(
        "textbox", name="CEP"
    ).fill("00000-000")

    page.get_by_role(
        "button", name="Buscar"
    ).click()

    # Valida os dados preenchidos automaticamente pela aplicação.
    expect(
        page.get_by_role("textbox", name="Rua")
    ).to_have_value("Rua Fictícia de Teste")

    expect(
        page.get_by_role("textbox", name="Bairro")
    ).to_have_value("Bairro Fictício")

    expect(
        page.get_by_role("textbox", name="Cidade")
    ).to_have_value("Cidade Fictícia")

    expect(
        page.get_by_role("textbox", name="Estado")
    ).to_have_value("ZZ")

    # Preenche as informações complementares do endereço.
    page.get_by_role(
        "textbox", name="Número"
    ).fill("1000")

    page.get_by_role(
        "textbox", name="Complemento (Opcional)"
    ).fill("Andar fictício")

    page.get_by_role("button", name="Avançar").click()

    # ==========================================================
    # ETAPA 05 - Validar o resumo do pedido
    # ==========================================================

    # Confirma a apresentação do resumo na etapa de pagamento.
    expect(
        page.get_by_text("Resumo do Pedido")
    ).to_be_visible()

    # Valida o plano apresentado no resumo do pedido.
    expect(
        page.get_by_text("Plano Conforto")
    ).to_be_visible()

    # Valida o valor apresentado por entrega.
    expect(
        page.get_by_text("R$ 219,90/entrega")
    ).to_be_visible()

    # Captura a evidência da etapa de pagamento.
    page.screenshot(
        path=str(
            evidence_dir /
            f"ct002-etapa5-pagamento-vazio-{run_id}.png"
        )
    )

    # Encerra o teste sem preencher ou submeter o pagamento.


@pytest.mark.e2e
def test_ct002_payment_decline_is_blocked_without_gateway_confirmation():
    """
    CT002 - Validação da recusa de pagamento.

    Cenário bloqueado devido à ausência de confirmação de que
    o gateway de pagamento opera em ambiente de testes.

    O cenário não deve ser considerado aprovado enquanto
    a recusa do pagamento não for efetivamente validada.
    """

    # Registra o impedimento técnico sem gerar uma falsa aprovação.
    pytest.skip(
        "BLOQUEADO: fixture oficial de recusa e autorização para submeter "
        "pagamento não confirmadas."
    )
