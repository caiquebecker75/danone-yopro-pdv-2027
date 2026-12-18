#!/usr/bin/env python3
# Gera as telas do deck YoPRO × 75 LAB em src/ (rodar da raiz: python3 fonte/telas.py && python3 fonte/build.py)
import pathlib
R = pathlib.Path(__file__).resolve().parent.parent
S = R / 'src'
MARCAS = ('<div class="marcas"><div class="par"><img class="yp" src="assets/marca/yopro-branco.svg" alt="YoPRO">'
          '<span class="x">×</span><img class="lab" src="assets/logos/logo-branco.svg" alt="75 LAB"></div></div>')
SETA = '<svg viewBox="0 0 24 24"><path d="M4 12h16M8 8l-4 4 4 4M16 8l4 4-4 4"/></svg>'


def tela(nome, html):
    (S / nome).write_text(html.replace('__MARCAS__', MARCAS), encoding='utf-8')


def fotos(pasta, itens):
    out = []
    for i, alt in enumerate(itens, 1):
        out.append('<button class="m6-th%s" data-src="assets/pecas/%s/f%d.webp"><img src="assets/pecas/%s/t%d.webp" alt="%s" loading="lazy"></button>'
                   % (' on' if i == 1 else '', pasta, i, pasta, i, alt))
    return '<div class="m6-fotos">' + ''.join(out) + '</div>'


def etapas(n, lista):
    bts = ''.join('<button style="--x:%.4f" data-t="%.4f">%s</button>' % (t, t, nome) for nome, t in lista)
    return ('<div class="m6-mont"><button class="m6-play" aria-label="Montar"><svg viewBox="0 0 24 24"><path d="M7 4l13 8-13 8z"/></svg>'
            '<span>Montar</span></button><div class="m6-trilho"><input type="range" min="0" max="%d" value="%d" aria-label="Linha do tempo da montagem">'
            '<div class="m6-et">%s</div></div></div>' % (n - 1, n - 1, bts))


def dl(pares):
    return '<dl class="m6-dl anima d3">' + ''.join('<dt>%s</dt><dd>%s</dd>' % p for p in pares) + '</dl>'


# 01 · capa (arte de capa do usuário, ESTUDOS/CAPA.psd)
tela('s01-capa.html', '''
  <!-- 01 · capa: Danone PDV 2027 -->
  <section class="tela escuro yc yc2" data-titulo="Capa" data-capitulo="Abertura">
    <div class="yc-fundo" role="img" aria-label="Linha YoPRO em academia, com o logo YoPRO na vertical"></div>
    __MARCAS__
    <div class="yc-txt">
      <span class="eyebrow anima">75LAB · Planejamento estratégico 2027</span>
      <h1 class="anima d1">Danone<br><em>PDV 2027</em></h1>
      <p class="lead anima d2">Sistema inteligente de trade marketing e ponto de venda: transformar materiais físicos em um ecossistema <b>modular, rastreável e orientado por dados</b>.</p>
      <p class="yc-fluxo anima d3">Estratégia <i>→</i> Design <i>→</i> Tecnologia <i>→</i> Execução</p>
      <div class="yc-acoes anima d3"><button class="botao ouro seta" data-ir="1">Começar</button></div>
    </div>
    <aside class="roteiro" hidden>Esta é a proposta da 75 LAB para o PDV da Danone em 2027, começando por YoPRO: um sistema inteligente de trade marketing e ponto de venda, que transforma materiais físicos em um ecossistema modular, rastreável e orientado por dados. O caminho vai da estratégia ao design, à tecnologia e à execução.</aside>
  </section>
''')

