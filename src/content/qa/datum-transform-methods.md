---
title: 'Переход от одной системы координат к другой - методы трансформации'
ann: 'Методы трансформации с формулами'
created: 2009-08-23
authors:
  - name: 'Максим Дубинин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2'
forumThread: 3791
---

Координаты любой точки земной поверхности в разных системах координат будут различаться, переход от одной системы координат к другой осуществляется с помощью специальных формул преобразований и [набора параметров](/qa/datum-transform-sets/), используемых в этих формулах.

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Преобразования из геоцентрических в геоцентрические координаты](#Преобразования_из_геоцентрических_в_геоцентрические_координаты)
  - [1.1 Geocentric translations](#Geocentric_translations)
  - [1.2 Position Vector](#Position_Vector)
  - [1.3 Coordinate frame rotation](#Coordinate_frame_rotation)
- [2 Преобразования из географических в географические координаты](#Преобразования_из_географических_в_географические_координаты)
  - [2.1 Преобразование Молоденского](#Преобразование_Молоденского)
  - [2.2 Сокращенное преобразование Молоденского](#Сокращенное_преобразование_Молоденского)
- [3 Ссылки по теме](#Ссылки_по_теме)

## <a id="Преобразования_из_геоцентрических_в_геоцентрические_координаты"></a>Преобразования из геоцентрических в геоцентрические координаты

Эти преобразования могут использоваться как посредник между преобразованием из географических в географические координаты по схеме:

географические в геоцентрические \> геоцентрические в геоцентрические \> геоцентрические в географические

### <a id="Geocentric_translations"></a>Geocentric translations

EPSG code: 9603

Параметры: смещение по оси X, смещение по оси Y, смещение по оси Z

Если исходная и конечная система координат геоцентрические, оси эллипсоидов параллельны, главный меридиан - Гринвичский и нет разницы в масштабах, это преобразование позволяется вычислить координаты в конечной системе координат простым прибавлением смещения соответствующим координатам в исходной системе координат.

```
Xt = Xs + dX
Yt = Ys + dY
Zt = Zs + dZ
```

### <a id="Position_Vector"></a>Position Vector

EPSG code: 9606

Параметры: смещение по оси X, смещение по оси Y, смещение по оси Z, поворот по оси X, поворот по оси Y, поворот по оси Z, масштабирование

Одно из 7-параметрических преобразований Гельмерта, использующее формулу Бурша-Вольфа.

<dl><dd><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle {\begin{pmatrix}X_{t}\\Y_{t}\\Z_{t}\end{pmatrix}}=M{\begin{pmatrix}1&#x26;-R_{z}&#x26;+R_{y}\\+R_{z}&#x26;1&#x26;-R_{x}\\-R_{y}&#x26;+R_{x}&#x26;1\end{pmatrix}}{\begin{pmatrix}X_{s}\\Y_{s}\\Z_{s}\end{pmatrix}}+{\begin{pmatrix}dX\\dY\\dZ\end{pmatrix}}}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<mrow class="MJX-TeXAtom-ORD">
<mrow>
<mo>(</mo>
<mtable rowspacing="4pt" columnspacing="1em">
<mtr>
<mtd>
<msub>
<mi>X</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>t</mi>
</mrow>
</msub>
</mtd>
</mtr>
<mtr>
<mtd>
<msub>
<mi>Y</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>t</mi>
</mrow>
</msub>
</mtd>
</mtr>
<mtr>
<mtd>
<msub>
<mi>Z</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>t</mi>
</mrow>
</msub>
</mtd>
</mtr>
</mtable>
<mo>)</mo>
</mrow>
</mrow>
<mo>=</mo>
<mi>M</mi>
<mrow class="MJX-TeXAtom-ORD">
<mrow>
<mo>(</mo>
<mtable rowspacing="4pt" columnspacing="1em">
<mtr>
<mtd>
<mn>1</mn>
</mtd>
<mtd>
<mo>−</mo>
<msub>
<mi>R</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>z</mi>
</mrow>
</msub>
</mtd>
<mtd>
<mo>+</mo>
<msub>
<mi>R</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>y</mi>
</mrow>
</msub>
</mtd>
</mtr>
<mtr>
<mtd>
<mo>+</mo>
<msub>
<mi>R</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>z</mi>
</mrow>
</msub>
</mtd>
<mtd>
<mn>1</mn>
</mtd>
<mtd>
<mo>−</mo>
<msub>
<mi>R</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>x</mi>
</mrow>
</msub>
</mtd>
</mtr>
<mtr>
<mtd>
<mo>−</mo>
<msub>
<mi>R</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>y</mi>
</mrow>
</msub>
</mtd>
<mtd>
<mo>+</mo>
<msub>
<mi>R</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>x</mi>
</mrow>
</msub>
</mtd>
<mtd>
<mn>1</mn>
</mtd>
</mtr>
</mtable>
<mo>)</mo>
</mrow>
</mrow>
<mrow class="MJX-TeXAtom-ORD">
<mrow>
<mo>(</mo>
<mtable rowspacing="4pt" columnspacing="1em">
<mtr>
<mtd>
<msub>
<mi>X</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>s</mi>
</mrow>
</msub>
</mtd>
</mtr>
<mtr>
<mtd>
<msub>
<mi>Y</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>s</mi>
</mrow>
</msub>
</mtd>
</mtr>
<mtr>
<mtd>
<msub>
<mi>Z</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>s</mi>
</mrow>
</msub>
</mtd>
</mtr>
</mtable>
<mo>)</mo>
</mrow>
</mrow>
<mo>+</mo>
<mrow class="MJX-TeXAtom-ORD">
<mrow>
<mo>(</mo>
<mtable rowspacing="4pt" columnspacing="1em">
<mtr>
<mtd>
<mi>d</mi>
<mi>X</mi>
</mtd>
</mtr>
<mtr>
<mtd>
<mi>d</mi>
<mi>Y</mi>
</mtd>
</mtr>
<mtr>
<mtd>
<mi>d</mi>
<mi>Z</mi>
</mtd>
</mtr>
</mtable>
<mo>)</mo>
</mrow>
</mrow>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle {\begin{pmatrix}X_{t}\\Y_{t}\\Z_{t}\end{pmatrix}}=M{\begin{pmatrix}1&#x26;-R_{z}&#x26;+R_{y}\\+R_{z}&#x26;1&#x26;-R_{x}\\-R_{y}&#x26;+R_{x}&#x26;1\end{pmatrix}}{\begin{pmatrix}X_{s}\\Y_{s}\\Z_{s}\end{pmatrix}}+{\begin{pmatrix}dX\\dY\\dZ\end{pmatrix}}}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/7a4cdfc20f664412aa8ea1818788e0f7e343db2b.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -4.338ex; width:55.284ex; height:9.843ex;" alt="{\displaystyle {\begin{pmatrix}X_{t}\\Y_{t}\\Z_{t}\end{pmatrix}}=M{\begin{pmatrix}1&#x26;-R_{z}&#x26;+R_{y}\\+R_{z}&#x26;1&#x26;-R_{x}\\-R_{y}&#x26;+R_{x}&#x26;1\end{pmatrix}}{\begin{pmatrix}X_{s}\\Y_{s}\\Z_{s}\end{pmatrix}}+{\begin{pmatrix}dX\\dY\\dZ\end{pmatrix}}}"></span></dd></dl>

где

X<sub>s</sub>, Y<sub>s</sub>, Z<sub>s</sub>- координаты точки в исходной системе координат.

X<sub>t</sub>, Y<sub>t</sub>, Z<sub>t</sub>- координаты точки в конечной системе координат.

dX, dY, dZ - вектор смещения, добавляемый к исходной точке, также является координатами начала координат исходной системы координат в конечной системе координат.

Rx, Ry, Rz - повороты, добавляемые к вектору смещения. Положительное значение означает поворот по часовой стрелке исходя из начала координат вдоль положительного хода соответствующей оси. Углы измеряются в радианах.

M - масштабирование вектора преобразования в исходной системе координат необходимое, чтобы получить правильный масштаб в конечной системе. M = 1+dS\*10<sup>-6</sup>, где dS - масштабирование выражаемое в частях на миллион.

Это преобразование может использоваться как промежуточное между преобразованием из географических в географические координаты (см. [Geocentric translations](#Geocentric_translations)).

Пример программной реализации можно посмотреть [здесь](/qa/wgs84-sk42-wgs84-formula/).

### <a id="Coordinate_frame_rotation"></a>Coordinate frame rotation

EPSG code: 9607

Параметры: смещение по оси X, смещение по оси Y, смещение по оси Z, поворот по оси X, поворот по оси Y, поворот по оси Z, масштабирование.

Одно из 7-параметрических преобразований Гельмерта, использующее формулу Бурша-Вольфа.

<dl><dd><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle {\begin{pmatrix}X_{t}\\Y_{t}\\Z_{t}\end{pmatrix}}=M{\begin{pmatrix}1&#x26;+R_{z}&#x26;-R_{y}\\-R_{z}&#x26;1&#x26;+R_{x}\\+R_{y}&#x26;-R_{x}&#x26;1\end{pmatrix}}{\begin{pmatrix}X_{s}\\Y_{s}\\Z_{s}\end{pmatrix}}+{\begin{pmatrix}dX\\dY\\dZ\end{pmatrix}}}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<mrow class="MJX-TeXAtom-ORD">
<mrow>
<mo>(</mo>
<mtable rowspacing="4pt" columnspacing="1em">
<mtr>
<mtd>
<msub>
<mi>X</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>t</mi>
</mrow>
</msub>
</mtd>
</mtr>
<mtr>
<mtd>
<msub>
<mi>Y</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>t</mi>
</mrow>
</msub>
</mtd>
</mtr>
<mtr>
<mtd>
<msub>
<mi>Z</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>t</mi>
</mrow>
</msub>
</mtd>
</mtr>
</mtable>
<mo>)</mo>
</mrow>
</mrow>
<mo>=</mo>
<mi>M</mi>
<mrow class="MJX-TeXAtom-ORD">
<mrow>
<mo>(</mo>
<mtable rowspacing="4pt" columnspacing="1em">
<mtr>
<mtd>
<mn>1</mn>
</mtd>
<mtd>
<mo>+</mo>
<msub>
<mi>R</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>z</mi>
</mrow>
</msub>
</mtd>
<mtd>
<mo>−</mo>
<msub>
<mi>R</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>y</mi>
</mrow>
</msub>
</mtd>
</mtr>
<mtr>
<mtd>
<mo>−</mo>
<msub>
<mi>R</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>z</mi>
</mrow>
</msub>
</mtd>
<mtd>
<mn>1</mn>
</mtd>
<mtd>
<mo>+</mo>
<msub>
<mi>R</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>x</mi>
</mrow>
</msub>
</mtd>
</mtr>
<mtr>
<mtd>
<mo>+</mo>
<msub>
<mi>R</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>y</mi>
</mrow>
</msub>
</mtd>
<mtd>
<mo>−</mo>
<msub>
<mi>R</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>x</mi>
</mrow>
</msub>
</mtd>
<mtd>
<mn>1</mn>
</mtd>
</mtr>
</mtable>
<mo>)</mo>
</mrow>
</mrow>
<mrow class="MJX-TeXAtom-ORD">
<mrow>
<mo>(</mo>
<mtable rowspacing="4pt" columnspacing="1em">
<mtr>
<mtd>
<msub>
<mi>X</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>s</mi>
</mrow>
</msub>
</mtd>
</mtr>
<mtr>
<mtd>
<msub>
<mi>Y</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>s</mi>
</mrow>
</msub>
</mtd>
</mtr>
<mtr>
<mtd>
<msub>
<mi>Z</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>s</mi>
</mrow>
</msub>
</mtd>
</mtr>
</mtable>
<mo>)</mo>
</mrow>
</mrow>
<mo>+</mo>
<mrow class="MJX-TeXAtom-ORD">
<mrow>
<mo>(</mo>
<mtable rowspacing="4pt" columnspacing="1em">
<mtr>
<mtd>
<mi>d</mi>
<mi>X</mi>
</mtd>
</mtr>
<mtr>
<mtd>
<mi>d</mi>
<mi>Y</mi>
</mtd>
</mtr>
<mtr>
<mtd>
<mi>d</mi>
<mi>Z</mi>
</mtd>
</mtr>
</mtable>
<mo>)</mo>
</mrow>
</mrow>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle {\begin{pmatrix}X_{t}\\Y_{t}\\Z_{t}\end{pmatrix}}=M{\begin{pmatrix}1&#x26;+R_{z}&#x26;-R_{y}\\-R_{z}&#x26;1&#x26;+R_{x}\\+R_{y}&#x26;-R_{x}&#x26;1\end{pmatrix}}{\begin{pmatrix}X_{s}\\Y_{s}\\Z_{s}\end{pmatrix}}+{\begin{pmatrix}dX\\dY\\dZ\end{pmatrix}}}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/de054c3b2c86aecb5e64991fbc6096f59f408f7e.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -4.338ex; width:55.284ex; height:9.843ex;" alt="{\displaystyle {\begin{pmatrix}X_{t}\\Y_{t}\\Z_{t}\end{pmatrix}}=M{\begin{pmatrix}1&#x26;+R_{z}&#x26;-R_{y}\\-R_{z}&#x26;1&#x26;+R_{x}\\+R_{y}&#x26;-R_{x}&#x26;1\end{pmatrix}}{\begin{pmatrix}X_{s}\\Y_{s}\\Z_{s}\end{pmatrix}}+{\begin{pmatrix}dX\\dY\\dZ\end{pmatrix}}}"></span></dd></dl>

Преобразование аналогичное Position Vector, но отличающееся инвертированными значениями поворотов Rx, Ry, Rz. Международная геодезическая ассоциация (IAG) и международный стандарт ISO 19111 (Geographic information -- Spatial referencing by coordinates) рекомендуют для описания преобразования использовать Position Vector. В ArcGIS это преобразование эквивалентно преобразованию Бурша-Вольфа.

Это преобразование может использоваться как посредник между преобразованием из географических в географические координаты (см. Geocentric translations).

## <a id="Преобразования_из_географических_в_географические_координаты"></a>Преобразования из географических в географические координаты

Данный вид преобразований позволяет перейти от географических координат к географическим сразу, без этапа пересчета из одной геоцентрической системы координат в другую. Параметры перехода из геоцентрической в геоцентрическую СК используются как часть общего набора параметров.

### <a id="Преобразование_Молоденского"></a>Преобразование Молоденского

EPSG code: 9604

Параметры: смещение по оси X, смещение по оси Y, смещение по оси Z, разница в длине малой полуоси, разница в уплощении

[![abridged molodensky](/images/wiki/datum-transform-methods/Datum-transform-methods-06.gif)](/images/wiki/datum-transform-methods/Datum-transform-methods-06.gif "abridged molodensky")

[![abridged molodensky](/images/wiki/datum-transform-methods/Datum-transform-methods-07.gif)](/images/wiki/datum-transform-methods/Datum-transform-methods-07.gif "abridged molodensky")

где:

*φ, λ -* разница по широте и долготе в угловых секундах; <i>\
dX, dY, dZ</i> - параметры геоцентрического смещения\
*ρ -* горизонтальный (меридиональный) радиус кривизны на данной широте первого эллипсоида<i>\
ν</i> - вертикальный (широтный) радиус кривизны на данной широте первого эллипсоида\
*da* - разница между длинами малых полуосей (a1 - a2) исходного и конечного эллипсоидов\
*df* - разница между уплощениями этих эллипсоидов.

[![abridged molodensky](/images/wiki/datum-transform-methods/Datum-transform-methods-05.gif)](/images/wiki/datum-transform-methods/Datum-transform-methods-05.gif "abridged molodensky")

где

*f -* уплощение эллипсоида;\
*e* - эксцентриситет;

### <a id="Сокращенное_преобразование_Молоденского"></a>Сокращенное преобразование Молоденского

EPSG code: 9605

смещение по оси X, смещение по оси Y, смещение по оси Z, разница в длине малой полуоси, разница в уплощении

This transformation is a truncated Taylor series expansion of a transformation between two geographic coordinate systems, modelled as a set of geocentric translations.

[![abridged molodensky](/images/wiki/datum-transform-methods/Datum-transform-methods-03.gif)](/images/wiki/datum-transform-methods/Datum-transform-methods-03.gif "abridged molodensky")

где φ<sub>s,t</sub> - исходная и конечная долгота, λ<sub>s,t</sub> - исходная и конечная широта, h<sub>s,t</sub> - исходная и конечная высота:

[![abridged molodensky](/images/wiki/datum-transform-methods/Datum-transform-methods-04.gif)](/images/wiki/datum-transform-methods/Datum-transform-methods-04.gif "abridged molodensky")

где:

*φ, λ -* разница по широте и долготе в угловых секундах; <i>\
dX, dY, dZ</i> - параметры геоцентрического смещения;\
*ρ -* горизонтальный (меридиональный) радиус кривизны на данной широте первого эллипсоида<i>;\
ν</i> - вертикальный (широтный) радиус кривизны на данной широте первого эллипсоида;\
*da* - разница между длинами малых полуосей (a1 - a2) исходного и конечного эллипсоидов;\
*df* - разница между уплощениями этих эллипсоидов.

[![abridged molodensky](/images/wiki/datum-transform-methods/Datum-transform-methods-05.gif)](/images/wiki/datum-transform-methods/Datum-transform-methods-05.gif "abridged molodensky")

где

*f -* уплощение эллипсоида;\
*e* - эксцентриситет;

Сокращенная (abridged) форма преобразования Молоденского отличается от полной тем, что она [игнорирует сдвиг по высоте](http://lists.maptools.org/pipermail/proj/2000-July/000085.html)и используется для сокращения вычислений.

## <a id="Ссылки_по_теме"></a>Ссылки по теме

- [Загрузка данных с GPS в нужной системе координат (DNRGarmin)](/qa/gps-dnrgarmin/)
- [ГОСТ 51794-2001 Аппаратура радионавигационная глобальной навигационной спутниковой системы и глобальной системы позиционирования. Системы координат. Методы преобразования координат определяемых точек.](/docs/legislation.html)
- [Формулы пересчета данных GPS-измерений из WGS-84 в СК-42 и обратно](/qa/wgs84-sk42-wgs84-formula/)
- [NGA: Standard Molodensky Transformations](http://earth-info.nga.mil/GandG/coordsys/datums/standardmolodensky.html)
