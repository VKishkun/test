---
title: 'Вычисление площади полигона на сфере и на эллипсоиде'
ann: 'Рассматривается известный способ вычисления площади сферического полигона по сферическому избытку. Предлагается расширение этого подхода на поверхность эллипсоида. Приводится пример программной реализации на языке Питон.'
created: 2014-03-14
authors:
  - name: 'ErnieBoyd'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=10457'
forumThread: 16180
---

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Общие положения](#Общие_положения)
  - [1.1 Полный поворот контура](#Полный_поворот_контура)
- [2 Площадь полигона на сфере](#Площадь_полигона_на_сфере)
  - [2.1 Сферический избыток](#Сферический_избыток)
  - [2.2 Алгоритм вычисления площади](#Алгоритм_вычисления_площади)
  - [2.3 Радиус сферы](#Радиус_сферы)
  - [2.4 Площадь малого полигона](#Площадь_малого_полигона)
- [3 Площадь полигона на эллипсоиде](#Площадь_полигона_на_эллипсоиде)
  - [3.1 Параметры эллипсоида](#Параметры_эллипсоида)
  - [3.2 Классический способ](#Классический_способ)
  - [3.3 Эквивалентное отображение](#Эквивалентное_отображение)
  - [3.4 Алгоритм вычисления площади](#Алгоритм_вычисления_площади_2)
  - [3.5 Замечания](#Замечания)
- [4 Программная реализация](#Программная_реализация)
  - [4.1 Вспомогательные функции](#Вспомогательные_функции)
  - [4.2 Программа](#Программа)
- [5 Ссылки](#Ссылки)

## <a id="Общие_положения"></a>Общие положения

<div class="thumb tright"><div class="thumbinner" style="width:292px;"><a href="/images/wiki/polygon-area-sphere-ellipsoid/Spherical-polygon.png" class="image"><img alt="" src="/images/wiki/polygon-area-sphere-ellipsoid/Spherical-polygon.png" decoding="async" width="290" height="290" class="thumbimage"></a>  <div class="thumbcaption">Многоугольник на сфере</div></div></div>

Определим полигон как простой [многоугольник](http://ru.wikipedia.org/wiki/%D0%9C%D0%BD%D0%BE%D0%B3%D0%BE%D1%83%D0%B3%D0%BE%D0%BB%D1%8C%D0%BD%D0%B8%D0%BA) — участок поверхности, ограниченный замкнутой полилинией без самопересечений.

Полилиния в свою очередь — [ломаная](http://ru.wikipedia.org/wiki/%D0%9B%D0%BE%D0%BC%D0%B0%D0%BD%D0%B0%D1%8F), образованная отрезками [геодезических линий](http://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D0%BB%D0%B8%D0%BD%D0%B8%D1%8F).

Геодезическая линия на плоскости — это прямая; геодезическая линия на сфере — дуга большой окружности.

### <a id="Полный_поворот_контура"></a>Полный поворот контура

В общем случае определение площади многоугольника на искривлённой поверхности — нетривиальная задача. Нужно интегрировать по поверхности с пределами, заданными неявно. К счастью, математика может предложить обходные пути решения задачи.

<div class="thumb tleft"><div class="thumbinner" style="width:219px;"><a href="/images/wiki/polygon-area-sphere-ellipsoid/Vertex-angles.png" class="image"><img alt="" src="/images/wiki/polygon-area-sphere-ellipsoid/Vertex-angles.png" decoding="async" width="217" height="217" class="thumbimage"></a>  <div class="thumbcaption">Углы при вершине полигона</div></div></div>

Представим себе точку, движущуюся вдоль контура полигона. Вершины являются точками поворота. Внутренний угол при вершине *θ* равен разности азимутов направлений *α* в предыдущую и следующую вершины, а поворот есть угол *τ*, смежный внутреннему:

<dl><dd><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle {\begin{aligned}\theta _{i}&#x26;=\alpha _{i,i-1}-\alpha _{i,i+1}\\\tau _{i}&#x26;=\pi -\theta _{i}\end{aligned}}}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<mrow class="MJX-TeXAtom-ORD">
<mtable columnalign="right left right left right left right left right left right left" rowspacing="3pt" columnspacing="0em 2em 0em 2em 0em 2em 0em 2em 0em 2em 0em" displaystyle="true">
<mtr>
<mtd>
<msub>
<mi>θ</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>i</mi>
</mrow>
</msub>
</mtd>
<mtd>
<mi></mi>
<mo>=</mo>
<msub>
<mi>α</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>i</mi>
<mo>,</mo>
<mi>i</mi>
<mo>−</mo>
<mn>1</mn>
</mrow>
</msub>
<mo>−</mo>
<msub>
<mi>α</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>i</mi>
<mo>,</mo>
<mi>i</mi>
<mo>+</mo>
<mn>1</mn>
</mrow>
</msub>
</mtd>
</mtr>
<mtr>
<mtd>
<msub>
<mi>τ</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>i</mi>
</mrow>
</msub>
</mtd>
<mtd>
<mi></mi>
<mo>=</mo>
<mi>π</mi>
<mo>−</mo>
<msub>
<mi>θ</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>i</mi>
</mrow>
</msub>
</mtd>
</mtr>
</mtable>
</mrow>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle {\begin{aligned}\theta _{i}&#x26;=\alpha _{i,i-1}-\alpha _{i,i+1}\\\tau _{i}&#x26;=\pi -\theta _{i}\end{aligned}}}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/55e43afda3698b2cd6875a2bd415217289ca02bc.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.505ex; width:19.406ex; height:6.176ex;" alt="{\displaystyle {\begin{aligned}\theta _{i}&#x26;=\alpha _{i,i-1}-\alpha _{i,i+1}\\\tau _{i}&#x26;=\pi -\theta _{i}\end{aligned}}}"></span></dd></dl>

На евклидовой плоскости, обойдя любой замкнутый контур без самопересечений, точка совершает поворот ровно на одну окружность — 360°, или 2*π* радиан. В случае многоугольника этот поворот складывается из суммы поворотов в вершинах.

На поверхности с ненулевой гауссовой кривизной общий поворот отличается от 2*π* на величину избытка или недостатка, пропорционального кривизне поверхности и площади фигуры.

## <a id="Площадь_полигона_на_сфере"></a>Площадь полигона на сфере

### <a id="Сферический_избыток"></a>Сферический избыток

В общем случае кривизна поверхности меняется в каждой точке, но не на сфере! Кривизна сферы постоянна, и площадь замкнутой фигуры однозначно соотносится с полным поворотом контура.

Отличие полного поворота от 2*π* радиан называется сферическим избытком или эксцессом *ε*, который пропорционален площади полигона *S*:

<dl><dd><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle {\begin{aligned}\varepsilon &#x26;=2\pi -\displaystyle \sum _{i=1}^{n}\tau _{i}\\S&#x26;=\varepsilon R^{2}\end{aligned}}}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<mrow class="MJX-TeXAtom-ORD">
<mtable columnalign="right left right left right left right left right left right left" rowspacing="3pt" columnspacing="0em 2em 0em 2em 0em 2em 0em 2em 0em 2em 0em" displaystyle="true">
<mtr>
<mtd>
<mi>ε</mi>
</mtd>
<mtd>
<mi></mi>
<mo>=</mo>
<mn>2</mn>
<mi>π</mi>
<mo>−</mo>
<mstyle displaystyle="true" scriptlevel="0">
<munderover>
<mo>∑</mo>
<mrow class="MJX-TeXAtom-ORD">
<mi>i</mi>
<mo>=</mo>
<mn>1</mn>
</mrow>
<mrow class="MJX-TeXAtom-ORD">
<mi>n</mi>
</mrow>
</munderover>
<msub>
<mi>τ</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>i</mi>
</mrow>
</msub>
</mstyle>
</mtd>
</mtr>
<mtr>
<mtd>
<mi>S</mi>
</mtd>
<mtd>
<mi></mi>
<mo>=</mo>
<mi>ε</mi>
<msup>
<mi>R</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
</mtd>
</mtr>
</mtable>
</mrow>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle {\begin{aligned}\varepsilon &#x26;=2\pi -\displaystyle \sum _{i=1}^{n}\tau _{i}\\S&#x26;=\varepsilon R^{2}\end{aligned}}}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/2e6e6da587dd9300c289b3602467f799de9d423e.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -4.505ex; width:16.242ex; height:10.176ex;" alt="{\displaystyle {\begin{aligned}\varepsilon &#x26;=2\pi -\displaystyle \sum _{i=1}^{n}\tau _{i}\\S&#x26;=\varepsilon R^{2}\end{aligned}}}"></span></dd></dl>

где *R* — радиус сферы.

### <a id="Алгоритм_вычисления_площади"></a>Алгоритм вычисления площади

Пусть *n*-угольник задан координатами вершин *φ<sub>i</sub>*, *λ<sub>i</sub>*, где *φ<sub>i</sub>* — широта *i*-ой вершины, *λ<sub>i</sub>* — долгота, *i* = 1, … , *n*.

1. Для каждой стороны из решения [обратной геодезической задачи](/qa/sphere-geodesic-invert-problem/) для её конечных вершин находим прямые и обратные азимуты *α*<sub><i>i</i>, <i>i</i>+1</sub> и *α*<sub><i>i</i>+1, <i>i</i></sub>.
2. Для каждой вершины по азимутам *α*<sub><i>i</i>, <i>i</i>−1</sub> в предыдущую и *α*<sub><i>i</i>, <i>i</i>+1</sub> в последующую вершины находим поворот *τ<sub>i</sub>* и добавляем его к полному повороту *τ*.
3. Вычисляем сферический избыток *ε*.
4. Вычисляем площадь полигона *S*.

### <a id="Радиус_сферы"></a>Радиус сферы

В геодезической и картографической практике в качестве модели Земли принимают эллипсоид вращения, характеризуемый величинами экваториального радиуса *a* и сжатия *f*. Соответствующая сфера должна иметь такую же площадь, как и принимаемый за основу эллипсоид. Такая сфера называется эквивалентной (*authalic sphaera* по латыни).

Ниже мы приведём формулы вычисления радиуса эквивалентной сферы по параметрам эллипсоида. Пока же поближе посмотрим на пару-тройку популярных программных пакетов.

**MapInfo** вычисляет площади на сфере по умолчанию. Несложные эксперименты («реверс-инжиниринг») показывает, что радиус сферы не зависит от того, на каком эллипсоиде построена координатная система обрабатываемых данных, — он всегда равен 6370997 метров ровно. Анализ используемых земных эллипсоидов показывает, что это соответствует радиусу эквивалентной сферы эллипсоида Кларка 1866 года, определяемого величинами экаториального радиуса *a* = 6378206.4 м и полярного радиуса *b* = 6356583.8 м; точное значение радиуса *R<sub>auth</sub>* = 6370997.2406 м, округлённое до метра — 6370997 м.

Выбор именно этого радиуса не случаен: эллипсоид Кларка 1866 пока ещё широко используется в странах Северной Америки в картографических и кадастровых целях.

В большинстве своём программы GIS не вычисляют площадей на сфере. Тем не менее, в картографических целях **ArcGIS** включает два эллипсоида с характерными названиями: `“Authalic sphere (ARCINFO)”` (код `“SPHEROID["Sphere_ARC_INFO",6370997,0]”`) и более новый `“Authalic sphere”` (код `“SPHEROID["Sphere",6371000,0]”`).

В пакете **PROJ.4** также имеется эллипсоид `“sphere”`: параметры `“a=6370997.0”`, `“b=6370997.0”`, описание `“Normal Sphere (r=6370997)”`.

### <a id="Площадь_малого_полигона"></a>Площадь малого полигона

Если полигон настолько мал, что сферический избыток сравним с погрешностью его вычисления, можно перейти к вычислениям площади на плоскости.

Для промежуточной по размерам зоны имеется следующий вариант решения проблемы. Полигон разбивается на сферические треугольники, как показано на рисунке пунктирными линиями. Решаются обратные задачи для каждой линии, из чего находятся длины сторон *a*, *b*, *c* и внутренние углы *A*, *B*, *C* каждого треугольника. После этого эксцессы *ε<sub>j</sub>* треугольников вычисляются, например, по первой формуле Каньоли:

<dl><dd><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle \sin {\frac {\varepsilon }{2}}={\frac {\sin {\frac {a}{2}}\sin {\frac {b}{2}}}{\cos {\frac {c}{2}}}}\sin C}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<mi>sin</mi>
<mo>⁡</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mi>ε</mi>
<mn>2</mn>
</mfrac>
</mrow>
<mo>=</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mrow>
<mi>sin</mi>
<mo>⁡</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mi>a</mi>
<mn>2</mn>
</mfrac>
</mrow>
<mi>sin</mi>
<mo>⁡</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mi>b</mi>
<mn>2</mn>
</mfrac>
</mrow>
</mrow>
<mrow>
<mi>cos</mi>
<mo>⁡</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mi>c</mi>
<mn>2</mn>
</mfrac>
</mrow>
</mrow>
</mfrac>
</mrow>
<mi>sin</mi>
<mo>⁡</mo>
<mi>C</mi>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle \sin {\frac {\varepsilon }{2}}={\frac {\sin {\frac {a}{2}}\sin {\frac {b}{2}}}{\cos {\frac {c}{2}}}}\sin C}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/4b342f4d2933e61fe0b95aded2575a2bb48d95d9.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -3.005ex; width:24.808ex; height:7.676ex;" alt="{\displaystyle \sin {\frac {\varepsilon }{2}}={\frac {\sin {\frac {a}{2}}\sin {\frac {b}{2}}}{\cos {\frac {c}{2}}}}\sin C}"></span></dd></dl>

В итоге находится суммарный эксцесс *ε* = ∑*ε<sub>j</sub>* и вычисляется площадь *S*.

В учебниках сферической тригонометрии можно найти и другие формулы вычисления сферического избытка в треугольнике.

## <a id="Площадь_полигона_на_эллипсоиде"></a>Площадь полигона на эллипсоиде

### <a id="Параметры_эллипсоида"></a>Параметры эллипсоида

Обычно эллипсоид задаётся такими параметрами, как экваториальный радиус *a* и сжатие *f*. Часто в качестве второго параметра приводят полярный радиус *b*. Эти величины связаны простыми соотношениями:

<dl><dd><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle b=a(1-f)\qquad f=1-{\dfrac {b}{a}}}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<mi>b</mi>
<mo>=</mo>
<mi>a</mi>
<mo stretchy="false">(</mo>
<mn>1</mn>
<mo>−</mo>
<mi>f</mi>
<mo stretchy="false">)</mo>
<mspace width="2em"></mspace>
<mi>f</mi>
<mo>=</mo>
<mn>1</mn>
<mo>−</mo>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<mfrac>
<mi>b</mi>
<mi>a</mi>
</mfrac>
</mstyle>
</mrow>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle b=a(1-f)\qquad f=1-{\dfrac {b}{a}}}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/471a1575cefd5969a4f76e9f22eb0e1358c27e33.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -1.838ex; width:27.508ex; height:5.343ex;" alt="{\displaystyle b=a(1-f)\qquad f=1-{\dfrac {b}{a}}}"></span></dd></dl>

Из основных параметров выводятся другие: полярный радиус кривизны *c*, эксцентриситет *e*, второй эксентриситет *e′*:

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

### <a id="Классический_способ"></a>Классический способ

Можно получать площади интегрированием по поверхности. Это сложно, поскольку пределы интегрирования в полигоне заданы неявно, но вполне реализуемо численными методами.

Однако можно воспользоваться тем фактом, что средний по азимутам радиус кривизны поверхности эллипсоида является медленно меняющейся функцией широты:

<dl><dd><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle R={\frac {c}{1+e&#x27;^{2}\cos ^{2}\varphi }}}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<mi>R</mi>
<mo>=</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mi>c</mi>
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
<msup>
<mi>cos</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
<mo>⁡</mo>
<mi>φ</mi>
</mrow>
</mfrac>
</mrow>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle R={\frac {c}{1+e'^{2}\cos ^{2}\varphi }}}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/43899c0ccfa73a634eab0d80d36bec45d9a9927f.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.505ex; width:18.751ex; height:5.343ex;" alt="{\displaystyle R={\frac {c}{1+e&#x27;^{2}\cos ^{2}\varphi }}}"></span></dd></dl>

В классическом способе для данной территории поверхность эллипсоида представляется сферой с радиусом, равным радиусу кривизны *R* на средней широте этой территории. Если территория имеет значительное простирание по широте, придётся её разбивать на более мелкие фигуры. Таким образом, мы вновь обращаемся к технике работы с малыми полигонами, описанной чуть выше.

Классический способ издавна использовался при обработке измерений в геодезических сетях. Геодезистам не приходилось искуственно разбивать полигоны на треугольники, они уже были разбиты: в вершинах находились геодезические пункты, углы и/или длины сторон в каждом треугольнике измерялись. Отличалась только цель вычисления сферического избытка: он определялся не для установления площади, а для нахождения теоретической суммы углов в треугольниках.

Характерные размеры треугольников определялись дальностью видимости между *сигналами* — вышками, установленными над центрами, — и составляли первые десятки километров, т.е. десятые доли процента от радиуса Земли.

При обработке вычислялся общий радиус кривизны по средней широте территории работ. Этого было достаточно для нахождения сферического избытка. Однако для нахождения площадей точнее будет вычислять радиус кривизны индивидуально для каждого треугольника по широте его центра.

Для огромной территории, заданной контуром без готового разбиения на достаточно мелкие фигуры, применение классического метода затруднительно.

### <a id="Эквивалентное_отображение"></a>Эквивалентное отображение

Речь идёт об отображении поверхности эллипсоида на сферу. В математической картографии это распространённый подход, поскольку математика на сфере намного проще, чем на эллипсоиде. В данном случае необходимо совершить отображение, при котором сохраняются площади объектов — эквивалентное отображение. Площадь эквивалентной сферы равна площади поверхности эллипсоида. Приведём пару представлений радиуса этой сферы *R<sub>auth</sub>*:

<dl><dd><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle R_{auth}={\sqrt {{\frac {a^{2}}{2}}+{\frac {b^{2}}{2}}{\frac {\operatorname {Arth\,} e}{e}}}}=b{\sqrt {1+{\frac {2}{3}}e^{2}+{\frac {3}{5}}e^{4}+{\frac {4}{7}}e^{6}+\cdots }}}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<msub>
<mi>R</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>a</mi>
<mi>u</mi>
<mi>t</mi>
<mi>h</mi>
</mrow>
</msub>
<mo>=</mo>
<mrow class="MJX-TeXAtom-ORD">
<msqrt>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<msup>
<mi>a</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
<mn>2</mn>
</mfrac>
</mrow>
<mo>+</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<msup>
<mi>b</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
<mn>2</mn>
</mfrac>
</mrow>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mrow>
<mrow class="MJX-TeXAtom-OP MJX-fixedlimits">
<mi mathvariant="normal">A</mi>
<mi mathvariant="normal">r</mi>
<mi mathvariant="normal">t</mi>
<mi mathvariant="normal">h</mi>
<mspace width="thinmathspace"></mspace>
</mrow>
<mo>⁡</mo>
<mi>e</mi>
</mrow>
<mi>e</mi>
</mfrac>
</mrow>
</msqrt>
</mrow>
<mo>=</mo>
<mi>b</mi>
<mrow class="MJX-TeXAtom-ORD">
<msqrt>
<mn>1</mn>
<mo>+</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mn>2</mn>
<mn>3</mn>
</mfrac>
</mrow>
<msup>
<mi>e</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
<mo>+</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mn>3</mn>
<mn>5</mn>
</mfrac>
</mrow>
<msup>
<mi>e</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>4</mn>
</mrow>
</msup>
<mo>+</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mn>4</mn>
<mn>7</mn>
</mfrac>
</mrow>
<msup>
<mi>e</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>6</mn>
</mrow>
</msup>
<mo>+</mo>
<mo>⋯</mo>
</msqrt>
</mrow>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle R_{auth}={\sqrt {{\frac {a^{2}}{2}}+{\frac {b^{2}}{2}}{\frac {\operatorname {Arth\,} e}{e}}}}=b{\sqrt {1+{\frac {2}{3}}e^{2}+{\frac {3}{5}}e^{4}+{\frac {4}{7}}e^{6}+\cdots }}}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/5afc0fed0f43217a791422b48fff61b27c59cb1b.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.338ex; width:61.239ex; height:6.343ex;" alt="{\displaystyle R_{auth}={\sqrt {{\frac {a^{2}}{2}}+{\frac {b^{2}}{2}}{\frac {\operatorname {Arth\,} e}{e}}}}=b{\sqrt {1+{\frac {2}{3}}e^{2}+{\frac {3}{5}}e^{4}+{\frac {4}{7}}e^{6}+\cdots }}}"></span></dd></dl>

При эквивалентном отображении долгота на эллипсоиде *λ* равна долготе на эквивалентной сфере, а геодезической широте на эллипсоиде *φ* соответствует так называемая эквивалентная широта на сфере *β*:

<dl><dd><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle {\begin{aligned}\beta =\varphi &#x26;-\left({\frac {1}{3}}e^{2}+{\frac {31}{180}}e^{4}+{\frac {59}{560}}e^{6}+\cdots \right)\sin 2\varphi +\left({\frac {17}{360}}e^{4}+{\frac {61}{1260}}e^{6}+\cdots \right)\sin 4\varphi -\\&#x26;-\left({\frac {383}{45360}}e^{6}+\cdots \right)\sin 6\varphi +\cdots \end{aligned}}}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<mrow class="MJX-TeXAtom-ORD">
<mtable columnalign="right left right left right left right left right left right left" rowspacing="3pt" columnspacing="0em 2em 0em 2em 0em 2em 0em 2em 0em 2em 0em" displaystyle="true">
<mtr>
<mtd>
<mi>β</mi>
<mo>=</mo>
<mi>φ</mi>
</mtd>
<mtd>
<mi></mi>
<mo>−</mo>
<mrow>
<mo>(</mo>
<mrow>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mn>1</mn>
<mn>3</mn>
</mfrac>
</mrow>
<msup>
<mi>e</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
<mo>+</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mn>31</mn>
<mn>180</mn>
</mfrac>
</mrow>
<msup>
<mi>e</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>4</mn>
</mrow>
</msup>
<mo>+</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mn>59</mn>
<mn>560</mn>
</mfrac>
</mrow>
<msup>
<mi>e</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>6</mn>
</mrow>
</msup>
<mo>+</mo>
<mo>⋯</mo>
</mrow>
<mo>)</mo>
</mrow>
<mi>sin</mi>
<mo>⁡</mo>
<mn>2</mn>
<mi>φ</mi>
<mo>+</mo>
<mrow>
<mo>(</mo>
<mrow>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mn>17</mn>
<mn>360</mn>
</mfrac>
</mrow>
<msup>
<mi>e</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>4</mn>
</mrow>
</msup>
<mo>+</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mn>61</mn>
<mn>1260</mn>
</mfrac>
</mrow>
<msup>
<mi>e</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>6</mn>
</mrow>
</msup>
<mo>+</mo>
<mo>⋯</mo>
</mrow>
<mo>)</mo>
</mrow>
<mi>sin</mi>
<mo>⁡</mo>
<mn>4</mn>
<mi>φ</mi>
<mo>−</mo>
</mtd>
</mtr>
<mtr>
<mtd></mtd>
<mtd>
<mi></mi>
<mo>−</mo>
<mrow>
<mo>(</mo>
<mrow>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mn>383</mn>
<mn>45360</mn>
</mfrac>
</mrow>
<msup>
<mi>e</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>6</mn>
</mrow>
</msup>
<mo>+</mo>
<mo>⋯</mo>
</mrow>
<mo>)</mo>
</mrow>
<mi>sin</mi>
<mo>⁡</mo>
<mn>6</mn>
<mi>φ</mi>
<mo>+</mo>
<mo>⋯</mo>
</mtd>
</mtr>
</mtable>
</mrow>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle {\begin{aligned}\beta =\varphi &#x26;-\left({\frac {1}{3}}e^{2}+{\frac {31}{180}}e^{4}+{\frac {59}{560}}e^{6}+\cdots \right)\sin 2\varphi +\left({\frac {17}{360}}e^{4}+{\frac {61}{1260}}e^{6}+\cdots \right)\sin 4\varphi -\\&#x26;-\left({\frac {383}{45360}}e^{6}+\cdots \right)\sin 6\varphi +\cdots \end{aligned}}}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/d253e7eef6c6058d69d6a154d41b76c6ce6cef10.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -5.671ex; width:84.45ex; height:12.509ex;" alt="{\displaystyle {\begin{aligned}\beta =\varphi &#x26;-\left({\frac {1}{3}}e^{2}+{\frac {31}{180}}e^{4}+{\frac {59}{560}}e^{6}+\cdots \right)\sin 2\varphi +\left({\frac {17}{360}}e^{4}+{\frac {61}{1260}}e^{6}+\cdots \right)\sin 4\varphi -\\&#x26;-\left({\frac {383}{45360}}e^{6}+\cdots \right)\sin 6\varphi +\cdots \end{aligned}}}"></span></dd></dl>

Ряд такого вида называется тригонометрическим.

### <a id="Алгоритм_вычисления_площади_2"></a>Алгоритм вычисления площади

Пусть *n*-угольник задан координатами вершин *φ<sub>i</sub>*, *λ<sub>i</sub>*, где *φ<sub>i</sub>* — широта *i*-ой вершины, *λ<sub>i</sub>* — долгота, *i* = 1, … , *n*.

Алгоритм вычисления площади на эллипсоиде с использованием эквивалентного отображения совпадает с алгоритмом для сферы, только в начале вставим переход от геодезических широт к эквивалентным.

1. Для каждой вершины по геодезической широте *φ<sub>i</sub>* вычисляем эквивалентную широту *β<sub>i</sub>*.
2. Для каждой стороны из решения [обратной геодезической задачи](/qa/sphere-geodesic-invert-problem/) для её конечных вершин находим прямые и обратные азимуты *α*<sub><i>i</i>, <i>i</i>+1</sub> и *α*<sub><i>i</i>+1, <i>i</i></sub>.
3. Для каждой вершины по азимутам *α*<sub><i>i</i>, <i>i</i>−1</sub> в предыдущую и *α*<sub><i>i</i>, <i>i</i>+1</sub> в последующую вершины находим поворот *τ<sub>i</sub>* и добавляем его к полному повороту *τ*.
4. Вычисляем сферический избыток *ε*.
5. Вычисляем площадь полигона *S*.

### <a id="Замечания"></a>Замечания

Важно помнить, что геодезическая линия на эллипсоиде не отображается в дугу большой окружности на сфере. Правда, отличие становится заметным лишь при длинах сторон, сравнимых с размерами Земли. Так, при самом неудачном положении линии длиной 4 тысячи километров «провисание» в середине приближается к пяти километрам. Для линий, вытянутых вдоль меридианов, «провисание» отсутствует.

В каждую длинную сторону, не являющуюся отрезком меридиана, следует вставлять дополнительные вершины. Для этого надо решать одну обратную и много прямых геодезических задач, только не на сфере, а на эллипсоиде, используя алгоритмы сфероидической геодезии. Только после этого можно пересчитывать геодезические широты промежуточных узлов в широты эквивалентные. Чем короче полученные отрезки, тем меньше расхождение между дугой большой окружности на эквивалентной сфере и отображением геодезической линии. Можно сделать процедуру вставки итеративной, т.е. добавлять точки до сходимости площади в пределах заданной точности.

К счастью, береговые линии и границы государств обычно образованы сравнительно короткими отрезками полилиний. А длинные границы полярных владений вытянуты вдоль меридианов, которые являются геодезическими линиями.

Отрезки параллелей, напротив, геодезическими линиями не являются. Вдоль геодезической линии поворот по определению равен нулю. Параллель же является кривой линией на поверхности. Замечательно, что кривизна её постоянна, что даёт простую зависимость поворота вдоль отрезка параллели от широты и разности долгот:

<dl><dd><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle \Delta \tau =\left(\lambda _{1}-\lambda _{2}\right)\sin \beta }">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<mi mathvariant="normal">Δ</mi>
<mi>τ</mi>
<mo>=</mo>
<mrow>
<mo>(</mo>
<mrow>
<msub>
<mi>λ</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>1</mn>
</mrow>
</msub>
<mo>−</mo>
<msub>
<mi>λ</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msub>
</mrow>
<mo>)</mo>
</mrow>
<mi>sin</mi>
<mo>⁡</mo>
<mi>β</mi>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle \Delta \tau =\left(\lambda _{1}-\lambda _{2}\right)\sin \beta }</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/71970cca3d4a62ec4512527a5a8f73e1e03f6647.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.838ex; width:20.667ex; height:2.843ex;" alt="{\displaystyle \Delta \tau =\left(\lambda _{1}-\lambda _{2}\right)\sin \beta }"></span></dd></dl>

Вместе с тем фактом, что азимуты начальных и конечных направлений параллелей всегда равны 90° либо 270°, это позволяет легко вычислять повороты контуров, составленных частично отрезками геодезических, а частично отрезками параллелей. В частности, если территория является сфероидической трапецией, ограниченной отрезками двух меридианов и двух параллелей, получаем следующую формулу вычисления площади:

<dl><dd><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle S=R_{auth}^{2}(\lambda _{2}-\lambda _{1})(\sin \beta _{2}-\sin \beta _{1})}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<mi>S</mi>
<mo>=</mo>
<msubsup>
<mi>R</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>a</mi>
<mi>u</mi>
<mi>t</mi>
<mi>h</mi>
</mrow>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msubsup>
<mo stretchy="false">(</mo>
<msub>
<mi>λ</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msub>
<mo>−</mo>
<msub>
<mi>λ</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>1</mn>
</mrow>
</msub>
<mo stretchy="false">)</mo>
<mo stretchy="false">(</mo>
<mi>sin</mi>
<mo>⁡</mo>
<msub>
<mi>β</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msub>
<mo>−</mo>
<mi>sin</mi>
<mo>⁡</mo>
<msub>
<mi>β</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>1</mn>
</mrow>
</msub>
<mo stretchy="false">)</mo>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle S=R_{auth}^{2}(\lambda _{2}-\lambda _{1})(\sin \beta _{2}-\sin \beta _{1})}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/f4c1a3249a9d0fc387cf14248e0bd04c33e4cff5.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -1.005ex; width:35.288ex; height:3.176ex;" alt="{\displaystyle S=R_{auth}^{2}(\lambda _{2}-\lambda _{1})(\sin \beta _{2}-\sin \beta _{1})}"></span></dd></dl>

где *λ*₁ и *λ*₂ — долготы западной и восточной границ, *β*₁ и *β*₂ — эквивалентные широты южной и северной границ.

## <a id="Программная_реализация"></a>Программная реализация

Создадим скрипт на языке Питон, предназначенный для вычисления площади полигона на эллипсоиде. Используем эквивалентное отображение эллипсоида на сферу, на которой и будет вычисляться площадь.

Эллипсоид зададим большой полуосью *a* и сжатием *f*. Скрипт должен работать и для сферы; в этом случае в качестве *a* задаётся радиус сферы, а *f* приравнивается нулю.

Данные должны будут читаться из файла.

### <a id="Вспомогательные_функции"></a>Вспомогательные функции

Создадим несколько функций. Во-первых, нам понадобится реализация степенного ряда:

```python
# степенной ряд
def powSeries(x, p1, p2, p3):
    return (p1 + (p2 + p3 * x) * x) * x
```

Она облегчит нам вычисление радиуса эквивалентной сферы и коэффициентов тригонометрического ряда:

```python
# инициализация эквивалентной сферы
def init(a, f):
    b = a * (1. - f)
    e2 = f * (2. - f)
    R_auth = b * math.sqrt(1. + powSeries(e2, 2./3., 3./5., 4./7.))
    to_auth_2 = powSeries(e2, -1./3., -31./180., -59./560.)
    to_auth_4 = powSeries(e2, 0., 17./360., 61./1260.)
    to_auth_6 = powSeries(e2, 0., 0., -383./45360.)
    return (R_auth, to_auth_2, to_auth_4, to_auth_6)
```

Наконец, подготовим реализацию тригонометрического ряда:

```python
# тригонометрический ряд
def trigSeries(x, t2, t4, t6):
    return x + t2 * math.sin(2. * x) + t4 * math.sin(4. * x) + t6 * math.sin(6. * x)
```

Эти функции можно найти в архиве [Auth.zip](/images/wiki/polygon-area-sphere-ellipsoid/Auth.zip "Auth.zip") в файле **auth.py**. Также в архиве находится файл **sph.py**, необходимый для решения обратной геодезической задачи на сфере.

### <a id="Программа"></a>Программа

Напишем программу вычисления площади полигона.

В примере задаются параметры эллипсоида WGS 84, по которым вычисляются радиус эквивалентной сферы и коэффициенты тригонометрического ряда для пересчёта геодезической широты в эквивалентную.

Далее программа читает из файла данных вершины полигона, представленные парами геодезических координат *λ*, *φ*, и по приведённому выше алгоритму вычисляет площадь.

```python
# -*- coding: utf-8 -*-
# вычисление площади сфероидического полигона
from sys import argv
import math
import sph
import auth

script, fname = argv

a, f = 6378.137, 1./298.257223563 # большая полуось и сжатие

# инициализировать эквивалентную сферу
r_auth, to_auth_2, to_auth_4, to_auth_6 = auth.init(a, f)

fp = open(fname, 'r')
tau = 0.
i = 1
for line in fp:
    # прочитать долготу и широту
    lon, lat = map(float, line.split(" "))
    lon = math.radians(lon)
    lat = math.radians(lat)

    # вычислить эквивалентную широту
    lat = auth.trigSeries(lat, to_auth_2, to_auth_4, to_auth_6)
    if i > 1:
        # вычислить прямой азимут Qi - Qi+1
        dist, azi1 = sph.inverse(lat1, lon1, lat, lon)
        if i == 2:
            # запомнить азимут Q1 - Q2
            azi0 = azi1
        else:
            # вычислить поворот в i-й вершине
            tau_i = 0.5 - (azi2 - azi1) / 2. / math.pi
            # нормализовать величину поворота
            tau_i = tau_i - math.floor(tau_i + 0.5)
            # добавить поворот к сумме поворотов
            tau = tau + tau_i
        # вычислить обратный азимут Qi+1 - Qi
        dist, azi2 = sph.inverse(lat, lon, lat1, lon1)
    lon1, lat1 = lon, lat
    i = i + 1
fp.close()

# вычислить поворот в 1-й вершине
tau_i = 0.5 - (azi2 - azi0) / 2. / math.pi
# нормализовать величину поворота
tau_i = tau_i - math.floor(tau_i + 0.5)
# добавить поворот к сумме поворотов
tau = tau + tau_i

# вычислить площадь
area = 2. * math.pi * (1. - math.fabs(tau)) * r_auth ** 2
print "%g" % area
```

Код программы находится в архиве [Auth.zip](/images/wiki/polygon-area-sphere-ellipsoid/Auth.zip "Auth.zip") в файле **area.py**.

Чтобы скрипт был предельно прост, не выполняются некоторые необходимые проверки. Поэтому к данным предъявляются такие требования:

- последняя точка должна совпадать с первой;
- точки не должны дублироваться.

По координатам, использованным при построении рисунка, подготовим файл данных **polygon.dat**:

```
18 -10.812317
-18 10.812317
18 26.565051
-18 52.622632
54 52.622632
54 10.812317
18 -10.812317
```

Выполним скрипт в консоли:

```bash
$ python area.py polygon.dat
```

Вывод программы:

```
3.39532e+07
```

Поскольку большая полуось задавалась в километрах, результат получен в квадратных километрах.

Посмотрев на рисунок, легко заметить, что длины сторон нашего полигона сравнимы с радиусом сферы, и упомянутый выше эффект «провисания» линий может повлиять на точность вычисления площади.

## <a id="Ссылки"></a>Ссылки

- [Задачи на сфере: обратная геодезическая задача](/qa/sphere-geodesic-invert-problem/)
- [Earth radius](http://en.wikipedia.org/wiki/Earth_radius)
- [Краткий справочник по сферической тригонометрии](http://www.pm298.ru/sferich.php)
- [Latitude Developments Connected with Geodesy and Cartography with Tables including a Table for Lambert equal-area Meridional Projection](http://docs.lib.noaa.gov/rescue/cgs_specpubs/QB275U35no671921.pdf)
- [Степанов Н. Н. Сферическая тригонометрия](/docs/books/sphere-trigonometry/sphere-trigonometry.rar)
