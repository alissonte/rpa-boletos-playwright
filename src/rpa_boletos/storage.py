import re
from pathlib import Path


def nome_arquivo(codigo: str) -> str:
    limpo = re.sub(r"[^A-Za-z0-9_-]", "_", codigo)
    return f"boleto_{limpo}.pdf"


def salvar_pdf(conteudo: bytes, pasta: Path, codigo: str) -> Path:
    if not conteudo.startswith(b"%PDF"):
        raise ValueError(f"Conteúdo baixado não é um PDF para o código {codigo}")
    pasta.mkdir(parents=True, exist_ok=True)
    destino = pasta / nome_arquivo(codigo)
    destino.write_bytes(conteudo)
    return destino
