#!/usr/bin/env python3
# Telas da agência (Por que a 75 LAB): copia de um deck publicado da 75 LAB as telas 31 a 40, iguais,
# com o CSS delas isolado em .tela.ag (classes com prefixo ag-) para não conflitar com o tema YoPRO.
# Gera src/s11..s20-*.html, src/agencia.css, src/agencia.js, os ícones no shell e baixa os assets para assets/agencia/.
# Rodar da raiz: AGENCIA_DECK=<endereço do deck de origem> python3 fonte/agencia.py   (depois: python3 fonte/build.py)
import os, sys, pathlib, re, urllib.parse, urllib.request

R = pathlib.Path(__file__).resolve().parent.parent
S = R / 'src'
DECK = os.environ.get('AGENCIA_DECK', '')
if not DECK:
    sys.exit('defina AGENCIA_DECK com o endereço do deck publicado de onde vêm as telas da agência')
DECK = DECK.split('#')[0].rstrip('/') + '/'
PRIMEIRA, ULTIMA = 31, 40
CAP = 'Por que a 75 LAB'


def baixa(u):
    with urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'deck-build'})) as r:
        return r.read()


pagina = baixa(DECK).decode('utf-8')
CSS = [urllib.parse.urljoin(DECK, h.split('?')[0]) for h in re.findall(r'<link rel="stylesheet" href="([^"]+)"', pagina)
       if not h.startswith('http')]
LIB = urllib.parse.urljoin(DECK, re.search(r'href="(\.\./[^/"]+/assets/)deck\.css', pagina).group(1))
PASTA_LIB = re.escape(re.search(r'href="(\.\./[^/"]+/assets/)deck\.css', pagina).group(1))

# ------------------------------------------------------------------ telas
inicios = [m.start() for m in re.finditer(r'<section[^>]*class="tela', pagina)]
secoes = [pagina[a:pagina.index('</section>', a) + len('</section>')] for a in inicios][PRIMEIRA - 1:ULTIMA]
assert len(secoes) == ULTIMA - PRIMEIRA + 1, len(secoes)
classes = set()
for s in secoes:
    for m in re.finditer(r'class="([^"]*)"', s):
        classes.update(m.group(1).split())
ids = set(re.findall(r'id="([^"]*)"', '\n'.join(secoes)))
MANTEM = {'tela', 'anima', 'd1', 'd2', 'd3', 'd4', 'd5', 'on', 'ativa'}
REN = (classes | {'miolo'}) - MANTEM                      # classes que ganham o prefixo ag-
ESTADO = {'ativa', 'on', 'feito', 'tocando'}               # classes que o JS liga e desliga
NA_TELA = {'ag-' + c for c in classes if c.startswith('s-')} | {'ag-n'}


def renomeia_attr(m):
    return 'class="%s"' % ' '.join(('ag-' + c) if c in REN else c for c in m.group(1).split())


# ------------------------------------------------------------------ CSS: só as regras dessas telas, isoladas em .tela.ag
def sem_comentario(s):
    return re.sub(r'/\*.*?\*/', '', s, flags=re.S)


def blocos(s):
    itens, i, n = [], 0, len(s)
    while i < n:
        j = s.find('{', i)
        if j < 0:
            break
        pre, d, k = s[i:j].strip(), 0, j
        while k < n:
            c = s[k]
            if c in '"\'':
                k += 1
                while k < n and s[k] != c:
                    k += 2 if s[k] == '\\' else 1
            elif c == '{':
                d += 1
            elif c == '}':
                d -= 1
                if d == 0:
                    break
            k += 1
        corpo = s[j + 1:k]
        if pre.startswith(('@media', '@supports')):
            itens.append(('at', pre, blocos(corpo)))
        elif pre.startswith('@'):
            itens.append(('raw', pre, corpo))
        else:
            itens.append(('rule', pre, corpo))
        i = k + 1
    return itens


def parte(sel):
    out, d, cur = [], 0, ''
    for c in sel:
        d += c in '([' and 1 or (-1 if c in ')]' else 0)
        if c == ',' and d == 0:
            out.append(cur.strip()); cur = ''
        else:
            cur += c
    out.append(cur.strip())
    return [x for x in out if x]


FORA = re.compile(r'(#(stage|topo|rodape|wrap|sumario|caixa|cursor|anel|prog|wipe)\b)|(^|[\s>+~,(])(html|body)\b|\.pdf\b|\.tem-mouse\b|\.cel\b')


