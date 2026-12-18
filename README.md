# YoPRO × 75 LAB · Danone PDV 2027

Apresentação da 75 LAB para o PDV de YoPRO (job DAN001): uma tela por peça, com montagem quadro a quadro, giro arrastável e fotos dos renders.

## Telas (22)
1 Capa · 2 Quem é a 75 LAB · 3 O desafio · 4 O módulo YoPRO (montagem + fotos) · 5 Lateral cambiável ·
6 O display que ganha partes (montagem da composição + fotos) · 7 Seis configurações, do low ao premium ·
8 Ilha premium (giro 360 + fotos) · 9 Kit de gôndola (testeira expansiva animada, régua, wobbler, stopper, precificadores) ·
10 Display de balcão em papelão · 11 Clusters · 12 Tecnologia (AR, rastreio, app de campo) ·
13 a 22 Por que a 75 LAB: capa do capítulo, propósito, diferencial, vantagens, números, clientes, cases, depoimento e vídeos, próximos passos, fale com a gente.

## Como montar
- `python3 fonte/telas.py` gera as telas em `src/` (textos e listas ficam no script; a tela 2 é editada direto em `src/s02-75lab.html`).
- `DAN001_PECAS="<pasta PEÇAS do job no Drive>" KV_JPG=fonte/kv-yopro.jpg python3 fonte/assets.py fotos quadros` gera os assets
  a partir dos renders da PREVIA-02 e dos quadros locais das animações (`~/Documents/DAN001-quadros`).
- `python3 fonte/agencia.py` refaz as telas 13 a 22 (parte da agência) a partir do deck institucional publicado: HTML igual, CSS isolado em `.tela.ag` (`src/agencia.css`), JS em `src/agencia.js`, assets em `assets/agencia/`.
- `python3 fonte/build.py` monta `index.html`, `assets/deck.*` e `versao.txt` e confere travessão.
- Tema YoPRO em `src/yopro.css` (preto, branco e o vermelho do KV, #FC3030).

## Fontes
- Renders, animações e peças leves: pasta `01. CRIAÇÃO/PEÇAS/` do job DAN001 no Drive da 75 LAB (scripts em `_SCRIPTS/`).
- Capa e artes das peças leves: `PEÇAS/ESTUDOS/` (arquivos do diretor de criação).
