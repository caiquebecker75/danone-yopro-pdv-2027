#!/usr/bin/env python3
# Assets do deck a partir dos renders do Drive (PREVIA-02) e dos quadros locais das animações.
# python3 fonte/assets.py [fotos] [quadros]
import os, sys, shutil, pathlib
from PIL import Image

R = pathlib.Path(__file__).resolve().parent.parent
A = R / 'assets'
# pasta PEÇAS do job DAN001 no Drive da agência (cada máquina monta o Drive num caminho diferente)
JOB = os.environ.get('DAN001_PECAS', '')
PREV = os.path.join(JOB, '3D DISPLAY MODULAR', 'ESTUDOS', 'PREVIA-02')
QUAD = os.path.expanduser('~/Documents/DAN001-quadros')
KV = os.environ.get('KV_JPG', '')
modos = set(sys.argv[1:]) or {'fotos', 'quadros'}
if 'fotos' in modos and not os.path.isdir(PREV):
    sys.exit('defina DAN001_PECAS com a pasta PEÇAS do job DAN001 no Drive')


def r(n):
    return Image.open(os.path.join(PREV, 'DISPLAY-R02-%s.png' % n)).convert('RGB')


def salva(im, dest, maxw=1400, maxh=1250, q=88):
    dest = A / dest; dest.parent.mkdir(parents=True, exist_ok=True)
    im = im.copy(); im.thumbnail((maxw, maxh), Image.LANCZOS); im.save(dest, 'WEBP', quality=q, method=5)


def miniatura(im, dest, w=192, h=154):
    k = max(w / im.width, h / im.height); t = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    x = (t.width - w) // 2; y = (t.height - h) // 2; salva(t.crop((x, y, x + w, y + h)), dest, w, h, 82)


def fotos(pasta, nomes):
    for i, n in enumerate(nomes, 1):
        im = r(n); salva(im, 'pecas/%s/f%d.webp' % (pasta, i), 1125, 900); miniatura(im, 'pecas/%s/t%d.webp' % (pasta, i))


if 'fotos' in modos:
    (A / 'marca').mkdir(parents=True, exist_ok=True)
    for c in ('branco', 'preto'):
        shutil.copy(os.path.join(JOB, 'ESTUDOS', 'LOGOS-VETOR', 'YoPRO-%s.svg' % c), A / 'marca' / ('yopro-%s.svg' % c))
    if KV:
        salva(Image.open(KV).convert('RGB'), 'capa/kv.webp', 2400, 1400, 86)
    fotos('modulo', ['MODULO-P1-34-frente-esq', 'MODULO-P8-lateral-cambiavel', 'MODULO-P9-lateral-cambiavel-troca',
                     'MODULO-P10-close-perfil-trava', 'MODULO-P11-close-arte-produtos-aba'])
    fotos('comp', ['PAR-B6-V1-34-frente-esq', 'PAR-GEL-V1-34-frente-esq', 'ILHA-2-V1-34-frente-esq',
                   'LADO-VIRADO-V3-34-frente-dir', 'PREMIUM-V1-34-frente-esq'])
    fotos('premium', ['PREMIUM-V1-34-frente-esq', 'PREMIUM-V3-34-frente-dir', 'PREMIUM-C2-close-ponta-tela', 'PAR-GEL-C1-close-refrigerador'])
    for i, n in enumerate(['MODULO-P8-lateral-cambiavel', 'MODULO-P9-lateral-cambiavel-troca', 'MODULO-P10-close-perfil-trava',
                           'PREMIUM-C2-close-ponta-tela'], 1):
        salva(r(n), 'lat/l%d.webp' % i, 1000, 1000)
    for k, n in [('modulo', 'MODULO-P1-34-frente-esq'), ('par-b6', 'PAR-B6-V1-34-frente-esq'), ('par-gel', 'PAR-GEL-V1-34-frente-esq'), ('ilha', 'ILHA-2-V1-34-frente-esq'), ('virado', 'LADO-VIRADO-V2-frente'),
                 ('premium', 'PREMIUM-V1-34-frente-esq')]:
        im = r(n); salva(im, 'comp/%s.webp' % k, 720, 720, 84); salva(im, 'comp/%s-g.webp' % k, 1400, 1250)
    print('fotos ok')

if 'quadros' in modos:
    for seq, pasta, pre, ini in [('MONT-MODULO', 'modulo', 'm', 'm'), ('MONT-COMP', 'comp', 'm', 'm'), ('GIRO-PREMIUM', 'premium', 'g', 'g')]:
        src = os.path.join(QUAD, seq)
        if not os.path.isdir(src): print('sem quadros', seq); continue
        fs = sorted(f for f in os.listdir(src) if f.endswith('.png'))
        for j, f in enumerate(fs):
            salva(Image.open(os.path.join(src, f)).convert('RGB'), 'pecas/%s/%s%03d.webp' % (pasta, pre, j), 900, 720, 84)
        print(seq, len(fs), 'quadros')