# 03 · o desafio
tela('s03-desafio.html', '''
  <!-- 03 · o desafio e a resposta -->
  <section class="tela escuro" data-titulo="O desafio" data-capitulo="Abertura">
    __MARCAS__
    <div class="palco">
      <div class="cabeca"><span class="eyebrow anima">O desafio</span><h2 class="anima d1">Não é mostrar quantas peças. <em>É mostrar o que elas resolvem.</em></h2></div>
      <div class="dn-de anima d2">
        <div><b>De</b><span>Materiais pensados como iniciativas isoladas, que envelhecem com a campanha.</span></div>
        <span class="seta">→</span>
        <div class="para"><b>Para</b><span>Um sistema de exposição, execução e inteligência por loja, demonstrado em YoPRO.</span></div>
      </div>
      <div class="dn-cards">
        <div class="dn-card anima d3"><i>01 · Modularidade</i><h3>Um móvel, várias lojas.</h3><p>O mesmo módulo de 60 cm vira par, ilha ou premium. A loja recebe a configuração que o espaço e o giro pedem.</p></div>
        <div class="dn-card anima d4"><i>02 · Criatividade</i><h3>A caixinha vira vitrine.</h3><p>A silhueta do YoPRO recortada na carenagem, com neon, metal expandido e o clima de treino do KV.</p></div>
        <div class="dn-card anima d5"><i>03 · Inteligência</i><h3>Cada ativo com identidade.</h3><p>QR por móvel, realidade aumentada para o shopper e um app de campo que audita, mede e corrige.</p></div>
      </div>
    </div>
    <p class="fonte">Planejamento estratégico 75 LAB · Danone PDV 2027, novembro de 2026.</p>
    <aside class="roteiro" hidden>O desafio não é mostrar quantas peças a 75 LAB sabe fazer, e sim quais problemas elas resolvem. Saímos de materiais isolados para um sistema: modular, para caber em cada loja; criativo, para fazer a caixinha de YoPRO virar vitrine; e inteligente, com identidade em cada ativo, AR para o shopper e um app de campo.</aside>
  </section>
''')

# 04 · o módulo (montagem + fotos)
tela('s04-modulo.html', '''
  <!-- 04 · o módulo YoPRO: montagem quadro a quadro e fotos -->
  <section class="tela escuro pc" data-titulo="O módulo YoPRO" data-capitulo="O display modular">
    __MARCAS__
    <div class="m6-palco anima" data-palco>
      <img class="m6-img" src="assets/pecas/modulo/f1.webp" alt="Módulo YoPRO" draggable="false">
      <div class="m6-seq" data-modo="mont" data-base="assets/pecas/modulo/m" data-n="96"></div>
      ''' + fotos('modulo', ['Três quartos, esquerda', 'Lateral cambiável', 'Troca do PS pela frente', 'Close do perfil U e da trava', 'Close da arte da lateral']) + '''
      ''' + etapas(96, [('Base', 0.0), ('Estrutura', 0.10), ('Laterais', 0.27), ('PS cambiável', 0.40), ('Produto', 0.55), ('Carenagem', 0.76)]) + '''
      <div class="m6-modos"><button class="m6-bt on" data-modo="mont">Montagem</button><button class="m6-bt" data-modo="fotos">Fotos</button></div>
      <div class="m6-carga"><i></i></div>
    </div>
    <div class="m6-info">
      <span class="m6-gr anima">Peça herói · Resolve: presença forte em 60 cm</span>
      <h2 class="anima d1">Módulo YoPRO, <em>a peça que ganha partes.</em></h2>
      <p class="anima d2">Estrutura em metalon com fundo de chapa perfurada e laterais em metal expandido com neon. Na frente, a carenagem removível com o recorte da caixinha e LED. Tudo encaixa: o módulo nasce sozinho e cresce para par, ilha e premium.</p>
      ''' + dl([('Medida', '60,4 × 51,1 cm, 178 cm de altura'), ('Estrutura', 'Metalon 30 × 30, MDF e chapa perfurada'),
                ('Laterais', 'Metal expandido com neon LED branco; aplique YoPRO iluminado'),
                ('Comunicação', 'PS 2 mm cambiável no perfil U (esquema Códice)'), ('Capacidade', '162 unidades em 6 prateleiras')]) + '''
    </div>
    <p class="fonte">3D em escala real com a caixinha YoPRO 250 ml. Medidas confirmadas no projeto executivo.</p>
    <aside class="roteiro" hidden>Este é o módulo YoPRO, a peça herói. A estrutura é de metalon com fundo em chapa perfurada e laterais em metal expandido com neon, no clima de academia do KV. Na frente, a carenagem removível com o recorte da caixinha e LED. A lateral de comunicação é um PS que corre num perfil U preto e sai pela frente, como no Códice. São 60 centímetros de frente e 162 unidades em seis prateleiras.</aside>
  </section>
''')

