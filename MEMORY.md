# Memória do Bot — Mini Raquetes de Tênis

Este repositório serve como memória versionada da coleção de mini raquetes de tênis e das buscas diárias por modelos inéditos.

## Preferências de busca
- **Frequência:** diária às **12h00** (horário de Brasília — `America/Sao_Paulo`).
- **SearchAPI (1x por semana):** às **segundas-feiras**, varredura estruturada complementar enxuta (3 buscas por rodada: eBay EUA/UK recém-listados e Google Shopping Europa para Wilson RG25). De terça a domingo, apenas navegador e busca web (0 créditos).
- **Notificações:** enviar resumo todos os dias no chat, mesmo quando não houver novidades.
- **Escopo geográfico e canais:**
  - **Brasil:** Pró Spin, Mercado Livre, OLX, Enjoei, Amazon Brasil e lojas especializadas em tênis.
  - **EUA e Canadá:** Tennis Warehouse, Tennis Express, Merchant of Tennis, Yumo e lojas especializadas.
  - **Europa e Reino Unido:** Extreme Tennis, Tennispro, Tennis Warehouse Europe, Mister Tennis, Tennis-Point, All Things Tennis, Smashinn/Tradeinn e Vinted.
  - **Ásia:** RacketHaus SG, Rakuten, Mercari Japão, Yahoo Auctions Japão e lojas especializadas (com foco especial em peças promocionais raras de Yonex e Dunlop).
  - **Marketplaces globais:** eBay, Facebook Marketplace, Mercari, Poshmark e afins.

## Regras de filtragem
- **Incluir:** mini raquetes colecionáveis (~20 a 26 cm / 8" a 10") com cordas e grip reais, réplicas oficiais de linhas de marcas ou torneios Grand Slam.
- **Excluir:**
  - Modelos, gerações e pinturas já presentes em `data/collection.json`.
  - Chaveiros (`keyrings`/`keychains`), pingentes e miniaturas 1:12 de casa de boneca.
  - Mini raquetes de padel, pickleball, badminton ou tênis de mesa.
  - Mini bolsas/raqueteiras.
  - Raquetes infantis/juniores jogáveis (17" a 26").
- **Conferência visual obrigatória:** quando um anúncio for de uma linha já existente na coleção (ex.: Babolat Pure Strike/Pure Drive/Pure Aero, Head Speed/Extreme/Boom/Radical/Prestige, Wilson Roland Garros, Tecnifibre, Dunlop, Solinco, US Open), **nunca confiar apenas na cor escrita no título da loja** — sempre comparar a foto do anúncio com a foto salva em `photos/`.

## Estrutura dos dados
- `data/collection.json` — catálogo oficial das mini raquetes da coleção.
- `data/wishlist.json` — modelos prioritários para monitorar reposição de estoque e ofertas.
- `data/offers-history.json` — histórico de ofertas já encontradas e reportadas (evita repetição diária).
- `photos/` — fotos reais da coleção (ou foto de referência temporária enquanto a compra está em trânsito).
- `scripts/generate_readme.py` — regenera o `README.md` a partir dos arquivos em `data/`.

## Sincronização
Sempre que houver nova compra, foto atualizada, alteração na lista de desejos ou nova oferta encontrada na rotina diária:
1. Atualizar os arquivos em `data/` (e `photos/`, se houver foto nova).
2. Executar `python3 scripts/generate_readme.py`.
3. Fazer commit e push para `main` em `caiquecastro/tennis-mini-rackets`.
