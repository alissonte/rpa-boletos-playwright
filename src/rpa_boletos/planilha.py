import csv
from dataclasses import dataclass
from pathlib import Path

COLUNAS = ("codigo", "nome", "supervisor", "telefone")


@dataclass(frozen=True)
class Cliente:
    codigo: str
    nome: str
    supervisor: str
    telefone: str


def ler_clientes(caminho: Path) -> list[Cliente]:
    if caminho.suffix.lower() != ".csv":
        raise ValueError("Somente CSV nesta versão. Exporte a planilha como CSV.")
    with caminho.open(newline="", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)
        faltando = set(COLUNAS) - set(leitor.fieldnames or [])
        if faltando:
            raise ValueError(f"Colunas ausentes no CSV: {sorted(faltando)}")
        clientes = []
        for linha in leitor:
            codigo = (linha["codigo"] or "").strip()
            if not codigo:
                continue
            clientes.append(
                Cliente(
                    codigo=codigo,
                    nome=(linha["nome"] or "").strip(),
                    supervisor=(linha["supervisor"] or "").strip(),
                    telefone=(linha["telefone"] or "").strip(),
                )
            )
    return clientes
