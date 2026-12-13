from pathlib import Path
from types import SimpleNamespace

import pytest

from rpa_boletos.portal import FalhaPortal, baixar_boleto

FIXTURES = Path(__file__).parent / "fixtures"


def _browser_disponivel():
    try:
        from playwright.sync_api import sync_playwright

        with sync_playwright() as p:
            p.chromium.launch(headless=True).close()
        return True
    except Exception:
        return False


pytestmark = pytest.mark.skipif(not _browser_disponivel(), reason="Chromium do Playwright não instalado")


def test_baixa_boleto_da_pagina_local():
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        navegador = p.chromium.launch(headless=True)
        try:
            page = navegador.new_context(accept_downloads=True).new_page()
            page.goto((FIXTURES / "portal_busca.html").as_uri())
            conteudo = baixar_boleto(page, "A1", timeout_ms=5000)
        finally:
            navegador.close()
    assert conteudo.startswith(b"%PDF")


def test_codigo_inexistente_gera_falha_de_portal():
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        navegador = p.chromium.launch(headless=True)
        try:
            page = navegador.new_context(accept_downloads=True).new_page()
            page.goto((FIXTURES / "portal_busca.html").as_uri())
            with pytest.raises(FalhaPortal):
                baixar_boleto(page, "ZZ9", timeout_ms=1000)
        finally:
            navegador.close()
