
import os

import pytest
from playwright.sync_api import expect


SAUCEDEMO_BASE_URL = "https://www.saucedemo.com/"
_REQUIRED_ENVIRONMENT = {
    "SAUCEDEMO_E2E_AUTHORIZED": "yes",
    "SAUCEDEMO_BASE_URL": SAUCEDEMO_BASE_URL,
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
        "BLOQUEADO: confirme a autorização do ambiente SauceDemo e configure "
        "explicitamente: "
        f"{', '.join(_MISSING_ENVIRONMENT)}"
    ),
)
def test_home(page):
    page.goto(SAUCEDEMO_BASE_URL)
    expect(page).to_have_title("Swag Labs")
