import json
import logging
import sys
from datetime import datetime

from playwright.sync_api import sync_playwright

from .config import carregar_config
from .planilha import ler_clientes
from .portal import FalhaPortal, baixar_boleto, fazer_login
from .storage import salvar_pdf

log = logging.getLogger("rpa_boletos")


def executar() -> int:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    cfg = carregar_config()
    clientes = ler_clientes(cfg.planilha)
    log.info("%d clientes na planilha", len(clientes))

    resultados = []
    with sync_playwright() as p:
        navegador = p.chromium.launch(headless=cfg.headless)
        try:
            contexto = navegador.new_context(accept_downloads=True)
            page = contexto.new_page()
            fazer_login(page, cfg.portal_url, cfg.portal_usuario, cfg.portal_senha, cfg.timeout_ms)
            for cliente in clientes:
                try:
                    pdf = baixar_boleto(page, cliente.codigo, cfg.timeout_ms)
                    destino = salvar_pdf(pdf, cfg.saida, cliente.codigo)
                    resultados.append({"codigo": cliente.codigo, "status": "ok", "arquivo": str(destino)})
                    log.info("Boleto salvo para %s", cliente.codigo)
                except (FalhaPortal, ValueError) as erro:
                    resultados.append({"codigo": cliente.codigo, "status": "erro", "motivo": str(erro)})
                    log.warning("Falha em %s: %s", cliente.codigo, erro)
        finally:
            navegador.close()

    cfg.saida.mkdir(parents=True, exist_ok=True)
    relatorio = {
        "gerado_em": datetime.now().isoformat(timespec="seconds"),
        "total": len(resultados),
        "ok": sum(1 for r in resultados if r["status"] == "ok"),
        "erros": sum(1 for r in resultados if r["status"] == "erro"),
        "itens": resultados,
    }
    (cfg.saida / "relatorio.json").write_text(json.dumps(relatorio, ensure_ascii=False, indent=2), encoding="utf-8")
    log.info("Relatório: %d ok, %d erros", relatorio["ok"], relatorio["erros"])
    return 1 if relatorio["erros"] else 0


if __name__ == "__main__":
    sys.exit(executar())
