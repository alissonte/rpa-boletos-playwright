import pytest

from rpa_boletos.planilha import ler_clientes


def test_le_clientes_e_ignora_linhas_sem_codigo(tmp_path):
    csv_path = tmp_path / "clientes.csv"
    csv_path.write_text(
        "codigo,nome,supervisor,telefone\n"
        "A1,Cliente Um,Supervisor X,5511999990001\n"
        ",Sem codigo,Supervisor X,5511999990002\n"
        "A3,Cliente Tres,Supervisor Y,5511999990003\n",
        encoding="utf-8",
    )
    clientes = ler_clientes(csv_path)
    assert [c.codigo for c in clientes] == ["A1", "A3"]
    assert clientes[0].nome == "Cliente Um"


def test_rejeita_colunas_ausentes(tmp_path):
    csv_path = tmp_path / "clientes.csv"
    csv_path.write_text("codigo,nome\nA1,Cliente\n", encoding="utf-8")
    with pytest.raises(ValueError, match="Colunas ausentes"):
        ler_clientes(csv_path)


def test_rejeita_formato_que_nao_e_csv(tmp_path):
    xlsx = tmp_path / "clientes.xlsx"
    xlsx.write_bytes(b"")
    with pytest.raises(ValueError, match="Somente CSV"):
        ler_clientes(xlsx)