def serve(sel):
    if sel.startswith(':root'):
        return True
    if FORA.search(sel):
        return False
    limpo = re.sub(r'\[[^\]]*\]', '', sel)
    cs = re.findall(r'\.(-?[_a-zA-Z][\w-]*)', limpo)
    ii = re.findall(r'#([\w-]+)', limpo)
    return all(c in classes or c in ESTADO or c == 'miolo' for c in cs) and all(x in ids for x in ii)


def escopo(sel):
    if sel.startswith(':root'):
        return '.tela.ag'
    for c in sorted(REN, key=len, reverse=True):
        sel = re.sub(r'\.' + re.escape(c) + r'(?![\w-])', '.ag-' + c, sel)
    m = re.match(r'[^\s>+~]+', sel)
    pri = m.group(0) if m else ''
    if re.match(r'\.tela(?![\w-])', sel):
        return '.tela.ag' + sel[5:]
    toca = set(re.findall(r'\.([\w-]+)', pri))
    if pri.startswith('[data-tema') or toca & (NA_TELA | {'ativa'}):
        return '.tela.ag' + sel
    return '.tela.ag ' + sel


quadros = {}
usados = set()


def corpo_ok(c):
    """renomeia só os nomes de @keyframes que aparecem em animation/animation-name"""
    def nome(m):
        if m.group(1) in quadros:
            usados.add(m.group(1)); return 'ag-' + m.group(1)
        return m.group(1)
    def decl(m):
        return m.group(1) + re.sub(r'(?<![\w-])([A-Za-z_][\w-]*)(?![\w-])', nome, m.group(2))
    return re.sub(r'(animation(?:-name)?\s*:)([^;}]*)', decl, c)


def gera(itens):
    out = []
    for tipo, pre, corpo in itens:
        if tipo == 'raw':
            continue
        if tipo == 'at':
            if 'max-width' in pre:                     # layout retrato do deck de origem: o YoPRO tem o seu
                continue
            dentro = gera(corpo)
            if dentro:
                out.append(pre + '{' + ''.join(dentro) + '}')
            continue
        sels = [escopo(x) for x in parte(pre) if serve(x)]
        if not sels:
            continue
        if sels == ['.tela.ag'] and pre.startswith('.tela'):
            continue                                   # visibilidade e transição ficam com o deck YoPRO
        c = corpo.strip()
        if pre.startswith(':root'):
            c = re.sub(r'--m[xy]:[^;]*;?', '', c)       # o brilho segue o mouse do palco YoPRO
            c = re.sub(r'--yp[\w-]*:[^;]*;?', '', c)   # cores de marca do deck de origem: não usadas aqui
        if re.fullmatch(r'\.tela\.ag\.ativa', sels[0] if len(sels) == 1 else ''):
            continue
        out.append(','.join(sels) + '{' + corpo_ok(c) + '}')
    return out


todos = []
for u in CSS:
    t = sem_comentario(baixa(u).decode('utf-8'))
    t = re.sub(r'@import[^;]*;', '', t)
    it = blocos(t)
    for tipo, pre, corpo in it:
        if tipo == 'raw' and pre.startswith('@keyframes'):
            quadros[pre.split()[1]] = corpo
    todos += it
regras = gera(todos)
_usa = set(re.findall(r'var\((--[\w-]+)', '\n'.join(regras)))
_usa |= set(re.findall(r'var\((--[\w-]+)', ' '.join(re.findall(r'--[\w-]+:([^;]*)', '\n'.join(regras)))))


def _raiz(r):
    if not r.startswith('.tela.ag{--'):
        return r
    ds = [d for d in re.findall(r'(--[\w-]+:[^;}]*)', r) if d.split(':')[0] in _usa]
    return ('.tela.ag{' + ';'.join(ds) + '}') if ds else ''


regras = [x for x in map(_raiz, regras) if x and x != '.tela.ag{}']
kf = ['@keyframes ag-%s{%s}' % (k, quadros[k]) for k in sorted(usados)]
base = ('.tela.ag{font-family:var(--corpo);-webkit-font-smoothing:antialiased}\n'
        '.tela.ag::before{background:none}\n'
        '.tela.ag .marcas{z-index:6}\n'
)
(S / 'agencia.css').write_text('/* telas da agência (Por que a 75 LAB), isoladas em .tela.ag */\n' + base + '\n'.join(regras + kf) + '\n', encoding='utf-8')

