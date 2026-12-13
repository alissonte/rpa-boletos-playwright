import pytest

from rpa_boletos.storage import nome_arquivo, salvar_pdf


def test_nome_arquivo_remove_caracteres_perigosos():
    assert nome_arquivo("A/1 2..x") == "boleto_A_1_2__x.pdf"


def test_salva_pdf_valido(tmp_path):
    destino = salvar_pdf(b"%PDF-1.4\n%%EOF", tmp_path / "saida", "A1")
    assert destino.name == "boleto_A1.pdf"
    assert destino.read_bytes().startswith(b"%PDF")


def test_rejeita_conteudo_que_nao_e_pdf(tmp_path):
    with pytest.raises(ValueError, match="não é um PDF"):
        salvar_pdf(b"<html>erro</html>", tmp_path, "A1")
