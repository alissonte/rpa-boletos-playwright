# RPA de boletos com Python e Playwright

Robô que lê uma lista de clientes em CSV, faz login em um portal de cobrança, localiza o boleto de cada cliente, baixa o PDF e gera um relatório com o resultado de cada item.

## Fluxo

1. Lê `data/clientes.csv` (colunas: `codigo`, `nome`, `supervisor`, `telefone`).
2. Abre o portal com Chromium (Playwright) e faz login com as credenciais do `.env`.
3. Para cada cliente, pesquisa pelo código, baixa o boleto em PDF e valida se o arquivo é PDF.
4. Salva em `saida/boleto_<codigo>.pdf` e grava `saida/relatorio.json` com o status de cada item.

Itens com falha não param o lote. O processo termina com código 1 se houver erros, para o agendador perceber.

## Configuração do portal

Os seletores do portal ficam em `src/rpa_boletos/portal.py`, no topo do arquivo. O projeto vem com seletores genéricos, e eles precisam ser ajustados ao portal real antes de uso. Não há acesso a nenhum portal específico neste repositório.

## Como executar

Com Docker, a partir da pasta `infra`:

```
cp .env.example .env        # preencher as credenciais
docker compose run --rm rpa
docker compose run --rm test
```

Localmente, com Python 3.11+:

```
pip install -r requirements.txt
playwright install chromium
export PYTHONPATH=src
python -m rpa_boletos.main
pytest -q
```

## Limitações

- Envio dos boletos por WhatsApp não está incluído. O relatório é o ponto de saída.
- Só CSV nesta versão. Exporte a planilha como CSV antes de rodar.
- Credenciais só pelo `.env` ou variáveis de ambiente. Nunca versionar o `.env`.
- Dados pessoais dos clientes: tratar conforme a LGPD e não expor a pasta `saida` publicamente.
