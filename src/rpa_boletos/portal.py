from pathlib import Path

from playwright.sync_api import Page
from playwright.sync_api import TimeoutError as PlaywrightTimeout

# Seletores genéricos. Ajuste ao portal real antes de usar.
SEL_USUARIO = "input[name='usuario']"
SEL_SENHA = "input[name='senha']"
SEL_ENTRAR = "button[type='submit']"
SEL_ERRO_LOGIN = "#erro-login"
SEL_BUSCA = "input[name='busca']"
SEL_BOTAO_BUSCAR = "button#buscar"
SEL_LINK_BOLETO = "a.boleto[data-codigo='{codigo}']"


class FalhaPortal(Exception):
    pass


def fazer_login(page: Page, portal_url: str, usuario: str, senha: str, timeout_ms: int) -> None:
    page.goto(portal_url, timeout=timeout_ms)
    page.fill(SEL_USUARIO, usuario)
    page.fill(SEL_SENHA, senha)
    page.click(SEL_ENTRAR)
    page.wait_for_load_state("networkidle", timeout=timeout_ms)
    if page.locator(SEL_ERRO_LOGIN).count():
        raise FalhaPortal("Login recusado pelo portal")


def baixar_boleto(page: Page, codigo: str, timeout_ms: int) -> bytes:
    page.fill(SEL_BUSCA, codigo)
    page.click(SEL_BOTAO_BUSCAR)
    link = page.locator(SEL_LINK_BOLETO.format(codigo=codigo))
    try:
        with page.expect_download(timeout=timeout_ms) as info:
            link.first.click()
        download = info.value
    except PlaywrightTimeout:
        raise FalhaPortal(f"Boleto não encontrado para o código {codigo}")
    return Path(download.path()).read_bytes()
