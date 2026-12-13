import os
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Config:
    portal_url: str
    portal_usuario: str
    portal_senha: str
    planilha: Path
    saida: Path
    headless: bool
    timeout_ms: int


def _obrigatoria(nome: str) -> str:
    valor = os.environ.get(nome, "").strip()
    if not valor:
        raise RuntimeError(f"Variável obrigatória ausente: {nome}")
    return valor


def carregar_config() -> Config:
    return Config(
        portal_url=_obrigatoria("PORTAL_URL"),
        portal_usuario=_obrigatoria("PORTAL_USUARIO"),
        portal_senha=_obrigatoria("PORTAL_SENHA"),
        planilha=Path(os.environ.get("PLANILHA_CLIENTES", "data/clientes.csv")),
        saida=Path(os.environ.get("PASTA_SAIDA", "saida")),
        headless=os.environ.get("HEADLESS", "true").lower() == "true",
        timeout_ms=int(os.environ.get("TIMEOUT_MS", "15000")),
    )
