<p align="center"><img src="assets/demo.gif" alt="ARA 1474 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1474 logo" width="120"></p>

# ARA 1474 — Atlas de Aglomerados Abertos

**Uma caixa de joias de aglomerados abertos reais, ordenados para a sua latitude — só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1474/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1474 cataloga doze aglomerados abertos reais — Plêiades (M45), Híades, Presépio (M44), Aglomerado Duplo, Pato Selvagem (M11), Caixa de Joias (NGC 4755), M35, Aglomerado de Ptolomeu (M7), Aglomerado Alpha Persei, Borboleta (M6), M67 e Coruja (NGC 457) — cada um com constelação, ascensão reta, declinação, distância (anos-luz), idade (Myr), número de estrelas, diâmetro angular (arcmin) e magnitude. A partir disso deriva:

- **Diâmetro linear** em anos-luz, do tamanho angular e da distância
- **Densidade estelar aproximada** (estrelas por 1.000 anos-luz cúbicos, volume esférico)
- **Melhor mês de observação**, aproximado pela oposição (ascensão reta)
- **Escore de visibilidade (0–100)** para uma latitude do observador, combinando altitude de culminação, brilho e tamanho angular
- Ranking e filtro por mínimo de estrelas e magnitude máxima

- UI "caixa de joias": grade de gemas facetadas clicáveis com painel de detalhe e controles de latitude / mínimo de estrelas que reordenam a caixa ao vivo
- Gráfico de visibilidade gerado pelo próprio código, determinístico byte a byte
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline

## Interface

![ARA 1474](assets/print.png)

## Gráfico gerado pelo próprio código

![gráfico](assets/grafico.svg)

## Rodar localmente

Sem dependências externas. Python 3, só biblioteca padrão.

```bash
./bin/ara1474 demo
./bin/ara1474 demo --lat 40 --min-stars 500
./bin/ara1474 atlas exemplo/clusters.json
./bin/ara1474 grafico assets/grafico.svg
./bin/ara1474 serve   # http://127.0.0.1:14740
make check
```

## Demo determinística

```text
ARA 1474 — Open Cluster Atlas (demo, 2026-12-18)
latitude -23.5 · ranked by visibility
- Ptolemy Cluster (M7)       Scorpius        980 ly  age   200 Myr     80 stars  ⌀   22.8 ly  best Jul  score 80.4
- Hyades                     Taurus          153 ly  age   625 Myr    300 stars  ⌀   14.7 ly  best Dec  score 76.3
- Pleiades (M45)             Taurus          444 ly  age   100 Myr   1000 stars  ⌀   14.2 ly  best Dec  score 67.5
- Jewel Box (NGC 4755)       Crux           6400 ly  age    14 Myr    100 stars  ⌀   18.6 ly  best Apr  score 53.8
12 clusters · nearest Hyades (153 ly) · youngest Jewel Box (NGC 4755) (14 Myr) · oldest M67 (4000 Myr) · widest Double Cluster (130.9 ly) · best Ptolemy Cluster (M7)
```

## Entrada de exemplo

Veja [`exemplo/clusters.json`](exemplo/clusters.json) — os doze aglomerados da demo (data de referência 2026-12-18), totalmente offline. Cada item tem `name`, `constellation`, `ra_h`, `dec_deg`, `distance_ly`, `age_myr`, `stars`, `angular_arcmin` e `magnitude`.

## API local

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1474","porta":14740}` |
| GET | `/api/demo` | atlas da demo determinística |
| POST | `/api/atlas` | analisa `{"clusters":[...],"latitude":-23.5,"min_stars":0}` |

## Testes

```bash
make test
make check   # testes + diff do gráfico byte a byte + demo + exemplo
```

Os testes cobrem os cálculos do núcleo (diâmetro, densidade, melhor mês, visibilidade), filtro/ranking, as rotas HTTP health/demo/página/POST, a paridade de chaves EN/PT/ES na página e que os três READMEs existem e se linkam.

## Privacidade

Roda só em `127.0.0.1:14740`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

Os valores de catálogo são aproximações publicadas arredondadas — distâncias, idades e contagens de estrelas de aglomerados abertos têm incertezas reais e variam entre fontes. O melhor mês é uma aproximação por oposição, e o escore de visibilidade é uma heurística simples de planejamento (altitude + brilho + tamanho); nenhum dos dois substitui planetário, efemérides atuais, clima, fase da Lua nem um céu escuro.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
