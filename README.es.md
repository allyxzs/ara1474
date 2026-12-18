<p align="center"><img src="assets/demo.gif" alt="ARA 1474 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1474 logo" width="120"></p>

# ARA 1474 — Atlas de Cúmulos Abiertos

**Un joyero de cúmulos abiertos reales, ordenados para tu latitud — solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1474/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1474 cataloga doce cúmulos abiertos reales — Pléyades (M45), Híades, Pesebre (M44), Doble Cúmulo, Pato Salvaje (M11), Joyero (NGC 4755), M35, Cúmulo de Ptolomeo (M7), Cúmulo Alpha Persei, Mariposa (M6), M67 y Búho (NGC 457) — cada uno con constelación, ascensión recta, declinación, distancia (años luz), edad (Myr), número de estrellas, diámetro angular (arcmin) y magnitud. A partir de eso deriva:

- **Diámetro lineal** en años luz, desde el tamaño angular y la distancia
- **Densidad estelar aproximada** (estrellas por 1.000 años luz cúbicos, volumen esférico)
- **Mejor mes de observación**, aproximado por la oposición (ascensión recta)
- **Puntuación de visibilidad (0–100)** para una latitud del observador, combinando altitud de culminación, brillo y tamaño angular
- Clasificación y filtro por mínimo de estrellas y magnitud máxima

- UI "joyero": cuadrícula de gemas facetadas clicables con panel de detalle y controles de latitud / mínimo de estrellas que reordenan el joyero en vivo
- Gráfico de visibilidad generado por el propio código, determinista byte a byte
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión

## Interfaz

![ARA 1474](assets/print.png)

## Gráfico generado por el propio código

![gráfico](assets/grafico.svg)

## Ejecutar localmente

Sin dependencias externas. Python 3, solo biblioteca estándar.

```bash
./bin/ara1474 demo
./bin/ara1474 demo --lat 40 --min-stars 500
./bin/ara1474 atlas exemplo/clusters.json
./bin/ara1474 grafico assets/grafico.svg
./bin/ara1474 serve   # http://127.0.0.1:14740
make check
```

## Demo determinista

```text
ARA 1474 — Open Cluster Atlas (demo, 2026-12-18)
latitude -23.5 · ranked by visibility
- Ptolemy Cluster (M7)       Scorpius        980 ly  age   200 Myr     80 stars  ⌀   22.8 ly  best Jul  score 80.4
- Hyades                     Taurus          153 ly  age   625 Myr    300 stars  ⌀   14.7 ly  best Dec  score 76.3
- Pleiades (M45)             Taurus          444 ly  age   100 Myr   1000 stars  ⌀   14.2 ly  best Dec  score 67.5
- Jewel Box (NGC 4755)       Crux           6400 ly  age    14 Myr    100 stars  ⌀   18.6 ly  best Apr  score 53.8
12 clusters · nearest Hyades (153 ly) · youngest Jewel Box (NGC 4755) (14 Myr) · oldest M67 (4000 Myr) · widest Double Cluster (130.9 ly) · best Ptolemy Cluster (M7)
```

## Entrada de ejemplo

Consulta [`exemplo/clusters.json`](exemplo/clusters.json) — los doce cúmulos de la demo (fecha de referencia 2026-12-18), totalmente sin conexión. Cada elemento tiene `name`, `constellation`, `ra_h`, `dec_deg`, `distance_ly`, `age_myr`, `stars`, `angular_arcmin` y `magnitude`.

## API local

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1474","porta":14740}` |
| GET | `/api/demo` | atlas de la demo determinista |
| POST | `/api/atlas` | analiza `{"clusters":[...],"latitude":-23.5,"min_stars":0}` |

## Pruebas

```bash
make test
make check   # pruebas + diff del gráfico byte a byte + demo + ejemplo
```

Las pruebas cubren los cálculos del núcleo (diámetro, densidad, mejor mes, visibilidad), filtro/clasificación, las rutas HTTP health/demo/página/POST, la paridad de claves EN/PT/ES en la página y que los tres READMEs existen y se enlazan.

## Privacidad

Funciona solo en `127.0.0.1:14740`, sin conexión, sin telemetría, sin CDN y sin nube. Tus datos nunca salen de tu máquina. La interfaz es trilingüe (EN predeterminado, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Los valores de catálogo son aproximaciones publicadas redondeadas — distancias, edades y recuentos de estrellas de los cúmulos abiertos tienen incertidumbres reales y varían entre fuentes. El mejor mes es una aproximación por oposición, y la puntuación de visibilidad es una heurística sencilla de planificación (altitud + brillo + tamaño); ninguna sustituye un planetario, efemérides actuales, el clima, la fase lunar ni un cielo oscuro.

## Licencia

MIT © 2026 allyxzs. Consulta [LICENSE](LICENSE).