# ------------------------------------------------------------------ assets
assets = set()


def troca_asset(m):
    p = m.group(1).split('?')[0]; assets.add(p); return 'assets/agencia/' + p


# ------------------------------------------------------------------ HTML
MARCA_C = ('<div class="marcas"><div class="par"><img class="yp" src="assets/marca/yopro-preto.svg" alt="YoPRO">'
           '<span class="x">×</span><img class="lab" src="assets/logos/logo-preto.png" alt="75 LAB"></div></div>')
MARCA_E = ('<div class="marcas"><div class="par"><img class="yp" src="assets/marca/yopro-branco.svg" alt="YoPRO">'
           '<span class="x">×</span><img class="lab" src="assets/logos/logo-branco.svg" alt="75 LAB"></div></div>')
CAPS = [('01', 'Abertura'), ('02', 'O display modular'), ('03', 'Peças de apoio'), ('04', 'Cada PDV conta'), ('05', CAP)]
TRILHA = ('<div class="trilha-cap anima d4" data-atual="05">'
          + ''.join('<span data-c="%s" data-capn="%s" class="%s">%s<b>%s</b></span>' % (n, t, 'on' if n == '05' else 'feito', n, t) for n, t in CAPS) + '</div>')
TEXTO = [
    (re.compile(r'<div class="trilha-cap[^"]*"[^>]*>.*?</div>', re.S), TRILHA),
    (re.compile(r'(<b>Próximos passos</b> · )[^<]*'), r'\1YoPRO × 75 LAB'),
    ('Ajustes finais das 10 peças e amostras físicas dos produtos.', 'Ajustes finais das peças e amostras físicas dos produtos.'),
    (re.compile(r'<a class="botao cheio seta" href="https://wa\.me/[^"]*"[^>]*>Fale conosco no WhatsApp</a>'),
     '<a class="botao cheio seta" href="mailto:contato@75lab.com.br?subject=Danone%20PDV%202027%20%C2%B7%20YoPRO" data-cursor="Escrever">Fale conosco por e-mail</a>'),
    (re.compile(r'<a href="https://wa\.me/5511986765634"[^>]*><svg class="ic"><use href="#i-chat"/></svg>11 98676-5634</a>'),
     '<a href="tel:+551150267313" data-cursor="Ligar"><svg class="ic"><use href="#i-fone"/></svg>11 5026-7313</a>'),
    (re.compile(r'75 LAB Estratégia, Design e Produção Ltda · CNPJ 55\.470\.982/0001-77 · [^<]*'),
     '75 LAB Estratégia, Design e Produção Ltda. · CNPJ 55.470.982/0001-77 · Av. das Nações Unidas, 12.901, 12º andar · São Paulo · SP · '
     'CEP 04578-910 · (11) 5026-7313 · contato@75lab.com.br · 75lab.com.br'),
    (re.compile(r'<div class="bid">[^<]*</div>'), '<div class="bid">YoPRO · Danone PDV 2027 · dezembro de 2026</div>'),
    ('data-ir="capa"', 'data-ir="0"'),
    ('—', ','), ('–', '-'),
]
ROTEIRO = {
    'cap-75lab': 'Para fechar, por que a 75 LAB: quem somos, as provas do que já fizemos e o próximo passo com YoPRO.',
    'proposito': 'Nosso propósito é transformar intenção em realidade no ponto de venda. A 75 LAB nasceu do encontro entre varejo e indústria, e os sócios defendem isso em público, na Propmark e na Giro News.',
    'diferencial': 'Não somos uma agência tradicional, somos uma aceleradora de trade: da intenção à execução, com a equipe certa para cada desafio e prova acima de promessa.',
    'vantagens': 'Oito motivos para a 75 LAB estar no corredor: arte e engenharia na mesma casa, custo por peça otimizado, três orçamentos sem markup oculto, realidade aumentada, auditoria com QR, sistema próprio, peça que se repõe e sócios dos dois lados do balcão.',
    'numeros': 'Os números da nossa operação nos últimos doze meses, medidos no nosso sistema de gestão: entregas, jobs, clientes e prazos.',
    'clientes': 'Já estamos nos corredores: marcas do canal alimentar e do varejo especializado que negociam com os mesmos compradores.',
    'cases-pdv': 'Alguns cases de ponto de venda feitos pela 75 LAB, de displays sazonais a pontas de gôndola e enxovais completos.',
    'depoimento': 'Quem já viveu um cronograma com a gente conta como foi, e os vídeos mostram projetos da 75 LAB saindo do papel.',
    'proximos-passos': 'Os próximos passos: validar prioridades, aprovar as peças, definir o piloto e receber a proposta.',
    'fale': 'Ideia boa é a que acontece na loja. Estes são os nossos contatos para seguir com YoPRO.',
}
NOMES = ['agencia-capa', 'proposito', 'diferencial', 'vantagens', 'numeros', 'clientes', 'cases', 'depoimento', 'proximos', 'fale']