# 05 · a lateral cambiável
tela('s05-lateral.html', '''
  <!-- 05 · lateral cambiável: PS no perfil U ou tela 27" -->
  <section class="tela escuro" data-titulo="Lateral cambiável" data-capitulo="O display modular">
    __MARCAS__
    <div class="dn-topo">
      <div><span class="eyebrow anima">Lateral cambiável</span><h2 class="anima d1">A comunicação troca. <em>O móvel fica.</em></h2></div>
      <p class="anima d2">A base preta é fixa. O PS de 2 mm com a arte corre no perfil U, solta a trava e sai pela frente, sem ferramenta. Na loja premium, a mesma lateral recebe uma tela de 27 polegadas.</p>
    </div>
    <div class="dn-lat">
      <figure class="anima d2"><img src="assets/lat/l1.webp" data-amplia="assets/lat/l1.webp" alt="Lateral com a base preta e o PS"><figcaption><b>01</b>Base preta fixa e PS com a arte da campanha</figcaption></figure>
      <figure class="anima d3"><img src="assets/lat/l2.webp" data-amplia="assets/lat/l2.webp" alt="O PS saindo pela frente"><figcaption><b>02</b>Solta a trava: o PS sai pela frente</figcaption></figure>
      <figure class="anima d4"><img src="assets/lat/l3.webp" data-amplia="assets/lat/l3.webp" alt="Close do perfil U e da trava"><figcaption><b>03</b>Perfil U com aba de 12 mm e trava frontal</figcaption></figure>
      <figure class="anima d5"><img src="assets/lat/l4.webp" data-amplia="assets/lat/l4.webp" alt="Ponta da ilha premium com tela de 27 polegadas"><figcaption><b>Premium</b>Tela de 27" vertical no suporte VESA</figcaption></figure>
    </div>
    <aside class="roteiro" hidden>A lateral é onde a campanha muda. A base preta fica, e o PS de 2 milímetros com a arte corre num perfil U. O promotor solta a trava da frente e o PS sai, sem ferramenta. Na loja premium, a mesma lateral recebe uma tela de 27 polegadas em pé, no suporte VESA.</aside>
  </section>
''')

# 06 · o display que ganha partes (montagem da composição)
tela('s06-modular.html', '''
  <!-- 06 · modularidade: do módulo à ilha premium -->
  <section class="tela escuro pc" data-titulo="O display que ganha partes" data-capitulo="O display modular">
    __MARCAS__
    <div class="m6-palco anima" data-palco>
      <img class="m6-img" src="assets/pecas/comp/f1.webp" alt="Composições do display YoPRO" draggable="false">
      <div class="m6-seq" data-modo="mont" data-base="assets/pecas/comp/m" data-n="120"></div>
      ''' + fotos('comp', ['Par com 6 prateleiras', 'Par com refrigerador', 'Ilha costas com costas', 'Lado a lado, um virado', 'Ilha premium']) + '''
      ''' + etapas(120, [('Módulo A', 0.0), ('Par com B', 0.13), ('Refrigerador', 0.30), ('Ilha de 4', 0.52), ('Tela 27"', 0.71)]) + '''
      <div class="m6-modos"><button class="m6-bt on" data-modo="mont">Montagem</button><button class="m6-bt" data-modo="fotos">Fotos</button></div>
      <div class="m6-carga"><i></i></div>
    </div>
    <div class="m6-info">
      <span class="m6-gr anima">Modularidade · Resolve: cada loja, um tamanho</span>
      <h2 class="anima d1">Do módulo à ilha, <em>sem trocar a estrutura.</em></h2>
      <p class="anima d2">O módulo A encosta num B. As três prateleiras de baixo saem e entra o refrigerador de bancada. A dupla de trás fecha a ilha e a ponta troca o PS pela tela. As mesmas peças, em outra ordem.</p>
      ''' + dl([('Par', '120,5 cm: dois módulos lado a lado'), ('Ilha', '60 × 100 cm, costas com costas'),
                ('Troca', '6 prateleiras ou 3 + refrigerador'), ('Premium', '127,7 × 100 cm, 4 módulos, 2 refrigeradores e tela')]) + '''
    </div>
    <p class="fonte">Montagem renderizada no 3D do projeto, na ordem real de encaixe.</p>
    <aside class="roteiro" hidden>Aqui está a modularidade na prática. O módulo A ganha um B ao lado. As prateleiras de baixo saem e entra um refrigerador de bancada. Depois a dupla de trás fecha a ilha, e a ponta troca a lateral de comunicação por uma tela. São sempre as mesmas peças, montadas em outra ordem para cada loja.</aside>
  </section>
''')

