---
title: 'Геодезические системы пространственных координат'
ann: 'Рассматриваются преобразования между пространственными координатными системами. Приводится пример программной реализации на языке Питон.'
created: 2014-03-23
authors:
  - name: 'ErnieBoyd'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=10457'
forumThread: 16198
---

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Земной эллипсоид](#Земной_эллипсоид)
- [2 Системы координат](#Системы_координат)
- [3 Преобразования координат](#Преобразования_координат)
  - [3.1 Переход от геодезических координат к геоцентрическим](#Переход_от_геодезических_координат_к_геоцентрическим)
  - [3.2 Переход от геоцентрических координат к геодезическим](#Переход_от_геоцентрических_координат_к_геодезическим)
  - [3.3 Переход от геоцентрических координат к топоцентрическим](#Переход_от_геоцентрических_координат_к_топоцентрическим)
  - [3.4 Переход от топоцентрических координат к геоцентрическим](#Переход_от_топоцентрических_координат_к_геоцентрическим)
  - [3.5 Переход от геодезических координат к топоцентрическим. Обратная пространственная задача](#Переход_от_геодезических_координат_к_топоцентрическим._Обратная_пространственная_задача)
  - [3.6 Переход от топоцентрических координат к геодезическим. Прямая пространственная задача](#Переход_от_топоцентрических_координат_к_геодезическим._Прямая_пространственная_задача)
- [4 Пример программной реализации](#Пример_программной_реализации)
  - [4.1 Пересчёт топоцентрических координат в геодезические](#Пересчёт_топоцентрических_координат_в_геодезические)
  - [4.2 Пересчёт геодезических координат в топоцентрические](#Пересчёт_геодезических_координат_в_топоцентрические)
- [5 Ссылки](#Ссылки)

## <a id="Земной_эллипсоид"></a>Земной эллипсоид

Земным эллипсоидом называется эллипсоид вращения, поверхность которого по форме и размерам довольно близка к поверхности геоида.

Поверхность эллипсоида образуется вращением эллипса вокруг его малой оси, которая также является осью вращения эллипсоида.

Эллипс обычно определяется размером его большой полуоси *a* и сжатием *f*. Реже вместо сжатия задаётся размер малой полуоси *b*:

<dl><dd><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle f={\frac {a-b}{a}}\qquad b=a(1-f)}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<mi>f</mi>
<mo>=</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mrow>
<mi>a</mi>
<mo>−</mo>
<mi>b</mi>
</mrow>
<mi>a</mi>
</mfrac>
</mrow>
<mspace width="2em"></mspace>
<mi>b</mi>
<mo>=</mo>
<mi>a</mi>
<mo stretchy="false">(</mo>
<mn>1</mn>
<mo>−</mo>
<mi>f</mi>
<mo stretchy="false">)</mo>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle f={\frac {a-b}{a}}\qquad b=a(1-f)}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/bc423ce681abae041e562bcda1476edbb4bfe41c.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -1.838ex; width:27.343ex; height:5.343ex;" alt="{\displaystyle f={\frac {a-b}{a}}\qquad b=a(1-f)}"></span></dd></dl>

В теории и практике вычислений широко используются такие параметры, как полярный радиус кривизны поверхности *c*, первый эксцентриситет *e* и второй эксцентриситет *e′*:

<dl><dd><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle c={\frac {a}{1-f}}\qquad e^{2}=f(2-f)\qquad e&#x27;^{2}={\frac {e^{2}}{1-e^{2}}}}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<mi>c</mi>
<mo>=</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mi>a</mi>
<mrow>
<mn>1</mn>
<mo>−</mo>
<mi>f</mi>
</mrow>
</mfrac>
</mrow>
<mspace width="2em"></mspace>
<msup>
<mi>e</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
<mo>=</mo>
<mi>f</mi>
<mo stretchy="false">(</mo>
<mn>2</mn>
<mo>−</mo>
<mi>f</mi>
<mo stretchy="false">)</mo>
<mspace width="2em"></mspace>
<msup>
<mi>e</mi>
<mrow>
<mo class="MJX-variant">′</mo>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</mrow>
</msup>
<mo>=</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<msup>
<mi>e</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
<mrow>
<mn>1</mn>
<mo>−</mo>
<msup>
<mi>e</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
</mrow>
</mfrac>
</mrow>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle c={\frac {a}{1-f}}\qquad e^{2}=f(2-f)\qquad e'^{2}={\frac {e^{2}}{1-e^{2}}}}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/59375ad4a1d0c450a0d3ef9dadb154aca559cda0.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.338ex; width:45.784ex; height:6.176ex;" alt="{\displaystyle c={\frac {a}{1-f}}\qquad e^{2}=f(2-f)\qquad e&#x27;^{2}={\frac {e^{2}}{1-e^{2}}}}"></span></dd></dl>

Пример функции Питона, вычисляющей по *a* и *f* параметры *b*, *c*, *e* и *e′*:

```python
def initSpher(a, f):
    b = a * (1. - f)
    c = a / (1. - f)
    e2 = f * (2. - f)
    e12 = e2 / (1. - e2)
    return (b, c, e2, e12)
```

## <a id="Системы_координат"></a>Системы координат

Рассмотрим следующие системы координат.

1. Геоцентрические декартовы прямоугольные координаты:
   - начало координат находится в центре эллипсоида,
   - ось *z* расположена вдоль оси вращения эллипсоида и направлена в северный полюс,
   - ось *x* лежит в пересечении экватора и начального меридиана,
   - ось *y* лежит в пересечении экватора и меридиана с долготой *L* = 90°.
2. Система геодезических координат:
   <dl><dt>геодезическая широта <i>B</i></dt>
   <dd>угол между нормалью к поверхности эллипсоида и плоскостью экватора,</dd>
   <dt>геодезическая долгота <i>L</i></dt>
   <dd>угол между плоскостями данного и начального меридианов,</dd>
   <dt>геодезическая высота <i>H</i></dt>
   <dd>кратчайшее расстояние до поверхности эллипсоида.</dd></dl>
3. Топоцентрические декартовы прямоугольные координаты:
   - начало координат находится в некоторой точке *Q*₀ (*B*₀, *L*₀, *H*₀) над эллипсоидом,
   - ось *z* расположена вдоль нормали к поверхности эллипсоида и направлена вверх,
   - ось *x* расположена в плоскости меридиана и направлена на север,
   - ось *y* перпендикулярна к осям *x* и *z* и направлена на восток.

Помимо широкого использования в геодезических целях, каждая из представленных координатных систем находит важное применение в прикладных областях.

Геодезические координаты со времён седой древности используются в навигации и картографии. В картографии они являются основой построения проекций.

Геоцентрическая система координат необходима для вычисления спутниковых орбит и решения других орбитальных задач.

Проекции, используемые картографами различных стран, основаны на различных геодезических датумах, т.е. созданы на различных эллипсоидах с разными размерами, положением центров и ориентацией осей в пространстве. Самый простой и точный способ пересчёта координат, заданных в разных датумах, зиждется на преобразованиях между геодезическими и геоцентрическими системами. В общем случае схема пересчёта координат между двумя проекциями выполняется в пять этапов:

1. координаты первой проекции — в геодезические координаты на первом эллипсоиде,
2. геодезические координаты — в геоцентрические координаты первого датума,
3. геоцентрические координаты первого датума — в геоцентрические координаты второго датума,
4. геоцентрические координаты — в геодезические координаты на втором эллипсоиде,
5. геодезические координаты — в координаты второй проекции.

Топоцентрическая система координат — естественная система для работы различных наземных объектов: ракетных стартовых комплексов, станций слежения за спутниками, станций ПВО и других измерительных комплексов. Естественно, собираемая информация в каждом случае преобразуется в общую систему координат, связанную с Землёй — геодезическую систему координат.

## <a id="Преобразования_координат"></a>Преобразования координат

### <a id="Переход_от_геодезических_координат_к_геоцентрическим"></a>Переход от геодезических координат к геоцентрическим

Это преобразование выполняется по следующим формулам:

<dl><dd><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle {\begin{aligned}x&#x26;=(N+H)\cos B\cos L\\y&#x26;=(N+H)\cos B\sin L\\z&#x26;=(N+H-e^{2}N)\sin B\end{aligned}}}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<mrow class="MJX-TeXAtom-ORD">
<mtable columnalign="right left right left right left right left right left right left" rowspacing="3pt" columnspacing="0em 2em 0em 2em 0em 2em 0em 2em 0em 2em 0em" displaystyle="true">
<mtr>
<mtd>
<mi>x</mi>
</mtd>
<mtd>
<mi></mi>
<mo>=</mo>
<mo stretchy="false">(</mo>
<mi>N</mi>
<mo>+</mo>
<mi>H</mi>
<mo stretchy="false">)</mo>
<mi>cos</mi>
<mo>⁡</mo>
<mi>B</mi>
<mi>cos</mi>
<mo>⁡</mo>
<mi>L</mi>
</mtd>
</mtr>
<mtr>
<mtd>
<mi>y</mi>
</mtd>
<mtd>
<mi></mi>
<mo>=</mo>
<mo stretchy="false">(</mo>
<mi>N</mi>
<mo>+</mo>
<mi>H</mi>
<mo stretchy="false">)</mo>
<mi>cos</mi>
<mo>⁡</mo>
<mi>B</mi>
<mi>sin</mi>
<mo>⁡</mo>
<mi>L</mi>
</mtd>
</mtr>
<mtr>
<mtd>
<mi>z</mi>
</mtd>
<mtd>
<mi></mi>
<mo>=</mo>
<mo stretchy="false">(</mo>
<mi>N</mi>
<mo>+</mo>
<mi>H</mi>
<mo>−</mo>
<msup>
<mi>e</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
<mi>N</mi>
<mo stretchy="false">)</mo>
<mi>sin</mi>
<mo>⁡</mo>
<mi>B</mi>
</mtd>
</mtr>
</mtable>
</mrow>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle {\begin{aligned}x&#x26;=(N+H)\cos B\cos L\\y&#x26;=(N+H)\cos B\sin L\\z&#x26;=(N+H-e^{2}N)\sin B\end{aligned}}}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/b549110156ed5d4aab725ea0399c9760f868123c.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -4.171ex; width:26.392ex; height:9.509ex;" alt="{\displaystyle {\begin{aligned}x&#x26;=(N+H)\cos B\cos L\\y&#x26;=(N+H)\cos B\sin L\\z&#x26;=(N+H-e^{2}N)\sin B\end{aligned}}}"></span></dd></dl>

Здесь *N* — так называемый радиус кривизны первого вертикала:

<dl><dd><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle N={\frac {a}{\sqrt {1-e^{2}\sin ^{2}B}}}={\frac {c}{\sqrt {1+e&#x27;^{2}\cos ^{2}B}}}}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<mi>N</mi>
<mo>=</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mi>a</mi>
<msqrt>
<mn>1</mn>
<mo>−</mo>
<msup>
<mi>e</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
<msup>
<mi>sin</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
<mo>⁡</mo>
<mi>B</mi>
</msqrt>
</mfrac>
</mrow>
<mo>=</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mi>c</mi>
<msqrt>
<mn>1</mn>
<mo>+</mo>
<msup>
<mi>e</mi>
<mrow>
<mo class="MJX-variant">′</mo>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</mrow>
</msup>
<msup>
<mi>cos</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
<mo>⁡</mo>
<mi>B</mi>
</msqrt>
</mfrac>
</mrow>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle N={\frac {a}{\sqrt {1-e^{2}\sin ^{2}B}}}={\frac {c}{\sqrt {1+e'^{2}\cos ^{2}B}}}}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/1c8ae9835b97533ab6c79c4bff24799ad8989058.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -3.171ex; width:40.466ex; height:6.009ex;" alt="{\displaystyle N={\frac {a}{\sqrt {1-e^{2}\sin ^{2}B}}}={\frac {c}{\sqrt {1+e&#x27;^{2}\cos ^{2}B}}}}"></span></dd></dl>

Реализация на Питоне:

```python
def fromLatLong(lat, lon, h, a, f):
    b, c, e2, e12 = initSpher(a, f)
    cos_lat = math.cos(lat)
    n = c / math.sqrt(1. + e12 * cos_lat ** 2)
    p = (n + h) * cos_lat
    x = p * math.cos(lon)
    y = p * math.sin(lon)
    z = (n + h - e2 * n) * math.sin(lat)
    return (x, y, z)
```

### <a id="Переход_от_геоцентрических_координат_к_геодезическим"></a>Переход от геоцентрических координат к геодезическим

Проще всего вычисляется долгота:

<dl><dd><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle \operatorname {tg\,} L={\frac {y}{x}}}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<mrow class="MJX-TeXAtom-OP MJX-fixedlimits">
<mi mathvariant="normal">t</mi>
<mi mathvariant="normal">g</mi>
<mspace width="thinmathspace"></mspace>
</mrow>
<mo>⁡</mo>
<mi>L</mi>
<mo>=</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mi>y</mi>
<mi>x</mi>
</mfrac>
</mrow>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle \operatorname {tg\,} L={\frac {y}{x}}}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/7e21ca3dbec713ebcd2b38cc49b40d31909ca196.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -1.838ex; width:9.688ex; height:4.843ex;" alt="{\displaystyle \operatorname {tg\,} L={\frac {y}{x}}}"></span></dd></dl>

Сложнее с определением широты и высоты. Существует множество способов решения этой задачи. Воспользуемся итеративным методом Боуринга.

В начале находится предварительная оценка широты *B*:

<dl><dd><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle \operatorname {tg\,} B={\frac {z}{p}}\left(1+e&#x27;^{2}{\frac {b}{r}}\right)}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<mrow class="MJX-TeXAtom-OP MJX-fixedlimits">
<mi mathvariant="normal">t</mi>
<mi mathvariant="normal">g</mi>
<mspace width="thinmathspace"></mspace>
</mrow>
<mo>⁡</mo>
<mi>B</mi>
<mo>=</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mi>z</mi>
<mi>p</mi>
</mfrac>
</mrow>
<mrow>
<mo>(</mo>
<mrow>
<mn>1</mn>
<mo>+</mo>
<msup>
<mi>e</mi>
<mrow>
<mo class="MJX-variant">′</mo>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</mrow>
</msup>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mi>b</mi>
<mi>r</mi>
</mfrac>
</mrow>
</mrow>
<mo>)</mo>
</mrow>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle \operatorname {tg\,} B={\frac {z}{p}}\left(1+e'^{2}{\frac {b}{r}}\right)}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/7cc10e8ab8f1e938eedf35851e6f2d1c3187db7f.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.505ex; width:21.995ex; height:6.176ex;" alt="{\displaystyle \operatorname {tg\,} B={\frac {z}{p}}\left(1+e&#x27;^{2}{\frac {b}{r}}\right)}"></span></dd></dl>

Здесь *r* — геоцентрический радиус-вектор, *p* — расстояние от оси вращения эллипсоида:

<dl><dd><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle r={\sqrt {x^{2}+y^{2}+z^{2}}}\qquad p={\sqrt {x^{2}+y^{2}}}}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<mi>r</mi>
<mo>=</mo>
<mrow class="MJX-TeXAtom-ORD">
<msqrt>
<msup>
<mi>x</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
<mo>+</mo>
<msup>
<mi>y</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
<mo>+</mo>
<msup>
<mi>z</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
</msqrt>
</mrow>
<mspace width="2em"></mspace>
<mi>p</mi>
<mo>=</mo>
<mrow class="MJX-TeXAtom-ORD">
<msqrt>
<msup>
<mi>x</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
<mo>+</mo>
<msup>
<mi>y</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
</msqrt>
</mrow>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle r={\sqrt {x^{2}+y^{2}+z^{2}}}\qquad p={\sqrt {x^{2}+y^{2}}}}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/5df6492eabde635c22a474d537e1908cf6fee708.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -1.671ex; width:37.571ex; height:4.843ex;" alt="{\displaystyle r={\sqrt {x^{2}+y^{2}+z^{2}}}\qquad p={\sqrt {x^{2}+y^{2}}}}"></span></dd></dl>

Затем вычисляется параметр *θ* (приведённая широта) и получается уточнённое значение широты:

<dl><dd><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle {\begin{aligned}\operatorname {tg\,} \theta &#x26;=(1-f)\operatorname {tg\,} B\\\operatorname {tg\,} B&#x26;={\dfrac {z+e&#x27;^{2}b\sin ^{3}\theta }{p-e^{2}a\cos ^{3}\theta }}\end{aligned}}}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<mrow class="MJX-TeXAtom-ORD">
<mtable columnalign="right left right left right left right left right left right left" rowspacing="3pt" columnspacing="0em 2em 0em 2em 0em 2em 0em 2em 0em 2em 0em" displaystyle="true">
<mtr>
<mtd>
<mrow class="MJX-TeXAtom-OP MJX-fixedlimits">
<mi mathvariant="normal">t</mi>
<mi mathvariant="normal">g</mi>
<mspace width="thinmathspace"></mspace>
</mrow>
<mo>⁡</mo>
<mi>θ</mi>
</mtd>
<mtd>
<mi></mi>
<mo>=</mo>
<mo stretchy="false">(</mo>
<mn>1</mn>
<mo>−</mo>
<mi>f</mi>
<mo stretchy="false">)</mo>
<mrow class="MJX-TeXAtom-OP MJX-fixedlimits">
<mi mathvariant="normal">t</mi>
<mi mathvariant="normal">g</mi>
<mspace width="thinmathspace"></mspace>
</mrow>
<mo>⁡</mo>
<mi>B</mi>
</mtd>
</mtr>
<mtr>
<mtd>
<mrow class="MJX-TeXAtom-OP MJX-fixedlimits">
<mi mathvariant="normal">t</mi>
<mi mathvariant="normal">g</mi>
<mspace width="thinmathspace"></mspace>
</mrow>
<mo>⁡</mo>
<mi>B</mi>
</mtd>
<mtd>
<mi></mi>
<mo>=</mo>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<mfrac>
<mrow>
<mi>z</mi>
<mo>+</mo>
<msup>
<mi>e</mi>
<mrow>
<mo class="MJX-variant">′</mo>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</mrow>
</msup>
<mi>b</mi>
<msup>
<mi>sin</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>3</mn>
</mrow>
</msup>
<mo>⁡</mo>
<mi>θ</mi>
</mrow>
<mrow>
<mi>p</mi>
<mo>−</mo>
<msup>
<mi>e</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
<mi>a</mi>
<msup>
<mi>cos</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>3</mn>
</mrow>
</msup>
<mo>⁡</mo>
<mi>θ</mi>
</mrow>
</mfrac>
</mstyle>
</mrow>
</mtd>
</mtr>
</mtable>
</mrow>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle {\begin{aligned}\operatorname {tg\,} \theta &#x26;=(1-f)\operatorname {tg\,} B\\\operatorname {tg\,} B&#x26;={\dfrac {z+e'^{2}b\sin ^{3}\theta }{p-e^{2}a\cos ^{3}\theta }}\end{aligned}}}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/e8f16addf53f138c863dc13b56b17dd90c167e7e.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -3.914ex; margin-bottom: -0.257ex; width:22.699ex; height:9.509ex;" alt="{\displaystyle {\begin{aligned}\operatorname {tg\,} \theta &#x26;=(1-f)\operatorname {tg\,} B\\\operatorname {tg\,} B&#x26;={\dfrac {z+e&#x27;^{2}b\sin ^{3}\theta }{p-e^{2}a\cos ^{3}\theta }}\end{aligned}}}"></span></dd></dl>

Действия по последним двум формулам предполагается повторять до сходимости к требуемой точности. Как правило, бывает достаточно одной итерации. В примере реализации метода Боуринга, приведённом ниже, запрограммировано две итерации.

В конце определяется высота:

<dl><dd><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle H={\frac {p}{\cos B}}-N={\frac {z}{\sin B}}-N(1-e^{2})}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<mi>H</mi>
<mo>=</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mi>p</mi>
<mrow>
<mi>cos</mi>
<mo>⁡</mo>
<mi>B</mi>
</mrow>
</mfrac>
</mrow>
<mo>−</mo>
<mi>N</mi>
<mo>=</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mi>z</mi>
<mrow>
<mi>sin</mi>
<mo>⁡</mo>
<mi>B</mi>
</mrow>
</mfrac>
</mrow>
<mo>−</mo>
<mi>N</mi>
<mo stretchy="false">(</mo>
<mn>1</mn>
<mo>−</mo>
<msup>
<mi>e</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
<mo stretchy="false">)</mo>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle H={\frac {p}{\cos B}}-N={\frac {z}{\sin B}}-N(1-e^{2})}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/1f398c8d3f930d283d7c75c8698d2579fac59363.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -1.838ex; width:37.96ex; height:4.843ex;" alt="{\displaystyle H={\frac {p}{\cos B}}-N={\frac {z}{\sin B}}-N(1-e^{2})}"></span></dd></dl>

```python
def toLatLong(x, y, z, a, f):
    b, c, e2, e12 = initSpher(a, f)
    p = math.hypot(x, y)
    if p == 0.:
        lat = math.copysign(math.pi / 2., z)
        lon = 0.
        h = math.fabs(z) - b
    else:
        t = z / p * (1. + e12 * b / math.hypot(p, z))
        for i in range(2):
            t = t * (1. - f)
            lat = math.atan(t)
            cos_lat = math.cos(lat)
            sin_lat = math.sin(lat)
            t = (z + e12 * b * sin_lat ** 3) / (p - e2 * a * cos_lat ** 3)
        lon = math.atan2(y, x)
        lat = math.atan(t)
        cos_lat = math.cos(lat)
        n = c / math.sqrt(1. + e12 * cos_lat ** 2)
        if math.fabs(t) <= 1.:
            h = p / cos_lat - n
        else:
            h = z / math.sin(lat) - n * (1. - e2)
    return (lat, lon, h)
```

### <a id="Переход_от_геоцентрических_координат_к_топоцентрическим"></a>Переход от геоцентрических координат к топоцентрическим

Постановка задачи: начало топоцентрической системы координат задано точкой *Q*₀ (*B*₀, *L*₀, *H*₀); по геоцентрическим координатам точки *Q* (*x*, *y*, *z*) вычислить её топоцентрические координаты.

Конформное преобразование между двумя декартовыми прямоугольными системами координат всегда может быть представлено последовательностью сдвигов и вращений координатной системы. Данное преобразование можно реализовать по следующему алгоритму:

- сместить начало координат вдоль оси *z* на величину *e*² *N*₀ sin *B*₀ до вершины конуса, образованного нормалями, лежащими на параллели с широтой *B*₀,
- повернуть систему координат вокруг оси *z* на угол *L*₀, чтобы ось *x* оказалась в плоскости меридиана точки *Q*₀,
- повернуть систему координат вокруг оси *y* на угол 90° − *B*₀, чтобы ось *z* совпала с нормалью к поверхности эллипсоида в точке *Q*₀,
- сместить начало координат вдоль оси *z* на величину *N*₀ + *H*₀ в точку *Q*₀,
- изменить знак *x* на противоположный.

Реализация алгоритма:

```python
def toTopo(lat0, lon0, h0, x, y, z, a, f):
    b, c, e2, e12 = initSpher(a, f)
    sin_lat = math.sin(lat0)
    n = a / math.sqrt(1. - e2 * sin_lat ** 2)
    z = z + e2 * n * sin_lat
    x, y = rotate(x, y, lon0)
    z, x = rotate(z, x, math.pi / 2. - lat0)
    z = z - (n + h0)
    x = -x
    return (x, y, z)
```

Функция **toTopo()** содержит обращения к функции вращения **rotate()**:

```python
def rotate(x, y, a):
    c, s = math.cos(a), math.sin(a)
    return (x * c + y * s, -x * s + y * c)
```

### <a id="Переход_от_топоцентрических_координат_к_геоцентрическим"></a>Переход от топоцентрических координат к геоцентрическим

Постановка задачи: начало топоцентрической системы координат задано точкой *Q*₀ (*B*₀, *L*₀, *H*₀); по топоцентрическим координатам точки *Q* (*x*, *y*, *z*) вычислить её геоцентрические координаты.

Алгоритм решения получается обращением алгоритма обратной задачи:

- изменить знак *x* на противоположный,
- сместить начало координат вдоль оси *z* на величину *N*₀ + *H*₀ в точку пересечения с осью вращения эллипсоида,
- повернуть систему координат вокруг оси *y* на угол *B*₀ − 90°, чтобы ось *z* совпала с осью вращения эллипсоида,
- повернуть систему координат вокруг оси *z* на угол −*L*₀, чтобы ось *x* оказалась в плоскости начального меридиана,
- сместить начало координат вдоль оси *z* на величину *e*² *N*₀ sin *B*₀ в центр эллипсоида.

Реализация алгоритма:

```python
def fromTopo(lat0, lon0, h0, x, y, z, a, f):
    b, c, e2, e12 = initSpher(a, f)
    sin_lat = math.sin(lat0)
    n = a / math.sqrt(1. - e2 * sin_lat ** 2)
    x = -x
    z = z + (n + h0)
    z, x = rotate(z, x, lat0 - math.pi / 2.)
    x, y = rotate(x, y, -lon0)
    z = z - e2 * n * sin_lat
    return (x, y, z)
```

### <a id="Переход_от_геодезических_координат_к_топоцентрическим._Обратная_пространственная_задача"></a>Переход от геодезических координат к топоцентрическим. Обратная пространственная задача

Постановка задачи: начало топоцентрической системы координат задано точкой *Q*₀ (*B*₀, *L*₀, *H*₀); по геодезическим координатам точки *Q* (*B*, *L*, *H*) вычислить её топоцентрические координаты *x*, *y*, *z*.

Задача решается последовательным применением готовых алгоритмов:

- по геодезическим координатам точки *B*, *L*, *H* вычислить её геоцентрические координаты *x*, *y*, *z*,
- по геоцентрическим координатам точки вычислить её топоцентрические координаты *x*, *y*, *z*.

Реализация алгоритма:

```python
def inverse3d(lat0, lon0, h0, lat, lon, h, a, f):
    x, y, z = fromLatLong(lat, lon, h, a, f)
    return toTopo(lat0, lon0, h0, x, y, z, a, f)
```

Рассмотренная задача является разновидностью обратной геодезической задачи в пространстве. Вместо декартовых прямоугольных топоцентрических координат может требоваться вычисление каких-то других связанных с ними величин, например, полярных координат «дальность-азимут-зенитное расстояние», варианты могут быть разные. Однако в большинстве случаев сначала находятся топоцентрические *x*, *y*, *z*, по которым и выводятся искомые значения.

### <a id="Переход_от_топоцентрических_координат_к_геодезическим._Прямая_пространственная_задача"></a>Переход от топоцентрических координат к геодезическим. Прямая пространственная задача

Постановка задачи: начало топоцентрической системы координат задано точкой *Q*₀ (*B*₀, *L*₀, *H*₀); по топоцентрическим координатам точки *Q* (*x*, *y*, *z*) вычислить её геодезические координаты *B*, *L*, *H*.

Задача решается через вычисление геоцентрических координат:

- по тороцентрическим координатам точки *x*, *y*, *z* вычислить её геоцентрические координаты,
- по геоцентрическим координатам точки *x*, *y*, *z* вычислить её геодезические координаты *B*, *L*, *H*.

Реализация алгоритма:

```python
def forward3d(lat0, lon0, h0, x, y, z, a, f):
    x, y, z = fromTopo(lat0, lon0, h0, x, y, z, a, f)
    return toLatLong(x, y, z, a, f)
```

Эта задача является разновидностью прямой геодезической задачи в пространстве. Вместо декартовых прямоугольных топоцентрических координат могут задаваться какие-то другие связанные с ними величины, например, полярные координаты «дальность-азимут-зенитное расстояние», варианты могут быть разные. Однако в большинстве случаев сначала находятся топоцентрические *x*, *y*, *z*, по которым и решается задача.

## <a id="Пример_программной_реализации"></a>Пример программной реализации

Коды вышеприведённых функций находятся в архиве [Spheroid.zip](/images/wiki/geodesic-coords/Spheroid.zip "Spheroid.zip") в файле **spheroid.py**. Напишем программы, которые используют их для преобразования координат.

### <a id="Пересчёт_топоцентрических_координат_в_геодезические"></a>Пересчёт топоцентрических координат в геодезические

В этом примере программы явно задаются параметры эллипсоида *a*, *f* и геодезические координаты начала топоцентрической системы *B*₀, *L*₀, *H*₀. Координаты точек *x*, *y*, *z* читаются из файла данных и пересчитанные значения *B*, *L*, *H* выводятся в консоль.

```python
from sys import argv
import math
import spheroid

script, fn = argv

a, f = 6378137., 1./298.257223563 # WGS 84

lat0, lon0, hgt0 = math.radians(65.), math.radians(45.), 500.

fp = open(fn, 'r')
for line in fp:
    x, y, z = map(float, line.split(" "))
    lat, lon, hgt = spheroid.forward3d(lat0, lon0, hgt0, x, y, z, a, f)
    print "%.8f %.8f %.3f" % (math.degrees(lat), math.degrees(lon), hgt)
fp.close()
```

Этот скрипт находится в архиве [Spheroid.zip](/images/wiki/geodesic-coords/Spheroid.zip "Spheroid.zip") в файле **forwrd3d.py**.

Файл данных должен содержать в каждой строке координаты одной точки *x*, *y*, *z*, разделённые пробелом. Создадим файл данных **fwd3d.dat**:

```
-40000 30000 0
```

Выполним скрипт в командной строке:

```
$ python forwrd3d.py fwd3d.dat
```

Координаты на выходе:

```
64.63992461 45.62743323 695.578
```

Запишем полученные координаты в файл результатов **inv3d.dat**:

```
$ python forwrd3d.py fwd3d.dat > inv3d.dat
```

### <a id="Пересчёт_геодезических_координат_в_топоцентрические"></a>Пересчёт геодезических координат в топоцентрические

В этом примере программы явно задаются параметры эллипсоида *a*, *f* и геодезические координаты начала топоцентрической системы *B*₀, *L*₀, *H*₀. Координаты точек *B*, *L*, *H* читаются из файла данных и пересчитанные значения *x*, *y*, *z* выводятся в консоль.

```python
from sys import argv
import math
import spheroid

script, fn = argv

a, f = 6378137., 1./298.257223563 # WGS 84

lat0, lon0, hgt0 = math.radians(65.), math.radians(45.), 500.

fp = open(fn, 'r')
for line in fp:
    lat, lon, hgt = map(float, line.split(" "))
    lat = math.radians(lat)
    lon = math.radians(lon)
    x, y, z = spheroid.inverse3d(lat0, lon0, hgt0, lat, lon, hgt, a, f)
    print "%.3f %.3f %.3f" % (x, y, z)
fp.close()
```

Этот скрипт находится в архиве [Spheroid.zip](/images/wiki/geodesic-coords/Spheroid.zip "Spheroid.zip") в файле **invers3d.py**.

Файл данных должен содержать в каждой строке координаты одной точки *B*, *L*, *H*, разделённые пробелом. Используем в качестве файла данных созданный выше **inv3d.dat**:

```
64.63992461 45.62743323 695.578
```

Выполним скрипт в командной строке:

```
$ python invers3d.py inv3d.dat
```

Координаты на выходе:

```
-40000.000 30000.000 0.000
```

## <a id="Ссылки"></a>Ссылки

- [Robert Burtch, A Comparison of Methods Used in Rectangular to Geodetic Coordinate Transformations, 2006](http://citeseerx.ist.psu.edu/viewdoc/download?doi=10.1.1.139.7504&amp;rep=rep1&amp;type=pdf)
