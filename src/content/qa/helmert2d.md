---
title: 'Конформное преобразование'
ann: 'Конформное преобразование на плоскости широко используется в геодезии при создании местных координатных систем на небольшие территории, ограниченные размерами населённого пункта.'
created: 2013-03-09
authors:
  - name: 'ErnieBoyd'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=10457'
forumThread: 13066
---

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Введение](#Введение)
- [2 Алгоритм нахождения параметров](#Алгоритм_нахождения_параметров)
  - [2.1 Шаг 1: вычисление взвешенных средних](#Шаг_1:_вычисление_взвешенных_средних)
  - [2.2 Шаг 2: перенос осей в центр масс](#Шаг_2:_перенос_осей_в_центр_масс)
  - [2.3 Шаг 3: вычисление *a*<sub>1</sub> и *b*<sub>1</sub>](#Шаг_3:_вычисление_a1_и_b1)
  - [2.4 Шаг 4: вычисление *a*<sub>0</sub> и *b*<sub>0</sub>](#Шаг_4:_вычисление_a0_и_b0)
  - [2.5 Шаг 5: вычисление невязок](#Шаг_5:_вычисление_невязок)
  - [2.6 Шаг 6: вычисление ключа](#Шаг_6:_вычисление_ключа)
- [3 Пример вычисления параметров](#Пример_вычисления_параметров)
- [4 Пример программной реализации](#Пример_программной_реализации)
- [5 Заключение](#Заключение)
- [6 Примечания](#Примечания)
- [7 Ссылки](#Ссылки)

## <a id="Введение"></a>Введение

Следующие формулы связывают координаты точек *x*, *y*, заданные в местной системе координат (МСК), и координаты *X*, *Y*, заданные в государственной системе координат (ГСК):

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle {\begin{aligned}X&#x26;=X_{0}+m{\big [}(x-x_{0})\cos \theta -(y-y_{0})\sin \theta {\big ]}\\Y&#x26;=Y_{0}+m{\big [}(x-x_{0})\sin \theta +(y-y_{0})\cos \theta {\big ]}\end{aligned}}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mrow class="MJX-TeXAtom-ORD"><mtable columnalign="right left right left right left right left right left right left" rowspacing="3pt" columnspacing="0em 2em 0em 2em 0em 2em 0em 2em 0em 2em 0em" displaystyle="true"><mtr><mtd><mi>X</mi></mtd><mtd><mi></mi><mo>=</mo><msub><mi>X</mi><mrow class="MJX-TeXAtom-ORD"><mn>0</mn></mrow></msub><mo>+</mo><mi>m</mi><mrow class="MJX-TeXAtom-ORD"><mrow class="MJX-TeXAtom-ORD"><mo maxsize="1.2em" minsize="1.2em">&#91;</mo></mrow></mrow><mo stretchy="false">(</mo><mi>x</mi><mo>−</mo><msub><mi>x</mi><mrow class="MJX-TeXAtom-ORD"><mn>0</mn></mrow></msub><mo stretchy="false">)</mo><mi>cos</mi><mo>⁡</mo><mi>θ</mi><mo>−</mo><mo stretchy="false">(</mo><mi>y</mi><mo>−</mo><msub><mi>y</mi><mrow class="MJX-TeXAtom-ORD"><mn>0</mn></mrow></msub><mo stretchy="false">)</mo><mi>sin</mi><mo>⁡</mo><mi>θ</mi><mrow class="MJX-TeXAtom-ORD"><mrow class="MJX-TeXAtom-ORD"><mo maxsize="1.2em" minsize="1.2em">&#93;</mo></mrow></mrow></mtd></mtr><mtr><mtd><mi>Y</mi></mtd><mtd><mi></mi><mo>=</mo><msub><mi>Y</mi><mrow class="MJX-TeXAtom-ORD"><mn>0</mn></mrow></msub><mo>+</mo><mi>m</mi><mrow class="MJX-TeXAtom-ORD"><mrow class="MJX-TeXAtom-ORD"><mo maxsize="1.2em" minsize="1.2em">&#91;</mo></mrow></mrow><mo stretchy="false">(</mo><mi>x</mi><mo>−</mo><msub><mi>x</mi><mrow class="MJX-TeXAtom-ORD"><mn>0</mn></mrow></msub><mo stretchy="false">)</mo><mi>sin</mi><mo>⁡</mo><mi>θ</mi><mo>+</mo><mo stretchy="false">(</mo><mi>y</mi><mo>−</mo><msub><mi>y</mi><mrow class="MJX-TeXAtom-ORD"><mn>0</mn></mrow></msub><mo stretchy="false">)</mo><mi>cos</mi><mo>⁡</mo><mi>θ</mi><mrow class="MJX-TeXAtom-ORD"><mrow class="MJX-TeXAtom-ORD"><mo maxsize="1.2em" minsize="1.2em">&#93;</mo></mrow></mrow></mtd></mtr></mtable></mrow></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle {&#92;begin{aligned}X&#x26;=X&#95;{0}+m{&#92;big &#91;}(x-x&#95;{0})&#92;cos &#92;theta -(y-y&#95;{0})&#92;sin &#92;theta {&#92;big &#93;}&#92;&#92;Y&#x26;=Y&#95;{0}+m{&#92;big &#91;}(x-x&#95;{0})&#92;sin &#92;theta +(y-y&#95;{0})&#92;cos &#92;theta {&#92;big &#93;}&#92;end{aligned}}}</annotation></semantics></math></span><img src="/images/wiki/_math/2a6f75d96cebdefb53fa5a14a02920296f2b684c.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.838ex; width:44.527ex; height:6.843ex;" alt="{\displaystyle {\begin{aligned}X&#x26;=X_{0}+m{\big [}(x-x_{0})\cos \theta -(y-y_{0})\sin \theta {\big ]}\\Y&#x26;=Y_{0}+m{\big [}(x-x_{0})\sin \theta +(y-y_{0})\cos \theta {\big ]}\end{aligned}}}"></span>

где *m* — масштабный множитель, *θ* — угол разворота, *X*<sub>0</sub>, *Y*<sub>0</sub>, *x*<sub>0</sub>, *y*<sub>0</sub> — координаты одного из геодезических пунктов в ГСК и МСК, как правило. Этот набор параметров называется «ключ».

Исходный материал для определения ключа — пары координат пунктов геодезической сети, полученные из независимого уравнивания одних и тех же измерений в МСК и в ГСК<sup id="cite_ref-1" class="reference"><a href="#cite_note-1">&#91;1&#93;</a></sup>. В зависимости от класса пунктам (вернее, соответствующим парам уравнений) назначаются веса *p*.

## <a id="Алгоритм_нахождения_параметров"></a>Алгоритм нахождения параметров

Конформное преобразование представляется следующей математической моделью:

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle {\begin{aligned}X&#x27;&#x26;=a_{0}+a_{1}x-b_{1}y\\Y&#x27;&#x26;=b_{0}+b_{1}x+a_{1}y\end{aligned}}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mrow class="MJX-TeXAtom-ORD"><mtable columnalign="right left right left right left right left right left right left" rowspacing="3pt" columnspacing="0em 2em 0em 2em 0em 2em 0em 2em 0em 2em 0em" displaystyle="true"><mtr><mtd><msup><mi>X</mi><mo>′</mo></msup></mtd><mtd><mi></mi><mo>=</mo><msub><mi>a</mi><mrow class="MJX-TeXAtom-ORD"><mn>0</mn></mrow></msub><mo>+</mo><msub><mi>a</mi><mrow class="MJX-TeXAtom-ORD"><mn>1</mn></mrow></msub><mi>x</mi><mo>−</mo><msub><mi>b</mi><mrow class="MJX-TeXAtom-ORD"><mn>1</mn></mrow></msub><mi>y</mi></mtd></mtr><mtr><mtd><msup><mi>Y</mi><mo>′</mo></msup></mtd><mtd><mi></mi><mo>=</mo><msub><mi>b</mi><mrow class="MJX-TeXAtom-ORD"><mn>0</mn></mrow></msub><mo>+</mo><msub><mi>b</mi><mrow class="MJX-TeXAtom-ORD"><mn>1</mn></mrow></msub><mi>x</mi><mo>+</mo><msub><mi>a</mi><mrow class="MJX-TeXAtom-ORD"><mn>1</mn></mrow></msub><mi>y</mi></mtd></mtr></mtable></mrow></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle {&#92;begin{aligned}X'&#x26;=a&#95;{0}+a&#95;{1}x-b&#95;{1}y&#92;&#92;Y'&#x26;=b&#95;{0}+b&#95;{1}x+a&#95;{1}y&#92;end{aligned}}}</annotation></semantics></math></span><img src="/images/wiki/_math/401ebda3a9f3f755218cb2ddb164100754927215.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.338ex; width:21.317ex; height:5.843ex;" alt="{\displaystyle {\begin{aligned}X&#x27;&#x26;=a_{0}+a_{1}x-b_{1}y\\Y&#x27;&#x26;=b_{0}+b_{1}x+a_{1}y\end{aligned}}}"></span>

Определению подлежат четыре параметра: *a*<sub>0</sub>, *b*<sub>0</sub>, *a*<sub>1</sub>, *b*<sub>1</sub>,.

Очевидно, конформное преобразование является частным случаем аффинного.

### <a id=".D0.A8.D0.B0.D0.B3_1:_.D0.B2.D1.8B.D1.87.D0.B8.D1.81.D0.BB.D0.B5.D0.BD.D0.B8.D0.B5_.D0.B2.D0.B7.D0.B2.D0.B5.D1.88.D0.B5.D0.BD.D0.BD.D1.8B.D1.85_.D1.81.D1.80.D0.B5.D0.B4.D0.BD.D0.B8.D1.85"></a><a id="Шаг_1:_вычисление_взвешенных_средних"></a>Шаг 1: вычисление взвешенных средних

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle x_{c}={\frac {\sum \limits _{i=1}^{n}p_{i}x_{i}}{\sum \limits _{i=1}^{n}p_{i}}}\quad y_{c}={\frac {\sum \limits _{i=1}^{n}p_{i}y_{i}}{\sum \limits _{i=1}^{n}p_{i}}}\quad X_{c}={\frac {\sum \limits _{i=1}^{n}p_{i}X_{i}}{\sum \limits _{i=1}^{n}p_{i}}}\quad Y_{c}={\frac {\sum \limits _{i=1}^{n}p_{i}Y_{i}}{\sum \limits _{i=1}^{n}p_{i}}}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>x</mi><mrow class="MJX-TeXAtom-ORD"><mi>c</mi></mrow></msub><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><munderover><mo movablelimits="false">∑</mo><mrow class="MJX-TeXAtom-ORD"><mi>i</mi><mo>=</mo><mn>1</mn></mrow><mrow class="MJX-TeXAtom-ORD"><mi>n</mi></mrow></munderover><msub><mi>p</mi><mrow class="MJX-TeXAtom-ORD"><mi>i</mi></mrow></msub><msub><mi>x</mi><mrow class="MJX-TeXAtom-ORD"><mi>i</mi></mrow></msub></mrow><mrow><munderover><mo movablelimits="false">∑</mo><mrow class="MJX-TeXAtom-ORD"><mi>i</mi><mo>=</mo><mn>1</mn></mrow><mrow class="MJX-TeXAtom-ORD"><mi>n</mi></mrow></munderover><msub><mi>p</mi><mrow class="MJX-TeXAtom-ORD"><mi>i</mi></mrow></msub></mrow></mfrac></mrow><mspace width="1em"></mspace><msub><mi>y</mi><mrow class="MJX-TeXAtom-ORD"><mi>c</mi></mrow></msub><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><munderover><mo movablelimits="false">∑</mo><mrow class="MJX-TeXAtom-ORD"><mi>i</mi><mo>=</mo><mn>1</mn></mrow><mrow class="MJX-TeXAtom-ORD"><mi>n</mi></mrow></munderover><msub><mi>p</mi><mrow class="MJX-TeXAtom-ORD"><mi>i</mi></mrow></msub><msub><mi>y</mi><mrow class="MJX-TeXAtom-ORD"><mi>i</mi></mrow></msub></mrow><mrow><munderover><mo movablelimits="false">∑</mo><mrow class="MJX-TeXAtom-ORD"><mi>i</mi><mo>=</mo><mn>1</mn></mrow><mrow class="MJX-TeXAtom-ORD"><mi>n</mi></mrow></munderover><msub><mi>p</mi><mrow class="MJX-TeXAtom-ORD"><mi>i</mi></mrow></msub></mrow></mfrac></mrow><mspace width="1em"></mspace><msub><mi>X</mi><mrow class="MJX-TeXAtom-ORD"><mi>c</mi></mrow></msub><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><munderover><mo movablelimits="false">∑</mo><mrow class="MJX-TeXAtom-ORD"><mi>i</mi><mo>=</mo><mn>1</mn></mrow><mrow class="MJX-TeXAtom-ORD"><mi>n</mi></mrow></munderover><msub><mi>p</mi><mrow class="MJX-TeXAtom-ORD"><mi>i</mi></mrow></msub><msub><mi>X</mi><mrow class="MJX-TeXAtom-ORD"><mi>i</mi></mrow></msub></mrow><mrow><munderover><mo movablelimits="false">∑</mo><mrow class="MJX-TeXAtom-ORD"><mi>i</mi><mo>=</mo><mn>1</mn></mrow><mrow class="MJX-TeXAtom-ORD"><mi>n</mi></mrow></munderover><msub><mi>p</mi><mrow class="MJX-TeXAtom-ORD"><mi>i</mi></mrow></msub></mrow></mfrac></mrow><mspace width="1em"></mspace><msub><mi>Y</mi><mrow class="MJX-TeXAtom-ORD"><mi>c</mi></mrow></msub><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><munderover><mo movablelimits="false">∑</mo><mrow class="MJX-TeXAtom-ORD"><mi>i</mi><mo>=</mo><mn>1</mn></mrow><mrow class="MJX-TeXAtom-ORD"><mi>n</mi></mrow></munderover><msub><mi>p</mi><mrow class="MJX-TeXAtom-ORD"><mi>i</mi></mrow></msub><msub><mi>Y</mi><mrow class="MJX-TeXAtom-ORD"><mi>i</mi></mrow></msub></mrow><mrow><munderover><mo movablelimits="false">∑</mo><mrow class="MJX-TeXAtom-ORD"><mi>i</mi><mo>=</mo><mn>1</mn></mrow><mrow class="MJX-TeXAtom-ORD"><mi>n</mi></mrow></munderover><msub><mi>p</mi><mrow class="MJX-TeXAtom-ORD"><mi>i</mi></mrow></msub></mrow></mfrac></mrow></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle x&#95;{c}={&#92;frac {&#92;sum &#92;limits &#95;{i=1}^{n}p&#95;{i}x&#95;{i}}{&#92;sum &#92;limits &#95;{i=1}^{n}p&#95;{i}}}&#92;quad y&#95;{c}={&#92;frac {&#92;sum &#92;limits &#95;{i=1}^{n}p&#95;{i}y&#95;{i}}{&#92;sum &#92;limits &#95;{i=1}^{n}p&#95;{i}}}&#92;quad X&#95;{c}={&#92;frac {&#92;sum &#92;limits &#95;{i=1}^{n}p&#95;{i}X&#95;{i}}{&#92;sum &#92;limits &#95;{i=1}^{n}p&#95;{i}}}&#92;quad Y&#95;{c}={&#92;frac {&#92;sum &#92;limits &#95;{i=1}^{n}p&#95;{i}Y&#95;{i}}{&#92;sum &#92;limits &#95;{i=1}^{n}p&#95;{i}}}}</annotation></semantics></math></span><img src="/images/wiki/_math/0517418f893c7c16623b5418dd40165c38ae3d66.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -5.838ex; width:61.266ex; height:12.843ex;" alt="{\displaystyle x_{c}={\frac {\sum \limits _{i=1}^{n}p_{i}x_{i}}{\sum \limits _{i=1}^{n}p_{i}}}\quad y_{c}={\frac {\sum \limits _{i=1}^{n}p_{i}y_{i}}{\sum \limits _{i=1}^{n}p_{i}}}\quad X_{c}={\frac {\sum \limits _{i=1}^{n}p_{i}X_{i}}{\sum \limits _{i=1}^{n}p_{i}}}\quad Y_{c}={\frac {\sum \limits _{i=1}^{n}p_{i}Y_{i}}{\sum \limits _{i=1}^{n}p_{i}}}}"></span>

### <a id=".D0.A8.D0.B0.D0.B3_2:_.D0.BF.D0.B5.D1.80.D0.B5.D0.BD.D0.BE.D1.81_.D0.BE.D1.81.D0.B5.D0.B9_.D0.B2_.D1.86.D0.B5.D0.BD.D1.82.D1.80_.D0.BC.D0.B0.D1.81.D1.81"></a><a id="Шаг_2:_перенос_осей_в_центр_масс"></a>Шаг 2: перенос осей в центр масс

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle \Delta x_{i}=x_{i}-x_{c}\quad \Delta y_{i}=y_{i}-y_{c}\quad \Delta X_{i}=X_{i}-X_{c}\quad \Delta Y_{i}=Y_{i}-Y_{c}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi mathvariant="normal">Δ</mi><msub><mi>x</mi><mrow class="MJX-TeXAtom-ORD"><mi>i</mi></mrow></msub><mo>=</mo><msub><mi>x</mi><mrow class="MJX-TeXAtom-ORD"><mi>i</mi></mrow></msub><mo>−</mo><msub><mi>x</mi><mrow class="MJX-TeXAtom-ORD"><mi>c</mi></mrow></msub><mspace width="1em"></mspace><mi mathvariant="normal">Δ</mi><msub><mi>y</mi><mrow class="MJX-TeXAtom-ORD"><mi>i</mi></mrow></msub><mo>=</mo><msub><mi>y</mi><mrow class="MJX-TeXAtom-ORD"><mi>i</mi></mrow></msub><mo>−</mo><msub><mi>y</mi><mrow class="MJX-TeXAtom-ORD"><mi>c</mi></mrow></msub><mspace width="1em"></mspace><mi mathvariant="normal">Δ</mi><msub><mi>X</mi><mrow class="MJX-TeXAtom-ORD"><mi>i</mi></mrow></msub><mo>=</mo><msub><mi>X</mi><mrow class="MJX-TeXAtom-ORD"><mi>i</mi></mrow></msub><mo>−</mo><msub><mi>X</mi><mrow class="MJX-TeXAtom-ORD"><mi>c</mi></mrow></msub><mspace width="1em"></mspace><mi mathvariant="normal">Δ</mi><msub><mi>Y</mi><mrow class="MJX-TeXAtom-ORD"><mi>i</mi></mrow></msub><mo>=</mo><msub><mi>Y</mi><mrow class="MJX-TeXAtom-ORD"><mi>i</mi></mrow></msub><mo>−</mo><msub><mi>Y</mi><mrow class="MJX-TeXAtom-ORD"><mi>c</mi></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle &#92;Delta x&#95;{i}=x&#95;{i}-x&#95;{c}&#92;quad &#92;Delta y&#95;{i}=y&#95;{i}-y&#95;{c}&#92;quad &#92;Delta X&#95;{i}=X&#95;{i}-X&#95;{c}&#92;quad &#92;Delta Y&#95;{i}=Y&#95;{i}-Y&#95;{c}}</annotation></semantics></math></span><img src="/images/wiki/_math/1ef675cd9985ca85c21d24768395c99b690dd139.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:65.872ex; height:2.509ex;" alt="{\displaystyle \Delta x_{i}=x_{i}-x_{c}\quad \Delta y_{i}=y_{i}-y_{c}\quad \Delta X_{i}=X_{i}-X_{c}\quad \Delta Y_{i}=Y_{i}-Y_{c}}"></span>

### <a id=".D0.A8.D0.B0.D0.B3_3:_.D0.B2.D1.8B.D1.87.D0.B8.D1.81.D0.BB.D0.B5.D0.BD.D0.B8.D0.B5_a1_.D0.B8_b1"></a><a id="Шаг_3:_вычисление_a1_и_b1"></a>Шаг 3: вычисление *a*<sub>1</sub> и *b*<sub>1</sub>

<table border="0" cellspacing="16">
<tbody><tr>
<td><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle S_{1}=\sum \limits _{i=1}^{n}p_{i}\Delta X_{i}\Delta x_{i}}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<msub>
<mi>S</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>1</mn>
</mrow>
</msub>
<mo>=</mo>
<munderover>
<mo movablelimits="false">∑</mo>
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
<mi>p</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>i</mi>
</mrow>
</msub>
<mi mathvariant="normal">Δ</mi>
<msub>
<mi>X</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>i</mi>
</mrow>
</msub>
<mi mathvariant="normal">Δ</mi>
<msub>
<mi>x</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>i</mi>
</mrow>
</msub>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle S_{1}=\sum \limits _{i=1}^{n}p_{i}\Delta X_{i}\Delta x_{i}}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/030568f854e328ca24a6ab801ae27ac217167416.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -3.005ex; width:20.014ex; height:6.843ex;" alt="{\displaystyle S_{1}=\sum \limits _{i=1}^{n}p_{i}\Delta X_{i}\Delta x_{i}}"></span>
</td>
<td><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle S_{2}=\sum \limits _{i=1}^{n}p_{i}\Delta Y_{i}\Delta y_{i}}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<msub>
<mi>S</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msub>
<mo>=</mo>
<munderover>
<mo movablelimits="false">∑</mo>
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
<mi>p</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>i</mi>
</mrow>
</msub>
<mi mathvariant="normal">Δ</mi>
<msub>
<mi>Y</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>i</mi>
</mrow>
</msub>
<mi mathvariant="normal">Δ</mi>
<msub>
<mi>y</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>i</mi>
</mrow>
</msub>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle S_{2}=\sum \limits _{i=1}^{n}p_{i}\Delta Y_{i}\Delta y_{i}}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/342b3c61078ae24f6821032528e9e91ad93ddfca.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -3.005ex; width:19.25ex; height:6.843ex;" alt="{\displaystyle S_{2}=\sum \limits _{i=1}^{n}p_{i}\Delta Y_{i}\Delta y_{i}}"></span>
</td></tr>
<tr>
<td><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle S_{3}=\sum \limits _{i=1}^{n}p_{i}\Delta Y_{i}\Delta x_{i}}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<msub>
<mi>S</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>3</mn>
</mrow>
</msub>
<mo>=</mo>
<munderover>
<mo movablelimits="false">∑</mo>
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
<mi>p</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>i</mi>
</mrow>
</msub>
<mi mathvariant="normal">Δ</mi>
<msub>
<mi>Y</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>i</mi>
</mrow>
</msub>
<mi mathvariant="normal">Δ</mi>
<msub>
<mi>x</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>i</mi>
</mrow>
</msub>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle S_{3}=\sum \limits _{i=1}^{n}p_{i}\Delta Y_{i}\Delta x_{i}}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/ec39b9850ce6ae7d80f457ec24d4a75605785fc9.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -3.005ex; width:19.44ex; height:6.843ex;" alt="{\displaystyle S_{3}=\sum \limits _{i=1}^{n}p_{i}\Delta Y_{i}\Delta x_{i}}"></span>
</td>
<td><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle S_{4}=\sum \limits _{i=1}^{n}p_{i}\Delta X_{i}\Delta y_{i}}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<msub>
<mi>S</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>4</mn>
</mrow>
</msub>
<mo>=</mo>
<munderover>
<mo movablelimits="false">∑</mo>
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
<mi>p</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>i</mi>
</mrow>
</msub>
<mi mathvariant="normal">Δ</mi>
<msub>
<mi>X</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>i</mi>
</mrow>
</msub>
<mi mathvariant="normal">Δ</mi>
<msub>
<mi>y</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>i</mi>
</mrow>
</msub>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle S_{4}=\sum \limits _{i=1}^{n}p_{i}\Delta X_{i}\Delta y_{i}}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/13c27b784226784e6a2b1c37c795ab5e601040e3.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -3.005ex; width:19.823ex; height:6.843ex;" alt="{\displaystyle S_{4}=\sum \limits _{i=1}^{n}p_{i}\Delta X_{i}\Delta y_{i}}"></span>
</td></tr>
<tr>
<td colspan="2" align="center"><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle S_{5}=\sum \limits _{i=1}^{n}p_{i}\left(\Delta x_{i}^{2}+\Delta y_{i}^{2}\right)}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<msub>
<mi>S</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>5</mn>
</mrow>
</msub>
<mo>=</mo>
<munderover>
<mo movablelimits="false">∑</mo>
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
<mi>p</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>i</mi>
</mrow>
</msub>
<mrow>
<mo>(</mo>
<mrow>
<mi mathvariant="normal">Δ</mi>
<msubsup>
<mi>x</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>i</mi>
</mrow>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msubsup>
<mo>+</mo>
<mi mathvariant="normal">Δ</mi>
<msubsup>
<mi>y</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>i</mi>
</mrow>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msubsup>
</mrow>
<mo>)</mo>
</mrow>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle S_{5}=\sum \limits _{i=1}^{n}p_{i}\left(\Delta x_{i}^{2}+\Delta y_{i}^{2}\right)}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/bcf72175cf3e29a1a19e4eb4477540645157fa89.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -3.005ex; width:25.117ex; height:6.843ex;" alt="{\displaystyle S_{5}=\sum \limits _{i=1}^{n}p_{i}\left(\Delta x_{i}^{2}+\Delta y_{i}^{2}\right)}"></span>
</td></tr>
<tr>
<td><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle a_{1}={\frac {S_{1}+S_{2}}{S_{5}}}}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<msub>
<mi>a</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>1</mn>
</mrow>
</msub>
<mo>=</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mrow>
<msub>
<mi>S</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>1</mn>
</mrow>
</msub>
<mo>+</mo>
<msub>
<mi>S</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msub>
</mrow>
<msub>
<mi>S</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>5</mn>
</mrow>
</msub>
</mfrac>
</mrow>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle a_{1}={\frac {S_{1}+S_{2}}{S_{5}}}}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/c817dffcda9e5f878dc91221c58fe393f44ef360.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.338ex; width:14.017ex; height:5.843ex;" alt="{\displaystyle a_{1}={\frac {S_{1}+S_{2}}{S_{5}}}}"></span>
</td>
<td><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle b_{1}={\frac {S_{3}-S_{4}}{S_{5}}}}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<msub>
<mi>b</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>1</mn>
</mrow>
</msub>
<mo>=</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mrow>
<msub>
<mi>S</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>3</mn>
</mrow>
</msub>
<mo>−</mo>
<msub>
<mi>S</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>4</mn>
</mrow>
</msub>
</mrow>
<msub>
<mi>S</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>5</mn>
</mrow>
</msub>
</mfrac>
</mrow>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle b_{1}={\frac {S_{3}-S_{4}}{S_{5}}}}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/d97f8c91bd9f888b3743fca34853804d37152593.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.338ex; width:13.785ex; height:5.843ex;" alt="{\displaystyle b_{1}={\frac {S_{3}-S_{4}}{S_{5}}}}"></span>
</td></tr></tbody></table>

### <a id=".D0.A8.D0.B0.D0.B3_4:_.D0.B2.D1.8B.D1.87.D0.B8.D1.81.D0.BB.D0.B5.D0.BD.D0.B8.D0.B5_a0_.D0.B8_b0"></a><a id="Шаг_4:_вычисление_a0_и_b0"></a>Шаг 4: вычисление *a*<sub>0</sub> и *b*<sub>0</sub>

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle {\begin{aligned}a_{0}&#x26;=X_{c}-a_{1}x_{c}+b_{1}y_{c}\\b_{0}&#x26;=Y_{c}-b_{1}x_{c}-a_{1}y_{c}\end{aligned}}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mrow class="MJX-TeXAtom-ORD"><mtable columnalign="right left right left right left right left right left right left" rowspacing="3pt" columnspacing="0em 2em 0em 2em 0em 2em 0em 2em 0em 2em 0em" displaystyle="true"><mtr><mtd><msub><mi>a</mi><mrow class="MJX-TeXAtom-ORD"><mn>0</mn></mrow></msub></mtd><mtd><mi></mi><mo>=</mo><msub><mi>X</mi><mrow class="MJX-TeXAtom-ORD"><mi>c</mi></mrow></msub><mo>−</mo><msub><mi>a</mi><mrow class="MJX-TeXAtom-ORD"><mn>1</mn></mrow></msub><msub><mi>x</mi><mrow class="MJX-TeXAtom-ORD"><mi>c</mi></mrow></msub><mo>+</mo><msub><mi>b</mi><mrow class="MJX-TeXAtom-ORD"><mn>1</mn></mrow></msub><msub><mi>y</mi><mrow class="MJX-TeXAtom-ORD"><mi>c</mi></mrow></msub></mtd></mtr><mtr><mtd><msub><mi>b</mi><mrow class="MJX-TeXAtom-ORD"><mn>0</mn></mrow></msub></mtd><mtd><mi></mi><mo>=</mo><msub><mi>Y</mi><mrow class="MJX-TeXAtom-ORD"><mi>c</mi></mrow></msub><mo>−</mo><msub><mi>b</mi><mrow class="MJX-TeXAtom-ORD"><mn>1</mn></mrow></msub><msub><mi>x</mi><mrow class="MJX-TeXAtom-ORD"><mi>c</mi></mrow></msub><mo>−</mo><msub><mi>a</mi><mrow class="MJX-TeXAtom-ORD"><mn>1</mn></mrow></msub><msub><mi>y</mi><mrow class="MJX-TeXAtom-ORD"><mi>c</mi></mrow></msub></mtd></mtr></mtable></mrow></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle {&#92;begin{aligned}a&#95;{0}&#x26;=X&#95;{c}-a&#95;{1}x&#95;{c}+b&#95;{1}y&#95;{c}&#92;&#92;b&#95;{0}&#x26;=Y&#95;{c}-b&#95;{1}x&#95;{c}-a&#95;{1}y&#95;{c}&#92;end{aligned}}}</annotation></semantics></math></span><img src="/images/wiki/_math/522c6aa69bd733a785aaef0570a39e03198d3f2a.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.338ex; width:23.376ex; height:5.843ex;" alt="{\displaystyle {\begin{aligned}a_{0}&#x26;=X_{c}-a_{1}x_{c}+b_{1}y_{c}\\b_{0}&#x26;=Y_{c}-b_{1}x_{c}-a_{1}y_{c}\end{aligned}}}"></span>

### <a id=".D0.A8.D0.B0.D0.B3_5:_.D0.B2.D1.8B.D1.87.D0.B8.D1.81.D0.BB.D0.B5.D0.BD.D0.B8.D0.B5_.D0.BD.D0.B5.D0.B2.D1.8F.D0.B7.D0.BE.D0.BA"></a><a id="Шаг_5:_вычисление_невязок"></a>Шаг 5: вычисление невязок

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle v_{xi}=X_{i}-X_{i}&#x27;\quad v_{yi}=Y_{i}-Y_{i}&#x27;}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>v</mi><mrow class="MJX-TeXAtom-ORD"><mi>x</mi><mi>i</mi></mrow></msub><mo>=</mo><msub><mi>X</mi><mrow class="MJX-TeXAtom-ORD"><mi>i</mi></mrow></msub><mo>−</mo><msubsup><mi>X</mi><mrow class="MJX-TeXAtom-ORD"><mi>i</mi></mrow><mo>′</mo></msubsup><mspace width="1em"></mspace><msub><mi>v</mi><mrow class="MJX-TeXAtom-ORD"><mi>y</mi><mi>i</mi></mrow></msub><mo>=</mo><msub><mi>Y</mi><mrow class="MJX-TeXAtom-ORD"><mi>i</mi></mrow></msub><mo>−</mo><msubsup><mi>Y</mi><mrow class="MJX-TeXAtom-ORD"><mi>i</mi></mrow><mo>′</mo></msubsup></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle v&#95;{xi}=X&#95;{i}-X&#95;{i}'&#92;quad v&#95;{yi}=Y&#95;{i}-Y&#95;{i}'}</annotation></semantics></math></span><img src="/images/wiki/_math/cf0a1ce488cf6f2145f51c17a321d38ef0c6ad44.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -1.005ex; width:29.995ex; height:2.843ex;" alt="{\displaystyle v_{xi}=X_{i}-X_{i}&#x27;\quad v_{yi}=Y_{i}-Y_{i}&#x27;}"></span>

Невязки позволяют выявить точки, плохо укладывающиеся в полученную модель. Классическая процедура удаляет такие «отлетающие» точки, после чего вычисление параметров повторяется без них. Робастные процедуры переназначают веса уравнениям в соответствии с невязками, и повторное вычисление повторяется с полным набором точек при том, что «отлетающие» влияют на результат незначительно.

Кроме того, невязки необходимы для оценки точности измерений и результатов.

### <a id=".D0.A8.D0.B0.D0.B3_6:_.D0.B2.D1.8B.D1.87.D0.B8.D1.81.D0.BB.D0.B5.D0.BD.D0.B8.D0.B5_.D0.BA.D0.BB.D1.8E.D1.87.D0.B0"></a><a id="Шаг_6:_вычисление_ключа"></a>Шаг 6: вычисление ключа

Вычислим масштабный множитель и угол разворота:

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle m={\sqrt {a_{1}^{2}+b_{1}^{2}}}\qquad \theta =\operatorname {arc\,tg} {\frac {b_{1}}{a_{1}}}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>m</mi><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><msqrt><msubsup><mi>a</mi><mrow class="MJX-TeXAtom-ORD"><mn>1</mn></mrow><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msubsup><mo>+</mo><msubsup><mi>b</mi><mrow class="MJX-TeXAtom-ORD"><mn>1</mn></mrow><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msubsup></msqrt></mrow><mspace width="2em"></mspace><mi>θ</mi><mo>=</mo><mrow class="MJX-TeXAtom-OP MJX-fixedlimits"><mi mathvariant="normal">a</mi><mi mathvariant="normal">r</mi><mi mathvariant="normal">c</mi><mspace width="thinmathspace"></mspace><mi mathvariant="normal">t</mi><mi mathvariant="normal">g</mi></mrow><mo>⁡</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><msub><mi>b</mi><mrow class="MJX-TeXAtom-ORD"><mn>1</mn></mrow></msub><msub><mi>a</mi><mrow class="MJX-TeXAtom-ORD"><mn>1</mn></mrow></msub></mfrac></mrow></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle m={&#92;sqrt {a&#95;{1}^{2}+b&#95;{1}^{2}}}&#92;qquad &#92;theta =&#92;operatorname {arc&#92;,tg} {&#92;frac {b&#95;{1}}{a&#95;{1}}}}</annotation></semantics></math></span><img src="/images/wiki/_math/10fcb7d860f240b90fc270a8f1c79a596dc0e645.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.171ex; width:32.541ex; height:5.676ex;" alt="{\displaystyle m={\sqrt {a_{1}^{2}+b_{1}^{2}}}\qquad \theta =\operatorname {arc\,tg} {\frac {b_{1}}{a_{1}}}}"></span>

Выберем *j*-й пункт с малыми невязками по возможности в середине массива точек. Его координаты в обеих системах *X<sub>j</sub>*, *Y<sub>j</sub>*, *x<sub>j</sub>*, *y<sub>j</sub>* становятся параметрами *X*<sub>0</sub>, *Y*<sub>0</sub>, *x*<sub>0</sub>, *y*<sub>0</sub>.

## <a id="Пример_вычисления_параметров"></a>Пример вычисления параметров

Даны координаты четырёх пунктов *x*, *y* в исходной системе, *X*, *Y* в конечной системе с весами *p*:

<table class="wikitable">
<tbody><tr>
<th><i>i</i></th>
<th><i>x<sub>i</sub></i></th>
<th><i>y<sub>i</sub></i></th>
<th><i>X<sub>i</sub></i></th>
<th><i>Y<sub>i</sub></i></th>
<th><i>p<sub>i</sub></i>
</th></tr>
<tr align="right">
<td>1</td>
<td>1334.71</td>
<td>285.94</td>
<td>83477.64</td>
<td>87377.60</td>
<td>1.0
</td></tr>
<tr align="right">
<td>2</td>
<td>563.67</td>
<td>−5197.34</td>
<td>82557.14</td>
<td>81916.51</td>
<td>1.0
</td></tr>
<tr align="right">
<td>3</td>
<td>4444.27</td>
<td>1153.79</td>
<td>86610.19</td>
<td>88160.39</td>
<td>1.0
</td></tr>
<tr align="right">
<td>4</td>
<td>−252.07</td>
<td>2881.90</td>
<td>81962.05</td>
<td>90016.34</td>
<td>1.0
</td></tr>
<tr align="right">
<td colspan="5">∑<i>p</i> =</td>
<td>4.0
</td></tr></tbody></table>

| *i* | *p<sub>i</sub>x<sub>i</sub>* | *p<sub>i</sub>y<sub>i</sub>* | *p<sub>i</sub>X<sub>i</sub>* | *p<sub>i</sub>Y<sub>i</sub>* |
| --- | --- | --- | --- | --- |
| 1 | 1334.71 | 285.94 | 83477.64 | 87377.60 |
| 2 | 563.67 | −5197.34 | 82557.14 | 81916.51 |
| 3 | 4444.27 | 1153.79 | 86610.19 | 88160.39 |
| 4 | −252.07 | 2881.90 | 81962.05 | 90016.34 |
| ∑ = | 6090.58 | −875.71 | 334607.02 | 347470.84 |

Взвешенные средние:

| *x<sub>c</sub>* | *y<sub>c</sub>* | *X<sub>c</sub>* | *Y<sub>c</sub>* |
| --- | --- | --- | --- |
| 1522.645 | −218.9275 | 83651.755 | 86867.71 |

Перенос осей в центр масс:

| *i* | ∆*x<sub>i</sub>* | ∆*y<sub>i</sub>* | ∆*X<sub>i</sub>* | ∆*Y<sub>i</sub>* |
| --- | --- | --- | --- | --- |
| 1 | −187.935 | 504.8675 | −174.115 | 509.89 |
| 2 | −958.975 | −4978.4125 | −1094.615 | −4951.20 |
| 3 | 2921.625 | 1372.7175 | 2958.435 | 1292.68 |
| 4 | −1774.715 | 3100.8275 | −1689.705 | 3148.63 |

| *i* | *p<sub>i</sub>* ∆*x<sub>i</sub>* ∆*X<sub>i</sub>* | *p<sub>i</sub>* ∆*y<sub>i</sub>* ∆*Y<sub>i</sub>* | *p<sub>i</sub>* ∆*x<sub>i</sub>* ∆*Y<sub>i</sub>* | *p<sub>i</sub>* ∆*y<sub>i</sub>* ∆*X<sub>i</sub>* | *p<sub>i</sub>* (∆*x<sub>i</sub>*<sup>2</sup> + ∆*y<sub>i</sub>*<sup>2</sup>) |
| --- | --- | --- | --- | --- | --- |
| 1 | 32722.3 | 257426.9 | −95826.2 | −87905.0 | 290210.8 |
| 2 | 1049708.4 | 24649116.0 | 4748077.0 | 5449445.0 | 25704224.1 |
| 3 | 8643437.7 | 1774484.5 | 3776726.2 | 4061095.5 | 10420246.0 |
| 4 | 2998744.8 | 9763358.5 | −5587920.9 | −5239483.7 | 12764744.5 |
| ∑ = | 12724613.2 | 36444385.8 | 2841056.2 | 4183151.8 | 49179425.3 |
|  | *S*<sub>1</sub> | *S*<sub>2</sub> | *S*<sub>3</sub> | *S*<sub>4</sub> | *S*<sub>5</sub> |

Параметры конформного преобразования:

<table border="0">
<tbody><tr>
<td>
<table class="wikitable" style="float:left">
<tbody><tr>
<th><i>a</i><sub>1</sub></th>
<th><i>b</i><sub>1</sub>
</th></tr>
<tr align="right">
<td>0.99978799</td>
<td>−0.02728978
</td></tr></tbody></table>
<table class="wikitable" style="float:right">
<tbody><tr>
<th><i>a</i><sub>0</sub></th>
<th><i>b</i><sub>0</sub>
</th></tr>
<tr align="right">
<td>82135.407</td>
<td>87128.144
</td></tr></tbody></table>
</td></tr></tbody></table>

Невязки:

| *i* | *v<sub>xi</sub>* | *v<sub>yi</sub>* |
| --- | --- | --- |
| 1 | 0.002 | 0.001 |
| 2 | 0.016 | −0.013 |
| 3 | −0.032 | −0.016 |
| 4 | 0.013 | 0.028 |

Масштаб и разворот:

| *m* | *θ* |
| --- | --- |
| 1.00016037 | −1°33′48.72″ |

Сконструируем ключ на основе первого геодезического пункта:

| *X*<sub>0</sub> | *Y*<sub>0</sub> | *x*<sub>0</sub> | *y*<sub>0</sub> | *m* | *θ* |
| --- | --- | --- | --- | --- | --- |
| 83477.64 | 87377.60 | 1334.71 | 285.94 | 1.00016037 | −1°33′48.72″ |

## <a id="Пример_программной_реализации"></a>Пример программной реализации

Вот листинг простой утилиты на языке C:

```c
#include <stdio.h>
#include <stdlib.h>
#include <math.h>

int main(int argc, char *argv[])
{
  char buf[1024], name[32];
  double x[2], y[2], wgt;
  double xc[2], yc[2];
  double dx[2], dy[2], dz[2];
  double a[2][2], scale, rotation;
  double s[5];
  int i;
  FILE *fp0, *fp1;

  if (argc < 4) {
    printf("usage: findkey input-file key-file var-file\n");
    exit(EXIT_FAILURE);
  }

  if ((fp0 = fopen(argv[1], "r")) == NULL) {
    printf("can't open %s\n", argv[1]);
    exit(EXIT_FAILURE);
  }

  /* подсчитать сумму координат */
  for (i = 0; i < 5; i++)
    s[i] = 0.;
  while (fgets(buf, 1024, fp0) != NULL) {
    sscanf(buf, "%s %lf %lf %lf %lf %lf",
	   name, &x[0], &x[1], &y[0], &y[1], &wgt);
    s[0] += x[0] * wgt;
    s[1] += x[1] * wgt;
    s[2] += y[0] * wgt;
    s[3] += y[1] * wgt;
    s[4] += wgt;
  }
  rewind(fp0);

  /* найти центр масс */
  for (i = 0; i < 2; i++) {
    xc[i] = s[i] / s[4];
    yc[i] = s[2 + i] / s[4];
  }

  /* подсчитать сумму произведений */
  for (i = 0; i < 5; i++)
    s[i] = 0.;
  while (fgets(buf, 1024, fp0) != NULL) {
    sscanf(buf, "%s %lf %lf %lf %lf %lf",
	   name, &x[0], &x[1], &y[0], &y[1], &wgt);
    /* вычислить разности */
    dx[0] = x[0] - xc[0];
    dx[1] = x[1] - xc[1];
    dy[0] = y[0] - yc[0];
    dy[1] = y[1] - yc[1];
    /* суммировать */
    s[0] += dx[0] * dy[0] * wgt;
    s[1] += dx[1] * dy[1] * wgt;
    s[2] += dx[0] * dy[1] * wgt;
    s[3] += dx[1] * dy[0] * wgt;
    s[4] += (dx[0] * dx[0] + dx[1] * dx[1]) * wgt;
  }
  rewind(fp0);

  /* найти первичные параметры */
  a[1][0] = (s[0] + s[1]) / s[4];
  a[1][1] = (s[2] - s[3]) / s[4];
  a[0][0] = yc[0] - a[1][0] * xc[0] + a[1][1] * xc[1];
  a[0][1] = yc[1] - a[1][1] * xc[0] - a[1][0] * xc[1];

  /* найти вторичные параметры */
  scale = hypot(a[1][0], a[1][1]);
  rotation = atan2(a[1][1], a[1][0]);

  /* вывести параметры в файл ключа */
  if ((fp1 = fopen(argv[2], "w")) == NULL) {
    printf("can't create %s\n", argv[2]);
    exit(EXIT_FAILURE);
  }
  fprintf(fp1, "%.3f\n", a[0][0]);
  fprintf(fp1, "%.3f\n", a[0][1]);
  fprintf(fp1, "%.12f\n", a[1][0]);
  fprintf(fp1, "%.12f\n", a[1][1]);
  fprintf(fp1, "%.12f\n", scale);
  fprintf(fp1, "%+.10f\n", rotation * 180. / M_PI);
  fclose(fp1);

  /* вывести данные вместе с невязками */
  if ((fp1 = fopen(argv[3], "w")) == NULL) {
    printf("can't create %s\n", argv[3]);
    exit(EXIT_FAILURE);
  }
  while (fgets(buf, 1024, fp0) != NULL) {
    sscanf(buf, "%s %lf %lf %lf %lf %lf",
	   name, &x[0], &x[1], &y[0], &y[1], &wgt);
    /* "наблюдённые" dx[], dy[] */
    dx[0] = x[0] - xc[0];
    dx[1] = x[1] - xc[1];
    dy[0] = y[0] - yc[0];
    dy[1] = y[1] - yc[1];
    /* "вычисленные" dy[] */
    dz[0] = a[1][0] * dx[0] - a[1][1] * dx[1];
    dz[1] = a[1][1] * dx[0] + a[1][0] * dx[1];
    fprintf(fp1, "%s %.3f %.3f %.3f %.3f %g %.3f %.3f\n",
	    name, x[0], x[1], y[0], y[1], wgt, dy[0] - dz[0], dy[1] - dz[1]);
  }
  fclose(fp1);

  fclose(fp0);

  return 0;
}
```

Сохраним код в файл **findkey.c**. Исполняемый модуль можно создать, например, компилятором **gcc**:

```bash
$ gcc -o findkey findkey.c -lm
```

Для MS Windows можно загрузить уже скомпилированную [программу](/other/findkey.zip).

Утилита **findkey** запускается в командной строке с именами трёх файлов в качестве аргументов: входной файл данных, выходные файл параметров и файл невязок.

Подготовим файл данных **data.dat**, структура которого соответствует таблице исходных данных, т. е. содержит в колонках названия пунктов, входные координаты *x*, *y*, выходные координаты *X*, *Y*, веса:

```
1 1334.71   285.94 83477.64 87377.60 1.0
2  563.67 -5197.34 82557.14 81916.51 1.0
3 4444.27  1153.79 86610.19 88160.39 1.0
4 -252.07  2881.90 81962.05 90016.34 1.0
```

После запуска программы

```bash
$ findkey data.dat key.dat var.dat
```

получим параметры **key.dat**

```
82135.407
87128.144
0.9997879942
-0.0272897781
1.0001603698
-1.56353244
```

и невязки **var.dat**

```
1 1334.710 285.940 83477.640 87377.600 1 0.002 0.001
2 563.670 -5197.340 82557.140 81916.510 1 0.016 -0.013
3 4444.270 1153.790 86610.190 88160.390 1 -0.032 -0.016
4 -252.070 2881.900 81962.050 90016.340 1 0.013 0.028
```

## <a id="Заключение"></a>Заключение

Положенные в основу статьи формулы называются в учебниках геодезии «неполными» в противоположность «полным». Дело в том, что при большом удалении объекта от осевого меридиана исходной проекции Гаусса-Крюгера возникает значительный градиент масштаба изображения в направлении запад-восток. Чтобы компенсировать возникающие при этом специфические искажения конформного отображения, в «полные» выражения добавляют необходимые члены разложений формул проекций. Разумеется, такой подход несовершенен, как любые ограниченные разложения. В статье [Добавление местной координатной системы в GIS](/qa/local-cs/) в качестве альтернативы предлагается переход от ГСК к проекции с нулевым градиентом масштаба в центре объекта или вблизи него, что делает «полные» формулы ненужными.

## <a id="Примечания"></a>Примечания

<div class="mw-references-wrap"><ol class="references">
<li id="cite_note-1"><span class="mw-cite-backlink"><a href="#cite_ref-1">↑</a></span> <span class="reference-text">ГКИНП (ОНТА)-01-271-03 Руководство по созданию и реконструкции городских геодезических сетей с использованием спутниковых систем ГЛОНАСС/GPS.</span>
</li>
</ol></div>

## <a id="Ссылки"></a>Ссылки

- [Convert Local Coordinate Systems to Standard Coordinate Systems, McCoy J., 2012](http://www.google.ru/url?q=http://communities.bentley.com/products/geospatial/desktop/m/geospatial_desktop_gallery/206218/download.aspx&amp;sa=U&amp;ei=YG47UdKNPOeG4gT92oD4Ag&amp;ved=0CDgQFjAJ&amp;usg=AFQjCNFbjYGDGtp3cTXaKerd9LuE8l9_zQ)
- [Coordinate transformations in surveying and mapping, Deakin R.E., 2004](http://user.gs.rmit.edu.au/rod/files/publications/COTRAN_1.pdf)
- [Coordinate transformations, Knippers R., 2009](http://kartoweb.itc.nl/geometrics/coordinate%20transformations/coordtrans.html)
- [Аффинные преобразования - математика](/qa/affine-math/)
- [Добавление местной координатной системы в GIS](/qa/local-cs/)
- [Полиномиальные преобразования](/qa/polynom/)
- [Полиномиальные преобразования - примеры реализации](/qa/polynom-calc-examples/)
- [Среднеквадратичная ошибка (RMSE)](/qa/rmse/)