for p in S.glob('s1[1-9]-*.html'):
    p.unlink()
for p in S.glob('s20-*.html'):
    p.unlink()
for k, (sec, nome) in enumerate(zip(secoes, NOMES)):
    abre = re.match(r'<section[^>]*>', sec).group(0)
    miolo = sec[len(abre):-len('</section>')]
    cl = re.search(r'class="([^"]*)"', abre).group(1).split()
    tema = re.search(r'data-tema="([^"]*)"', abre).group(1)
    titulo = re.search(r'data-titulo="([^"]*)"', abre).group(1)
    ident = (re.search(r'id="([^"]*)"', abre) or [None, None])[1]
    chave = ident or ('numeros' if 's-num' in cl else 'clientes' if 's-cli2' in cl else 'fale')
    extra = ['ag'] + (['q-tema-escuro'] if tema == 'escuro' else []) + (['cap'] if 's-cap' in cl else [])
    cls = ' '.join(['tela'] + extra + [('ag-' + c) if c in REN else c for c in cl if c != 'tela'])
    for a, b in TEXTO:
        miolo = a.sub(b, miolo) if hasattr(a, 'sub') else miolo.replace(a, b)
    miolo = re.sub(r'class="([^"]*)"', renomeia_attr, miolo)
    miolo = re.sub(PASTA_LIB + r'([^"\s)]+)', troca_asset, miolo)
    miolo = miolo.replace('href="#i-', 'href="#ag-i-')
    fora = [m.group(0) for m in re.finditer(r'<(\w+)[^>]*class="[^"]*\bag-sangra\b[^"]*"[^>]*>.*?</\1>', miolo, re.S)]
    for f in fora:                                     # o que sangra fica fora do miolo, como no deck de origem
        miolo = miolo.replace(f, '', 1)
    sangra = ''.join(fora)
    html = ('\n  <!-- %02d · %s (telas da agência) -->\n  <section class="%s"%s data-tema="%s" data-titulo="%s" data-capitulo="%s">\n    %s\n    %s'
            '<div class="ag-miolo">%s</div>\n    <aside class="roteiro" hidden>%s</aside>\n  </section>\n') % (
        11 + k, titulo, cls, (' id="%s"' % ident) if ident else '', tema, titulo, CAP,
        MARCA_E if tema == 'escuro' else MARCA_C, sangra, miolo.strip(), ROTEIRO[chave])
    (S / ('s%02d-%s.html' % (11 + k, nome))).write_text(html, encoding='utf-8')

# ------------------------------------------------------------------ ícones (traço reto do deck de origem) com prefixo ag-
usados_ic = set(re.findall(r'href="#(i-[\w-]+)"', '\n'.join(secoes)))
simb = ''.join(re.sub(r'id="(i-[\w-]+)"', r'id="ag-\1"', m.group(0)) for m in re.finditer(r'<symbol id="(i-[\w-]+)"[^>]*>.*?</symbol>', pagina, re.S)
               if m.group(1) in usados_ic)
sh = (S / 'shell.html').read_text(encoding='utf-8')
sh = re.sub(r'\n?<!-- agencia:icones -->.*?<!-- /agencia:icones -->', '', sh, flags=re.S)
sh = sh.replace('</svg>\n<div id="wrap">', '<!-- agencia:icones -->%s<!-- /agencia:icones -->\n</svg>\n<div id="wrap">' % simb, 1)
(S / 'shell.html').write_text(sh, encoding='utf-8')

# ------------------------------------------------------------------ assets
for p in sorted(assets):
    dst = R / 'assets' / 'agencia' / p
    if not dst.exists():
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_bytes(baixa(LIB + p))
print('telas da agência', len(secoes), '· regras CSS', len(regras), '· keyframes', len(kf), '· assets', len(assets), '· ícones', len(usados_ic))
