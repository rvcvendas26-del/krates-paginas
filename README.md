# Krates · páginas de busca

Páginas de venda da Krates (uniformes bordados) por produto e por bairro/cidade, no ar em https://uniformes.krates.com.br

- Gerador: `gerador/build.py` (textos em `gerador/dados.py`, lugares em `gerador/lugares.py`).
- Ritmo de páginas novas por dia: `gerador/ritmo.json` ([data, quantidade]). Para pausar, acrescente `["AAAA-MM-DD", 0]`.
- O GitHub Actions roda todo dia às 3h41 (Brasília), publica as páginas do dia e avisa o IndexNow.