# 07 · as composições, do low ao premium
COMP = [('modulo', 'Módulo único', 'Cluster C', '60 × 51 cm · 162 un.'), ('par-b6', 'Par 6 prateleiras', 'Cluster B', '120,5 cm · testeira FRASE'),
        ('par-gel', 'Par com refrigerador', 'Cluster A', 'refrigerador 48 × 42 × 64 cm'),
        ('ilha', 'Ilha de 2', 'Cluster A', '60 × 100 cm · 2 pontas'), ('virado', 'Lado a lado virado', 'Corredor duplo', 'costas YoPRO para o corredor'),
        ('premium', 'Ilha premium', 'Flagship', '4 módulos · 2 refrigeradores · tela 27"')]
cards = ''.join('<figure class="anima d%d"><img src="assets/comp/%s.webp" data-amplia="assets/comp/%s-g.webp" alt="%s"><span class="nv%s">%s</span>'
                '<figcaption><i>%02d</i><b>%s</b>%s</figcaption></figure>'
                % (min(6, 2 + i // 2), k, k, t, ' pr' if k == 'premium' else '', c, i + 1, t, m) for i, (k, t, c, m) in enumerate(COMP))
tela('s07-composicoes.html', '''
  <!-- 07 · as composições, do low ao premium -->
  <section class="tela escuro" data-titulo="Composições" data-capitulo="O display modular">
    __MARCAS__
    <div class="dn-topo">
      <div><span class="eyebrow anima">Junções e variações</span><h2 class="anima d1">Seis configurações, <em>um só sistema.</em></h2></div>
      <p class="anima d2">Do módulo de 60 cm para a loja compacta à ilha premium do flagship. Clique numa configuração para ampliar.</p>
    </div>
    <div class="dn-escada anima d2"><span style="left:0">Low</span><span>Premium</span></div>
    <div class="dn-comp">''' + cards + '''
      <figure class="anima d6" style="grid-column:span 2;cursor:default;background:rgba(252,48,48,.08);border-color:rgba(252,48,48,.35)"><figcaption style="position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center;padding:24px;background:none"><i>Regra</i><b style="font-size:21px;line-height:1.15">Mesmo módulo, mesmas ferragens.</b>O que muda por loja é a ordem das peças, a prateleira e a comunicação.</figcaption></figure>
    </div>
    <aside class="roteiro" hidden>São seis configurações de um só sistema, do low ao premium: o módulo único para a loja compacta, os pares de 120 centímetros com seis prateleiras ou com refrigerador, a ilha costas com costas, o lado a lado com um módulo virado para o corredor e a ilha premium com dois refrigeradores e tela. Mesmo módulo, mesmas ferragens.</aside>
  </section>
''')

# 08 · ilha premium (giro + fotos)
tela('s08-premium.html', '''
  <!-- 08 · ilha premium: giro arrastável e fotos -->
  <section class="tela escuro pc" data-titulo="Ilha premium" data-capitulo="O display modular">
    __MARCAS__
    <div class="m6-palco anima" data-palco>
      <img class="m6-img" src="assets/pecas/premium/g000.webp" alt="Ilha premium YoPRO" draggable="false">
      <div class="m6-seq" data-modo="giro" data-base="assets/pecas/premium/g" data-n="48" data-loop></div>
      ''' + fotos('premium', ['Três quartos, esquerda', 'Três quartos, direita', 'Ponta com tela de 27 polegadas', 'Refrigerador com porta de vidro']) + '''
      <div class="m6-modos"><button class="m6-bt on" data-modo="giro">Giro 360</button><button class="m6-bt" data-modo="fotos">Fotos</button></div>
      <div class="m6-dica">''' + SETA + '''Arraste para girar</div>
      <div class="m6-carga"><i></i></div>
    </div>
    <div class="m6-info">
      <span class="m6-gr anima">Premium · Resolve: a loja que vende gelado</span>
      <h2 class="anima d1">Ilha premium, <em>refrigerador e tela.</em></h2>
      <p class="anima d2">Quatro módulos costas com costas. Dois são A, com a carenagem da caixinha; dois são B, com refrigerador de bancada de porta de vidro. As pontas mostram o YoPRO em neon e a tela de 27 polegadas.</p>
      ''' + dl([('Medida', '127,7 × 100,1 cm, 178 cm de altura'), ('Refrigerador', '2 de bancada, 48 × 42 × 64 cm, porta de vidro e LED'),
                ('Tela', '27" vertical no suporte VESA, na lateral cambiável'), ('Capacidade', '792 unidades, 288 delas geladas'),
                ('Referência', 'Linha de bancada Gelopar ou Metalfrio')]) + '''
    </div>
    <p class="fonte">3D em escala real. Refrigerador como referência de volume; modelo final definido com o fornecedor.</p>
    <aside class="roteiro" hidden>A ilha premium é o topo da escada. Quatro módulos costas com costas: dois com a carenagem da caixinha e dois com refrigerador de bancada de porta de vidro. Nas pontas, o YoPRO em neon e uma tela de 27 polegadas em pé. São quase 800 unidades, quase 300 delas geladas.</aside>
  </section>
''')

# 08b · kit de gôndola (peças leves na gôndola vazia, testeira expansiva animada)
def cel(img, tag, tit, sub, n, extra='', amplia=None, pr=False):
    return ('<figure class="anima d%d"%s><img src="assets/leves/%s" data-amplia="assets/leves/%s" alt="%s"><span class="nv%s">%s</span>'
            '<figcaption><i>%02d</i><b>%s</b>%s</figcaption></figure>' % (min(6, 2 + n // 2), extra, img, amplia or img.replace('.webp', '-g.webp'), tit, ' pr' if pr else '', tag, n, tit, sub))


REGRA = ('<figure class="anima d6" style="%scursor:default;background:rgba(252,48,48,.08);border-color:rgba(252,48,48,.35)"><figcaption style="position:absolute;inset:0;display:flex;'
         'flex-direction:column;justify-content:center;padding:24px;background:none"><i>%s</i><b style="font-size:21px;line-height:1.15">%s</b>%s</figcaption></figure>')

tela('s08b-kit.html', '''
  <!-- 08b · kit de gôndola: testeira expansiva, régua, wobbler, stopper e precificadores -->
  <section class="tela escuro" data-titulo="Kit de gôndola" data-capitulo="Peças de apoio">
    __MARCAS__
    <div class="dn-topo">
      <div><span class="eyebrow anima">Peças leves</span><h2 class="anima d1">Kit de gôndola, <em>na gôndola vazia.</em></h2></div>
      <p class="anima d2">Testeira expansiva, régua, wobbler, stopper e precificadores numa gôndola de aço comum, sem produto, para ver cada peça.</p>
    </div>
    <div class="dn-comp lv">''' + cel('testeira.webp', 'Abre e fecha', 'Testeira expansiva', '59 cm fechada, 113 cm aberta: as lâminas correm por trás', 1, ' style="grid-column:span 2"', 'testeira.webp', True)
     + cel('kit.webp', 'Kit completo', 'Gôndola de 2 m', 'dois vãos de 1 m, todas as peças', 2)
     + cel('regua.webp', 'Régua', 'Régua de gôndola', '95,6 × 12,8 cm, no trilho de preço', 3)
     + cel('wobbler.webp', 'Wobbler', 'Wobbler recortado', 'Ø 14,7 cm, braço em PETG cristal', 4)
     + cel('stopper.webp', 'Stopper', 'Stopper', '12,3 × 21,7 cm, lado reto preso na gôndola', 5)
     + cel('precificador.webp', 'Precificador', 'Precificadores', 'versões 15g e 25g, aba no trilho de preço', 6)
     + REGRA % ('', 'Regra', 'Aplica na gôndola que a loja já tem.', 'Encaixe no trilho de preço e no topo do painel, sem furar nem colar.') + '''
    </div>
    <aside class="roteiro" hidden>Além do display, o kit de gôndola leva YoPRO para a gôndola que a loja já tem. A testeira expansiva abre de 59 para 113 centímetros e se ajusta ao vão. A régua vai no trilho de preço, o wobbler e o stopper chamam a atenção no corredor, e os precificadores destacam a proteína. Tudo encaixa, sem furar nem colar.</aside>
  </section>
''')

# 08c · display de balcão em papelão
tela('s08c-balcao.html', '''
  <!-- 08c · display de balcão: papelão, 2 prateleiras, 36 caixinhas -->
  <section class="tela escuro" data-titulo="Display de balcão" data-capitulo="Peças de apoio">
    __MARCAS__
    <div class="dn-topo">
      <div><span class="eyebrow anima">Display de balcão · papelão</span><h2 class="anima d1">YoPRO no caixa, <em>em papelão.</em></h2></div>
      <p class="anima d2">Duas prateleiras em escada com 6 frentes e 3 de fundo: 36 caixinhas. Marca na testeira, frase na base e os selos nas laterais.</p>
    </div>
    <div class="dn-comp lv">''' + cel('balcao-34.webp', 'Balcão', 'Display de balcão', '38 × 30,6 cm de base, 60 cm de altura', 1, ' style="grid-column:span 2;grid-row:span 2"', None, True)
     + cel('balcao-frente.webp', 'Frente', 'Frase na base', 'Proteína, sabor e praticidade pra sua rotina.', 2)
     + cel('balcao-selos.webp', 'Lateral', 'Selos na lateral', 'zero lactose, zero adição de açúcares e 15g de proteínas', 3)
     + cel('balcao-close.webp', 'Abastecido', '36 caixinhas', 'Chocolate embaixo, Morango e Coco em cima', 4)
     + REGRA % ('', 'Material', 'Papelão microondulado de 4 mm.', 'Impressão em preto com a arte da campanha; chega plano e monta no balcão.') + '''
    </div>
    <aside class="roteiro" hidden>Para o caixa e as lojas menores, um display de balcão em papelão. São duas prateleiras em escada, com seis frentes e três de fundo, 36 caixinhas. A marca fica na testeira, a frase na base e os selos de zero lactose, zero adição de açúcares e 15 gramas de proteínas nas laterais.</aside>
  </section>
''')

# 09 · clusters
tela('s09-clusters.html', '''
  <!-- 09 · clusterização: cada loja recebe a configuração que faz sentido -->
  <section class="tela escuro" data-titulo="Clusters" data-capitulo="Cada PDV conta">
    __MARCAS__
    <div class="palco">
      <div class="cabeca"><span class="eyebrow anima">Clusterização</span><h2 class="anima d1">Cada loja recebe <em>a configuração que faz sentido.</em></h2></div>
      <div class="dn-cl">
        <div class="anima d2"><img src="assets/comp/modulo.webp" alt="Módulo único"><div class="tx"><i>Cluster C · Compacto</i><h3>Módulo único</h3><dl><dt>Espaço</dt><dd>Restrito: 60 cm de frente</dd><dt>Suporte</dt><dd>Régua e stopper</dd><dt>Digital</dt><dd>QR do ativo</dd></dl></div></div>
        <div class="anima d3"><img src="assets/comp/par-b6.webp" alt="Par de módulos"><div class="tx"><i>Cluster B · Intermediário</i><h3>Par de módulos</h3><dl><dt>Espaço</dt><dd>Moderado: 120 cm</dd><dt>Suporte</dt><dd>Kit essencial e testeira</dd><dt>Digital</dt><dd>QR e conteúdo</dd></dl></div></div>
        <div class="anima d4"><img src="assets/comp/premium.webp" alt="Ilha premium"><div class="tx"><i>Cluster A · Estratégico</i><h3>Ilha ou premium</h3><dl><dt>Espaço</dt><dd>Maior: ilha de 2 ou de 4</dd><dt>Suporte</dt><dd>Refrigerador, enxoval ampliado</dd><dt>Digital</dt><dd>Tela e WebAR</dd></dl></div></div>
      </div>
    </div>
    <p class="fonte">Critérios de cluster do planejamento: potencial, espaço, canal e giro. Tela só onde se justifica.</p>
    <aside class="roteiro" hidden>Com o sistema modular, a clusterização vira prática. A loja compacta recebe o módulo único com régua e stopper. A intermediária, o par com testeira. A estratégica, a ilha ou a premium, com refrigerador, tela e realidade aumentada. A tela só entra onde se paga.</aside>
  </section>
''')

# 10 · tecnologia
ICO_AR = '<svg viewBox="0 0 24 24"><path d="M12 2l9 5v10l-9 5-9-5V7zM12 12l9-5M12 12v10M12 12L3 7"/></svg>'
ICO_QR = '<svg viewBox="0 0 24 24"><path d="M4 4h6v6H4zM14 4h6v6h-6zM4 14h6v6H4zM14 14h2v2h-2zM18 14h2v2M14 18h2v2M18 18h2v2"/></svg>'
ICO_APP = '<svg viewBox="0 0 24 24"><path d="M7 2h10a2 2 0 0 1 2 2v16a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2zM10 18h4M9 7h6M9 11h6"/></svg>'
tela('s10-tecnologia.html', '''
  <!-- 10 · tecnologia proporcional: AR, rastreio e app de campo -->
  <section class="tela escuro" data-titulo="Tecnologia" data-capitulo="Cada PDV conta">
    __MARCAS__
    <div class="palco">
      <div class="cabeca"><span class="eyebrow anima">Inteligência</span><h2 class="anima d1">Tecnologia na medida <em>do problema.</em></h2></div>
      <div class="dn-tec">
        <div class="anima d2"><div class="ic">''' + ICO_AR + '''</div><h3>Realidade aumentada</h3><span class="pq">Para o shopper · QR público</span><ul><li>WebAR “YoPRO acompanha o seu ritmo”, sem baixar aplicativo</li><li>O display em tamanho real no espaço da loja, para aprovar com o varejo</li><li>Conteúdo por SKU e por ocasião de consumo</li></ul></div>
        <div class="anima d3"><div class="ic">''' + ICO_QR + '''</div><h3>Rastreio do ativo</h3><span class="pq">Para a operação · QR protegido</span><ul><li>Cada módulo com ID: modelo, versão da arte, lote e loja</li><li>Produzido, despachado, instalado, auditado e realocado</li><li>Histórico de fotos, manutenção e trocas de PS</li></ul></div>
        <div class="anima d4"><div class="ic">''' + ICO_APP + '''</div><h3>App de campo</h3><span class="pq">Para o promotor · software + PDV + campo</span><ul><li>Check-in, roteiro e pesquisa de preço</li><li>Auditoria de sortimento, ruptura e material instalado</li><li>Ocorrência com responsável e dashboard por cluster</li></ul></div>
      </div>
      <div class="dn-ciclo anima d5"><span>Diagnosticar</span><span>Projetar</span><span>Produzir</span><span>Instalar</span><span>Auditar</span><span>Aprender</span><span class="ok">Otimizar</span></div>
    </div>
    <p class="fonte">Arquitetura do planejamento 75 LAB: dois QR separados, um público e um protegido; dados com LGPD desde o desenho.</p>
    <aside class="roteiro" hidden>A tecnologia entra na medida do problema. Para o shopper, realidade aumentada pelo QR público, sem aplicativo. Para a operação, cada módulo tem identidade, com um QR protegido que registra produção, instalação, auditoria e trocas de comunicação. E para o promotor, um app de campo com check-in, pesquisa de preço, auditoria e ocorrências, que alimenta o dashboard por cluster. É software, PDV e campo na mesma mão.</aside>
  </section>
''')

# 11 · fim
tela('s11-fim.html', '''
  <!-- 11 · próximos passos e cartela institucional da 75 LAB -->
  <section class="tela escuro fm" data-titulo="Próximos passos" data-capitulo="Fim">
    __MARCAS__
    <div class="fm-esq">
      <span class="eyebrow anima">Próximos passos</span>
      <h2 class="anima d1">Do 3D aprovado <em>à loja pronta.</em></h2>
      <ol class="fm-passos anima d2">
        <li><b>01</b><span><strong>Aprovação do display modular</strong>configurações e lateral cambiável</span></li>
        <li><b>02</b><span><strong>Enxoval de apoio</strong>régua, stopper, testeira, wobbler e porta-preço</span></li>
        <li><b>03</b><span><strong>Projeto executivo e orçamento</strong>medidas, materiais e lote por cluster</span></li>
        <li><b>04</b><span><strong>Piloto</strong>lojas por cluster, com auditoria no app de campo</span></li>
      </ol>
      <div class="fm-acoes anima d3">
        <a class="botao ouro" href="mailto:contato@75lab.com.br?subject=Danone%20PDV%202027%20%C2%B7%20YoPRO">Fale com a 75 LAB</a>
        <a class="botao fm-tel" href="tel:+551150267313">(11) 5026-7313</a>
      </div>
    </div>
    <div class="fm-cartela anima d3">
      <img class="fm-lab" src="assets/logos/logo-branco.svg" alt="75 LAB">
      <p class="fm-rs">75 LAB Estratégia, Design e Produção Ltda.</p>
      <dl>
        <dt>CNPJ</dt><dd>55.470.982/0001-77</dd>
        <dt>Inscrições</dt><dd>Municipal 351218 · Estadual 799.908.799.119</dd>
        <dt>São Paulo</dt><dd>Av. das Nações Unidas, 12.901, 12º andar<br>São Paulo · SP · <span class="nw">CEP 04578&#8209;910</span></dd>
        <dt>São Bernardo</dt><dd>Rua Jurubatuba, 1.350, cj. 911<br>São Bernardo do Campo · SP · <span class="nw">CEP 09725&#8209;630</span></dd>
        <dt>Contato</dt><dd>(11) 5026-7313 · contato@75lab.com.br · 75lab.com.br</dd>
        <dt>Redes</dt><dd>@setecincolab · linkedin.com/company/75lab</dd>
      </dl>
    </div>
    <aside class="roteiro" hidden>Os próximos passos: aprovar o display modular e as configurações; desdobrar o enxoval de apoio; fazer o projeto executivo com o orçamento por cluster; e rodar um piloto com auditoria pelo app de campo. Estamos à disposição pelo contato@75lab.com.br e pelo telefone (11) 5026-7313.</aside>
  </section>
''')

# 02 · quem é a 75 LAB: fica pronta em src/s02-75lab.html (texto institucional da 75 LAB, editado à mão)
print('telas geradas')
