---
title: 'Основные геоморфометрические параметры: теория'
ann: 'Рассмотрены понятия и расчет основных геоморфометрических параметров на примере алгоритма Zevenbergen-Thorne (1987). Дана процессно-функциональная интерпретация уклона, экспозиции и кривизн рельефа земной поверхности'
created: 2013-11-31
authors:
  - name: 'Дарья Свидзинская'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=13162'
forumThread: 15590
---

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Исходные положения](#Исходные_положения)
- [2 Основные геоморфометрические параметры, рассчитываемые на основе производных первого порядка](#Основные_геоморфометрические_параметры,_рассчитываемые_на_основе_производных_первого_порядка)
  - [2.1 Уклон поверхности (Slope)](<#Уклон_поверхности_(Slope)>)
    - [2.1.1 Понятие](#Понятие)
    - [2.1.2 Расчет по Zevenbergen-Thorne](#Расчет_по_Zevenbergen-Thorne)
    - [2.1.3 Интерпретация](#Интерпретация)
  - [2.2 Экспозиция (Aspect)](<#Экспозиция_(Aspect)>)
    - [2.2.1 Понятие](#Понятие_2)
    - [2.2.2 Расчет по Zevenbergen-Thorne](#Расчет_по_Zevenbergen-Thorne_2)
    - [2.2.3 Интерпретация](#Интерпретация_2)
- [3 Основные геоморфометрические параметры, рассчитываемые на основе производных второго порядка](#Основные_геоморфометрические_параметры,_рассчитываемые_на_основе_производных_второго_порядка)
  - [3.1 Горизонтальная (плановая) кривизна (Plane Curvature)](<#Горизонтальная_(плановая)_кривизна_(Plane_Curvature)>)
    - [3.1.1 Понятие](#Понятие_3)
    - [3.1.2 Расчет по Zevenbergen-Thorne](#Расчет_по_Zevenbergen-Thorne_3)
    - [3.1.3 Интерпретация](#Интерпретация_3)
  - [3.2 Вертикальная (профильная) кривизна (Profile curvature)](<#Вертикальная_(профильная)_кривизна_(Profile_curvature)>)
    - [3.2.1 Понятие](#Понятие_4)
    - [3.2.2 Расчет по Zevenbergen-Thorne](#Расчет_по_Zevenbergen-Thorne_4)
    - [3.2.3 Интерпретация](#Интерпретация_4)
  - [3.3 Кривизна (Curvature)](<#Кривизна_(Curvature)>)
    - [3.3.1 Понятие](#Понятие_5)
    - [3.3.2 Расчет по Zevenbergen-Thorne](#Расчет_по_Zevenbergen-Thorne_5)
    - [3.3.3 Интерпретация](#Интерпретация_5)
- [4 Использованные материалы](#Использованные_материалы)

## <a id="Исходные_положения"></a>Исходные положения

Геморфометрический анализ растровых ЦМР базируется на двух исходных положениях. Первое основывается на математической формализации земной поверхности, а второе предусматривает расчет показателя в точке (пикселе) с учетом окружения.

Согласно первому положению, с математической точки зрения ЦМР является моделью скалярного геополя, которое характеризует пространственное распределение показателя высоты и в общем случае описывается выражением вида:

<a id="math_1"></a>

<table width="100%" style="border-bottom:none; border-top:none; background-color:#;">
<tbody><tr>
<td style="vertical-align:middle; text-align:center; padding-left:<strong class=" width="80"><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle z=f(x,y)}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<mi>z</mi>
<mo>=</mo>
<mi>f</mi>
<mo stretchy="false">(</mo>
<mi>x</mi>
<mo>,</mo>
<mi>y</mi>
<mo stretchy="false">)</mo>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle z=f(x,y)}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/1eefb2840000f404c8c0f3f5d6d72f2624854591.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.838ex; width:10.794ex; height:2.843ex;" alt="{\displaystyle z=f(x,y)}"></span>
</td>
<td style="vertical-align:middle; text-align:right;" width="20">(1)
</td></tr></tbody></table>

где <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle z}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>z</mi></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle z}</annotation></semantics></math></span><img src="/images/wiki/_math/bf368e72c009decd9b6686ee84a375632e11de98.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.338ex; width:1.088ex; height:1.676ex;" alt="{\displaystyle z}"></span> – значение высоты в точке с географическими координатами <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle (x,y)}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mo stretchy="false">(</mo><mi>x</mi><mo>,</mo><mi>y</mi><mo stretchy="false">)</mo></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle (x,y)}</annotation></semantics></math></span><img src="/images/wiki/_math/41cf50e4a314ca8e2c30964baa8d26e5be7a9386.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.838ex; width:5.328ex; height:2.843ex;" alt="{\displaystyle (x,y)}"></span>. Для лучшей аппроксимации рельефа зависимость [(1)](#math_1) может быть выражена и другими функциями, например – полиномиальными (или многочленами). В таком случае многочлен 2-го порядка, используемый для аппроксимации земной поверхности, может иметь следующий вид:

<a id="math_2"></a>

<table width="100%" style="border-bottom:none; border-top:none; background-color:#;">
<tbody><tr>
<td style="vertical-align:middle; text-align:center; padding-left:<strong class=" width="80"><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle z=Ax^{2}+By^{2}+Cxy+Dx+Ey+F}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<mi>z</mi>
<mo>=</mo>
<mi>A</mi>
<msup>
<mi>x</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
<mo>+</mo>
<mi>B</mi>
<msup>
<mi>y</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
<mo>+</mo>
<mi>C</mi>
<mi>x</mi>
<mi>y</mi>
<mo>+</mo>
<mi>D</mi>
<mi>x</mi>
<mo>+</mo>
<mi>E</mi>
<mi>y</mi>
<mo>+</mo>
<mi>F</mi>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle z=Ax^{2}+By^{2}+Cxy+Dx+Ey+F}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/4eca83602e22f0117f244b226f09ea2bb02959d8.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:38.672ex; height:3.009ex;" alt="{\displaystyle z=Ax^{2}+By^{2}+Cxy+Dx+Ey+F}"></span>
</td>
<td style="vertical-align:middle; text-align:right;" width="20">(2)
</td></tr></tbody></table>

где <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle x}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>x</mi></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle x}</annotation></semantics></math></span><img src="/images/wiki/_math/87f9e315fd7e2ba406057a97300593c4802b53e4.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.338ex; width:1.33ex; height:1.676ex;" alt="{\displaystyle x}"></span> и <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle y}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>y</mi></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle y}</annotation></semantics></math></span><img src="/images/wiki/_math/b8a6208ec717213d4317e666f1ae872e00620a0d.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:1.155ex; height:2.009ex;" alt="{\displaystyle y}"></span> географические координаты точки, высоту <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle z}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>z</mi></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle z}</annotation></semantics></math></span><img src="/images/wiki/_math/bf368e72c009decd9b6686ee84a375632e11de98.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.338ex; width:1.088ex; height:1.676ex;" alt="{\displaystyle z}"></span> которой необходимо определить, <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle A...F}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>A</mi><mo>.</mo><mo>.</mo><mo>.</mo><mi>F</mi></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle A...F}</annotation></semantics></math></span><img src="/images/wiki/_math/b546a8a401a3024830b2bfb089804671adda44a0.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.338ex; width:6.586ex; height:2.176ex;" alt="{\displaystyle A...F}"></span> – коэффициенты уравнения аппроксимирующей поверхности 2-го порядка. Многочлены являются одними из наиболее простых и хорошо изученных функций в математике. Они характеризуются такими свойствами как непрерывность и сглаженность, благодаря чему их легко можно интегрировать и дифференцировать. Это открывает возможности использования математического анализа не только для более совершенного представления земной поверхности, но и для изучения ее свойств, например, на основе производных разных порядков.

Согласно второму положению, основной аналитической операцией в ГИС, которая используется для расчета большинства параметров на основе растровых ЦМР, как моделей геополя высот, является анализ окружения. Он позволяет количественно описать связь между точкой (пикселем) и его ближайшим окружением, применяя для расчета локальное (чаще всего, размером 3×3 пиксела) скользящее окно (рис. 1).

<div class="thumb tnone"><div class="thumbinner" style="width:302px;"><a href="/images/wiki/geomorphometric-parameters-theory/Geomorpho_theory_01.png" class="image"><img alt="" src="/images/wiki/geomorphometric-parameters-theory/Geomorpho_theory_01.png" decoding="async" width="300" height="177" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/geomorphometric-parameters-theory/Geomorpho_theory_01.png" class="internal" title="Увеличить"></a></div>Рис. 1 Расчет большинства геоморфометрических параметров как правило производится на основе скользящего окна размером 3×3 пиксела (Geomorphometry 2008)</div></div></div>

Окно двигается через все поверхность растра (в направлении от верхнего левого до нижнего правого угла) и последовательно применяет в каждой позиции одну и ту же математическую операцию (расчетную формулу) для ячеек основного растра. При этом полиномами аппроксимируется не вся поверхность (поле), а каждый раз ее небольшой участок в окрестностях пиксела. Таким образом, результат расчетов определяется формулой, которая используется для сравнения значений центральной ячейки с соседними. В результате получается новый растр, аналогичный по пространственному охвату исходной ЦМР, но с другим параметром.

В данной статье мы будем рассматривать особенности расчета основных геморфометрических параметров на примере алгоритма, изложенного в работе [Zevenbergen, Thorne (1987)](http://solim.geography.wisc.edu/axing/teaching/geog579/lectures/references/ZevenbergenAndThorne_DigitalTerrain_EarthSurfaceProcesses1987.pdf), который характеризуется расчетной эффективностью и высокой достоверностью результатов ([Skidmore 1989](http://dx.doi.org/10.1080/02693798908941519), [Jones 1998](http://www.sages.ac.uk/home/homes/s0197746/Jones1998.pdf), [Zhou, Liu 2004](http://www.unc.edu/courses/2010spring/geog/591/001/readings/Zhou_Liu_2004.pdf), [Rodríguez, Suarez 2010](http://www.unesco.org.uy/ci/fileadmin/phi/aqualac/GarciaRodriguez_et_al_p78-82.pdf)). Кроме того, он реализован как в Открытых (SAGA, плагин QGIS Directional Slope), так и проприетарных ГИС (кривизны в ArcGIS, расширение ArcGIS [DEM Surface Tools](http://www.jennessent.com/arcgis/surface_area.htm)).

Алгоритм Zevenbergen-Thorne использует аппроксимацию поверхности полиномом следующего вида:

<a id="math_3"></a>

<table width="100%" style="border-bottom:none; border-top:none; background-color:#;">
<tbody><tr>
<td style="vertical-align:middle; text-align:center; padding-left:<strong class=" width="80"><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle z=Ax^{2}y^{2}+Bx^{2}y+Cxy^{2}+Dx^{2}+Ey^{2}+Fxy+Gx+Hy+I}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<mi>z</mi>
<mo>=</mo>
<mi>A</mi>
<msup>
<mi>x</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
<msup>
<mi>y</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
<mo>+</mo>
<mi>B</mi>
<msup>
<mi>x</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
<mi>y</mi>
<mo>+</mo>
<mi>C</mi>
<mi>x</mi>
<msup>
<mi>y</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
<mo>+</mo>
<mi>D</mi>
<msup>
<mi>x</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
<mo>+</mo>
<mi>E</mi>
<msup>
<mi>y</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
<mo>+</mo>
<mi>F</mi>
<mi>x</mi>
<mi>y</mi>
<mo>+</mo>
<mi>G</mi>
<mi>x</mi>
<mo>+</mo>
<mi>H</mi>
<mi>y</mi>
<mo>+</mo>
<mi>I</mi>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle z=Ax^{2}y^{2}+Bx^{2}y+Cxy^{2}+Dx^{2}+Ey^{2}+Fxy+Gx+Hy+I}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/da5d3dfc3309d2fd30449a15ac54e0a7821fa10a.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:63.937ex; height:3.009ex;" alt="{\displaystyle z=Ax^{2}y^{2}+Bx^{2}y+Cxy^{2}+Dx^{2}+Ey^{2}+Fxy+Gx+Hy+I}"></span>
</td>
<td style="vertical-align:middle; text-align:right;" width="20">(3)
</td></tr></tbody></table>

где <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle A...I}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>A</mi><mo>.</mo><mo>.</mo><mo>.</mo><mi>I</mi></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle A...I}</annotation></semantics></math></span><img src="/images/wiki/_math/5f46f72c8e0db1865c0f3814cdd03f7de15419fb.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.338ex; width:6.017ex; height:2.176ex;" alt="{\displaystyle A...I}"></span> – коэффициенты аппроксимации, рассчитанные с помощью полиномов Лагранжа на основе 9 значений <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle z}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>z</mi></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle z}</annotation></semantics></math></span><img src="/images/wiki/_math/bf368e72c009decd9b6686ee84a375632e11de98.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.338ex; width:1.088ex; height:1.676ex;" alt="{\displaystyle z}"></span> в ячейках окна 3×3. Геоморфометрические параметры получаются в результате дифференцирования [(3)](#math_3) и решения соответствующих уравнений для центральной ячейки квадратной матрицы 3×3.

## <a id="Основные_геоморфометрические_параметры,_рассчитываемые_на_основе_производных_первого_порядка"></a>Основные геоморфометрические параметры, рассчитываемые на основе производных первого порядка

Фундаментальные геморфометрических параметры уклона и экспозиции взаимосвязаны, т.к. оба эти показателя характеризуют градиент поверхности, т.е. интенсивность изменения ее значений в пространстве, которая может быть выражена производной первого порядка. Как производная поверхности первого порядка, градиент характеризуется величиной (уклоном) и направлением (экспозицией).

### <a id="Уклон_поверхности_(Slope)"></a>Уклон поверхности (Slope)

#### <a id="Понятие"></a>Понятие

*Уклон поверхности – угол наклона в точке пересечения между горизонтальной плоскостью и плоскостью касательной к земной поверхности; фиксирует интенсивность перепада высот (градиент) между двумя заданными точками* (рис. 2)

<div class="thumb tnone"><div class="thumbinner" style="width:302px;"><a href="/images/wiki/geomorphometric-parameters-theory/Geomorpho_theory_02.png" class="image"><img alt="" src="/images/wiki/geomorphometric-parameters-theory/Geomorpho_theory_02.png" decoding="async" width="300" height="265" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/geomorphometric-parameters-theory/Geomorpho_theory_02.png" class="internal" title="Увеличить"></a></div>Рис. 2 Определение уклона поверхности</div></div></div>

Если земная поверхность представлена функцией [(1)](#math_1), то уклон рассчитывается с учетом изменений значений <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle z}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>z</mi></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle z}</annotation></semantics></math></span><img src="/images/wiki/_math/bf368e72c009decd9b6686ee84a375632e11de98.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.338ex; width:1.088ex; height:1.676ex;" alt="{\displaystyle z}"></span> в двух направлениях как <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle {\frac {\partial z}{\partial xy}}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><mi mathvariant="normal">∂</mi><mi>z</mi></mrow><mrow><mi mathvariant="normal">∂</mi><mi>x</mi><mi>y</mi></mrow></mfrac></mrow></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle {&#92;frac {&#92;partial z}{&#92;partial xy}}}</annotation></semantics></math></span><img src="/images/wiki/_math/426776a34d91477139c88f2a6f84d63beb5edc59.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.505ex; width:4.639ex; height:6.009ex;" alt="{\displaystyle {\frac {\partial z}{\partial xy}}}"></span>:

<a id="math_4"></a>

<table width="100%" style="border-bottom:none; border-top:none; background-color:#;">
<tbody><tr>
<td style="vertical-align:middle; text-align:center; padding-left:<strong class=" width="80"><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle \alpha =\tan ^{-1}\left({\sqrt {\left({\frac {\partial z}{\partial x}}\right)^{2}+\left({\frac {\partial z}{\partial y}}\right)^{2}}}\right)}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<mi>α</mi>
<mo>=</mo>
<msup>
<mi>tan</mi>
<mrow class="MJX-TeXAtom-ORD">
<mo>−</mo>
<mn>1</mn>
</mrow>
</msup>
<mo>⁡</mo>
<mrow>
<mo>(</mo>
<mrow class="MJX-TeXAtom-ORD">
<msqrt>
<msup>
<mrow>
<mo>(</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mrow>
<mi mathvariant="normal">∂</mi>
<mi>z</mi>
</mrow>
<mrow>
<mi mathvariant="normal">∂</mi>
<mi>x</mi>
</mrow>
</mfrac>
</mrow>
<mo>)</mo>
</mrow>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
<mo>+</mo>
<msup>
<mrow>
<mo>(</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mrow>
<mi mathvariant="normal">∂</mi>
<mi>z</mi>
</mrow>
<mrow>
<mi mathvariant="normal">∂</mi>
<mi>y</mi>
</mrow>
</mfrac>
</mrow>
<mo>)</mo>
</mrow>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
</msqrt>
</mrow>
<mo>)</mo>
</mrow>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle \alpha =\tan ^{-1}\left({\sqrt {\left({\frac {\partial z}{\partial x}}\right)^{2}+\left({\frac {\partial z}{\partial y}}\right)^{2}}}\right)}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/838b3d0862ef411162e415283cb1c748fc1bd7ae.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -3.171ex; width:34.868ex; height:7.843ex;" alt="{\displaystyle \alpha =\tan ^{-1}\left({\sqrt {\left({\frac {\partial z}{\partial x}}\right)^{2}+\left({\frac {\partial z}{\partial y}}\right)^{2}}}\right)}"></span>
</td>
<td style="vertical-align:middle; text-align:right;" width="20">(4)
</td></tr></tbody></table>

где <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle {\frac {\partial z}{\partial x}}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><mi mathvariant="normal">∂</mi><mi>z</mi></mrow><mrow><mi mathvariant="normal">∂</mi><mi>x</mi></mrow></mfrac></mrow></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle {&#92;frac {&#92;partial z}{&#92;partial x}}}</annotation></semantics></math></span><img src="/images/wiki/_math/b3c50962e268174c3dd439b5650b373db214c86e.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.005ex; width:3.484ex; height:5.509ex;" alt="{\displaystyle {\frac {\partial z}{\partial x}}}"></span> и <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle {\frac {\partial z}{\partial y}}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><mi mathvariant="normal">∂</mi><mi>z</mi></mrow><mrow><mi mathvariant="normal">∂</mi><mi>y</mi></mrow></mfrac></mrow></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle {&#92;frac {&#92;partial z}{&#92;partial y}}}</annotation></semantics></math></span><img src="/images/wiki/_math/ee8236b3745e32469813f6cba5994d782c17378c.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.505ex; width:3.31ex; height:6.009ex;" alt="{\displaystyle {\frac {\partial z}{\partial y}}}"></span> - производные первого порядка, представляющие изменение значений абсолютной высоты <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle z}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>z</mi></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle z}</annotation></semantics></math></span><img src="/images/wiki/_math/bf368e72c009decd9b6686ee84a375632e11de98.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.338ex; width:1.088ex; height:1.676ex;" alt="{\displaystyle z}"></span> с запада на восток (<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle x}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>x</mi></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle x}</annotation></semantics></math></span><img src="/images/wiki/_math/87f9e315fd7e2ba406057a97300593c4802b53e4.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.338ex; width:1.33ex; height:1.676ex;" alt="{\displaystyle x}"></span>) и с севера на юг (<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle y}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>y</mi></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle y}</annotation></semantics></math></span><img src="/images/wiki/_math/b8a6208ec717213d4317e666f1ae872e00620a0d.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:1.155ex; height:2.009ex;" alt="{\displaystyle y}"></span>).

#### <a id="Расчет_по_Zevenbergen-Thorne"></a>Расчет по Zevenbergen-Thorne

Процедура определения уклона поверхности по алгоритму Zevenbergen-Thorne сводится к следующим шагам (рис. 3):

<div class="thumb tnone"><div class="thumbinner" style="width:452px;"><a href="/images/wiki/geomorphometric-parameters-theory/Geomorpho_theory_03.png" class="image"><img alt="" src="/images/wiki/geomorphometric-parameters-theory/Geomorpho_theory_03.png" decoding="async" width="450" height="202" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/geomorphometric-parameters-theory/Geomorpho_theory_03.png" class="internal" title="Увеличить"></a></div>Рис. 3 Определение основных геоморфометрических параметров по Zevenbergen, Thorne (1987)</div></div></div>

1\. определение уклона поверхности в направлении с востока на запад:

<a id="math_5"></a>

<table width="100%" style="border-bottom:none; border-top:none; background-color:#;">
<tbody><tr>
<td style="vertical-align:middle; text-align:center; padding-left:<strong class=" width="80"><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle G={\frac {\left(z_{6}-z_{4}\right)}{2l}}}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<mi>G</mi>
<mo>=</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mrow>
<mo>(</mo>
<mrow>
<msub>
<mi>z</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>6</mn>
</mrow>
</msub>
<mo>−</mo>
<msub>
<mi>z</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>4</mn>
</mrow>
</msub>
</mrow>
<mo>)</mo>
</mrow>
<mrow>
<mn>2</mn>
<mi>l</mi>
</mrow>
</mfrac>
</mrow>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle G={\frac {\left(z_{6}-z_{4}\right)}{2l}}}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/12f4991b58359128eb85bd85a71aa451799c8b40.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.005ex; width:14.682ex; height:5.843ex;" alt="{\displaystyle G={\frac {\left(z_{6}-z_{4}\right)}{2l}}}"></span>
</td>
<td style="vertical-align:middle; text-align:right;" width="20">(5)
</td></tr></tbody></table>

2\. определение уклона поверхности в направлении с севера на юг:

<a id="math_6"></a>

<table width="100%" style="border-bottom:none; border-top:none; background-color:#;">
<tbody><tr>
<td style="vertical-align:middle; text-align:center; padding-left:<strong class=" width="80"><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle H={\frac {\left(z_{2}-z_{8}\right)}{2l}}}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<mi>H</mi>
<mo>=</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mrow>
<mo>(</mo>
<mrow>
<msub>
<mi>z</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msub>
<mo>−</mo>
<msub>
<mi>z</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>8</mn>
</mrow>
</msub>
</mrow>
<mo>)</mo>
</mrow>
<mrow>
<mn>2</mn>
<mi>l</mi>
</mrow>
</mfrac>
</mrow>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle H={\frac {\left(z_{2}-z_{8}\right)}{2l}}}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/62d3659bdfbd6acdb2186ca2ec5df28b9ef88ac9.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.005ex; width:14.919ex; height:5.843ex;" alt="{\displaystyle H={\frac {\left(z_{2}-z_{8}\right)}{2l}}}"></span>
</td>
<td style="vertical-align:middle; text-align:right;" width="20">(6)
</td></tr></tbody></table>

где <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle z_{2...8}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>z</mi><mrow class="MJX-TeXAtom-ORD"><mn>2...8</mn></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle z&#95;{2...8}}</annotation></semantics></math></span><img src="/images/wiki/_math/18f97b2db7cc459820f45f834505ed713ce580b7.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:4.33ex; height:2.009ex;" alt="{\displaystyle z_{2...8}}"></span> - высотные отметки в соответствующих ячейках растра, а <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle l}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>l</mi></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle l}</annotation></semantics></math></span><img src="/images/wiki/_math/829091f745070b9eb97a80244129025440a1cfac.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.338ex; width:0.693ex; height:2.176ex;" alt="{\displaystyle l}"></span> - расстояние между индивидуальными элементами матрицы высот, другими словами – пространственное разрешение растра. При этом предусматривается, что единицы измерения абсолютной высоты и пространственного разрешения идентичны (как правило, метры);

3\. определение интегрального значения уклона поверхности для центральной ячейки скользящего окна:

<a id="math_7"></a>

<table width="100%" style="border-bottom:none; border-top:none; background-color:#;">
<tbody><tr>
<td style="vertical-align:middle; text-align:center; padding-left:<strong class=" width="80"><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle \alpha =\tan ^{-1}\left({\sqrt {G^{2}+H^{2}}}\right)}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<mi>α</mi>
<mo>=</mo>
<msup>
<mi>tan</mi>
<mrow class="MJX-TeXAtom-ORD">
<mo>−</mo>
<mn>1</mn>
</mrow>
</msup>
<mo>⁡</mo>
<mrow>
<mo>(</mo>
<mrow class="MJX-TeXAtom-ORD">
<msqrt>
<msup>
<mi>G</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
<mo>+</mo>
<msup>
<mi>H</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
</msqrt>
</mrow>
<mo>)</mo>
</mrow>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle \alpha =\tan ^{-1}\left({\sqrt {G^{2}+H^{2}}}\right)}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/537772f945b73638ef095aecd625cab0d723c20d.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -1.838ex; width:24.257ex; height:4.843ex;" alt="{\displaystyle \alpha =\tan ^{-1}\left({\sqrt {G^{2}+H^{2}}}\right)}"></span>
</td>
<td style="vertical-align:middle; text-align:right;" width="20">(7)
</td></tr></tbody></table>

Рассмотрим алгоритм на примере Рис. 4:

<div class="thumb tnone"><div class="thumbinner" style="width:252px;"><a href="/images/wiki/geomorphometric-parameters-theory/Geomorpho_theory_04.png" class="image"><img alt="" src="/images/wiki/geomorphometric-parameters-theory/Geomorpho_theory_04.png" decoding="async" width="250" height="210" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/geomorphometric-parameters-theory/Geomorpho_theory_04.png" class="internal" title="Увеличить"></a></div>Рис. 4 Пример скользящего окна: значения рассчитываются для центральной ячейки, значения абсолютной высоты выражены в метрах, пространственное разрешение ЦМР – 10 м</div></div></div>

Рассчитаем уклон по [5](#math_5):

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle G={\frac {3-10}{2\times 10}}=-0.35}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>G</mi><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><mn>3</mn><mo>−</mo><mn>10</mn></mrow><mrow><mn>2</mn><mo>×</mo><mn>10</mn></mrow></mfrac></mrow><mo>=</mo><mo>−</mo><mn>0.35</mn></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle G={&#92;frac {3-10}{2&#92;times 10}}=-0.35}</annotation></semantics></math></span><img src="/images/wiki/_math/e0bf1cf8f7715fc05db24c6d977220afffd14cd0.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -1.838ex; width:21.13ex; height:5.176ex;" alt="{\displaystyle G={\frac {3-10}{2\times 10}}=-0.35}"></span>

Рассчитаем уклон по [6](#math_6):

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle H={\frac {6-7}{2\times 10}}=-0.05}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>H</mi><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><mn>6</mn><mo>−</mo><mn>7</mn></mrow><mrow><mn>2</mn><mo>×</mo><mn>10</mn></mrow></mfrac></mrow><mo>=</mo><mo>−</mo><mn>0.05</mn></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle H={&#92;frac {6-7}{2&#92;times 10}}=-0.05}</annotation></semantics></math></span><img src="/images/wiki/_math/a7fdc9f269db25a3a9eacb4f8d6b1b62e95f0415.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -1.838ex; width:21.367ex; height:5.176ex;" alt="{\displaystyle H={\frac {6-7}{2\times 10}}=-0.05}"></span>

Тогда уклон поверхности в центральной ячейке, рассчитанный по [7](#math_7) составит:

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle \alpha =\tan ^{-1}\left({\sqrt {\left(-0.35\right)^{2}+\left(-0.05\right)^{2}}}\right)=\tan ^{-1}\left({\sqrt {0.125}}\right)=\tan ^{-1}\left(0.3536\right)=19.47^{\circ }}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>α</mi><mo>=</mo><msup><mi>tan</mi><mrow class="MJX-TeXAtom-ORD"><mo>−</mo><mn>1</mn></mrow></msup><mo>⁡</mo><mrow><mo>(</mo><mrow class="MJX-TeXAtom-ORD"><msqrt><msup><mrow><mo>(</mo><mrow><mo>−</mo><mn>0.35</mn></mrow><mo>)</mo></mrow><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msup><mo>+</mo><msup><mrow><mo>(</mo><mrow><mo>−</mo><mn>0.05</mn></mrow><mo>)</mo></mrow><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msup></msqrt></mrow><mo>)</mo></mrow><mo>=</mo><msup><mi>tan</mi><mrow class="MJX-TeXAtom-ORD"><mo>−</mo><mn>1</mn></mrow></msup><mo>⁡</mo><mrow><mo>(</mo><mrow class="MJX-TeXAtom-ORD"><msqrt><mn>0.125</mn></msqrt></mrow><mo>)</mo></mrow><mo>=</mo><msup><mi>tan</mi><mrow class="MJX-TeXAtom-ORD"><mo>−</mo><mn>1</mn></mrow></msup><mo>⁡</mo><mrow><mo>(</mo><mn>0.3536</mn><mo>)</mo></mrow><mo>=</mo><msup><mn>19.47</mn><mrow class="MJX-TeXAtom-ORD"><mo>∘</mo></mrow></msup></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle &#92;alpha =&#92;tan ^{-1}&#92;left({&#92;sqrt {&#92;left(-0.35&#92;right)^{2}+&#92;left(-0.05&#92;right)^{2}}}&#92;right)=&#92;tan ^{-1}&#92;left({&#92;sqrt {0.125}}&#92;right)=&#92;tan ^{-1}&#92;left(0.3536&#92;right)=19.47^{&#92;circ }}</annotation></semantics></math></span><img src="/images/wiki/_math/82920d067408cab4da17695acf624a06323469af.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.505ex; width:81.137ex; height:6.176ex;" alt="{\displaystyle \alpha =\tan ^{-1}\left({\sqrt {\left(-0.35\right)^{2}+\left(-0.05\right)^{2}}}\right)=\tan ^{-1}\left({\sqrt {0.125}}\right)=\tan ^{-1}\left(0.3536\right)=19.47^{\circ }}"></span>

#### <a id="Интерпретация"></a>Интерпретация

Уклон поверхности фундаментальный геоморфометрический параметр, который закономерно связан со следующими процессами и характеристиками ландшафта:

- *поверхностный сток и дренирование* – чем более крутой склон, тем интенсивнее поверхностный сток и меньше инфильтрация влаги в почвенную толщу. Таким образом, уклон имеет принципиальное значение для режима увлажнения почв, особенно – верхних слоев;
- *эрозия* – интенсивность эрозии растет экспоненциально с увеличением уклона. Это объясняется тем, что с увеличением градиента кинетическая энергия осадков остается постоянной, но транспорт ускоряется в направлении подножья. В результате, кинетическая энергия стока превышает кинетическую энергию осадков, когда склон переходит отметку 8,5°, что и способствует проявлению эрозионных процессов;
- *мощность почвенного профиля* на склоне закономерно изменяется в соответствии с уклоном и относительной высотой. Как правило, почвенная толща меньше на возвышенных наклонных участках вследствие эрозионных процессов и гравитационного перемещения материала, и постепенно увеличивается в направлении пониженных участков с небольшим уклоном;
- *количество солнечной энергии* также зависит от уклона, поскольку он определяет угол падения солнечных лучей на земную поверхность. Увеличение уклона поверхности в направлении поступления солнечных лучей увеличивает угол их падения, а значит – количество энергии, которое получает поверхность. Это определяет микроклиматические особенности участка, в частности температуру, эвапотранспирацию и влажность верхних слоев почвы;
- *особенности растительного покрова* совокупно отражают все вышеперечисленные характеристики, поскольку они прямо или косвенно влияют на такие эдафические факторы как водный и температурный режим почвы, механический состав корнесодержащего слоя, содержание питательных элементов и т.д.

Простота расчета и информативность делают уклон поверхности наиболее употребимым показателем в моделировании процессов перераспределения поверхностного и внутрипочвенного стока, эрозии, определении эдафических условий, индикационном картографировании в физической географии и близких отраслях. Как правило, значения показателя измеряются в градусах (также это могут быть проценты или радианы) и колеблются в диапазоне от 0° (горизонтальная плоскость) до 90° (вертикальная плоскость). В комплексных физико-географических и ландшафтных исследованиях часто используются следующие градации уклона поверхности:

<table class="wikitable">
<tbody><tr>
<th rowspan="2" colspan="2"><center>Для равнинных территорий<br><i>(Жучкова, Раковская, 2004)</i></center>
</th>
<th colspan="4"><center>Для горных территорий</center>
</th></tr>
<tr>
<th colspan="2"><center><i>(Жучкова, Раковская, 2004)</i></center>
</th>
<th colspan="2"><center><i>(Миллер, 1996)</i></center>
</th></tr>
<tr>
<td>меньше 1°</td>
<td>плоские<br>(субгоризонтальные) равнины</td>
<td>меньше 4°</td>
<td>плоские и почти плоские<br>поверхности</td>
<td>меньше 3°</td>
<td>очень пологие склоны
</td></tr>
<tr>
<td>1-3°</td>
<td>слабонаклонные равнины<br>(очень пологие склоны)</td>
<td>4-10°</td>
<td>пологие склоны</td>
<td>3-6°</td>
<td>пологие склоны
</td></tr>
<tr>
<td>3-5°</td>
<td>пологие склоны<br>(наклонные равнины)</td>
<td>10-20°</td>
<td>покатые склоны</td>
<td>6-9°</td>
<td>слабопокатые склоны
</td></tr>
<tr>
<td>5-7°</td>
<td>слабопокатые склоны</td>
<td>20-30°</td>
<td>склоны средней крутизны</td>
<td>9-12°</td>
<td>покатые склоны
</td></tr>
<tr>
<td>7-10°</td>
<td>покатые склоны</td>
<td>30-45°</td>
<td>крутые склоны</td>
<td>12-15°</td>
<td>сильнопокатые склоны
</td></tr>
<tr>
<td>10-15°</td>
<td>сильнопокатые склоны</td>
<td>45-60°</td>
<td>очень крутые склоны</td>
<td>15-30°</td>
<td>крутые склоны
</td></tr>
<tr>
<td>15-20°</td>
<td>крутые склоны</td>
<td>больше 60°</td>
<td>скалистые (обрывистые) склоны</td>
<td>30-45°</td>
<td>очень крутые склоны
</td></tr>
<tr>
<td>20-40°</td>
<td>очень крутые склоны</td>
<td></td>
<td></td>
<td>больше 45°</td>
<td>обрывистые склоны
</td></tr>
<tr>
<td>больше 40°</td>
<td>обрывистые склоны</td>
<td></td>
<td></td>
<td></td>
<td>
</td></tr></tbody></table>

### <a id="Экспозиция_(Aspect)"></a>Экспозиция (Aspect)

#### <a id="Понятие_2"></a>Понятие

*Экспозиция поверхности – угол по часовой стрелке между определенным направлением (как правило, на север) и проекцией уклона на горизонтальную плоскость; фиксирует направление (азимут) максимального уклона (градиента) земной поверхности* (рис. 5).

<div class="thumb tnone"><div class="thumbinner" style="width:302px;"><a href="/images/wiki/geomorphometric-parameters-theory/Geomorpho_theory_05.png" class="image"><img alt="" src="/images/wiki/geomorphometric-parameters-theory/Geomorpho_theory_05.png" decoding="async" width="300" height="265" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/geomorphometric-parameters-theory/Geomorpho_theory_05.png" class="internal" title="Увеличить"></a></div>Рис. 5 Определение экспозиции поверхности</div></div></div>

Для земной поверхности представленной функцией [(1)](#math_1) экспозиция рассчитывается как угол между двумя производными по формуле:

<a id="math_8"></a>

<table width="100%" style="border-bottom:none; border-top:none; background-color:#;">
<tbody><tr>
<td style="vertical-align:middle; text-align:center; padding-left:<strong class=" width="80"><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle \beta =-\tan ^{-1}\left({\frac {\partial z/\partial x}{\partial z/\partial y}}\right)}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<mi>β</mi>
<mo>=</mo>
<mo>−</mo>
<msup>
<mi>tan</mi>
<mrow class="MJX-TeXAtom-ORD">
<mo>−</mo>
<mn>1</mn>
</mrow>
</msup>
<mo>⁡</mo>
<mrow>
<mo>(</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mrow>
<mi mathvariant="normal">∂</mi>
<mi>z</mi>
<mrow class="MJX-TeXAtom-ORD">
<mo>/</mo>
</mrow>
<mi mathvariant="normal">∂</mi>
<mi>x</mi>
</mrow>
<mrow>
<mi mathvariant="normal">∂</mi>
<mi>z</mi>
<mrow class="MJX-TeXAtom-ORD">
<mo>/</mo>
</mrow>
<mi mathvariant="normal">∂</mi>
<mi>y</mi>
</mrow>
</mfrac>
</mrow>
<mo>)</mo>
</mrow>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle \beta =-\tan ^{-1}\left({\frac {\partial z/\partial x}{\partial z/\partial y}}\right)}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/17840c64889993d3351bc3f22d4af4b58456b957.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.671ex; width:22.792ex; height:6.509ex;" alt="{\displaystyle \beta =-\tan ^{-1}\left({\frac {\partial z/\partial x}{\partial z/\partial y}}\right)}"></span>
</td>
<td style="vertical-align:middle; text-align:right;" width="20">(8)
</td></tr></tbody></table>

где <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle {\frac {\partial z}{\partial x}}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><mi mathvariant="normal">∂</mi><mi>z</mi></mrow><mrow><mi mathvariant="normal">∂</mi><mi>x</mi></mrow></mfrac></mrow></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle {&#92;frac {&#92;partial z}{&#92;partial x}}}</annotation></semantics></math></span><img src="/images/wiki/_math/b3c50962e268174c3dd439b5650b373db214c86e.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.005ex; width:3.484ex; height:5.509ex;" alt="{\displaystyle {\frac {\partial z}{\partial x}}}"></span> и <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle {\frac {\partial z}{\partial y}}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><mi mathvariant="normal">∂</mi><mi>z</mi></mrow><mrow><mi mathvariant="normal">∂</mi><mi>y</mi></mrow></mfrac></mrow></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle {&#92;frac {&#92;partial z}{&#92;partial y}}}</annotation></semantics></math></span><img src="/images/wiki/_math/ee8236b3745e32469813f6cba5994d782c17378c.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.505ex; width:3.31ex; height:6.009ex;" alt="{\displaystyle {\frac {\partial z}{\partial y}}}"></span> - производные первого порядка, представляющие изменение значений абсолютной высоты <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle z}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>z</mi></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle z}</annotation></semantics></math></span><img src="/images/wiki/_math/bf368e72c009decd9b6686ee84a375632e11de98.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.338ex; width:1.088ex; height:1.676ex;" alt="{\displaystyle z}"></span> с запада на восток (<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle x}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>x</mi></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle x}</annotation></semantics></math></span><img src="/images/wiki/_math/87f9e315fd7e2ba406057a97300593c4802b53e4.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.338ex; width:1.33ex; height:1.676ex;" alt="{\displaystyle x}"></span>) и с севера на юг (<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle y}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>y</mi></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle y}</annotation></semantics></math></span><img src="/images/wiki/_math/b8a6208ec717213d4317e666f1ae872e00620a0d.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:1.155ex; height:2.009ex;" alt="{\displaystyle y}"></span>).

#### <a id="Расчет_по_Zevenbergen-Thorne_2"></a>Расчет по Zevenbergen-Thorne

Интегральное значение экспозиции поверхности в центральной ячейке скользящего окна по алгоритму Zevenbergen-Thorne определяется по формуле:

<a id="math_9"></a>

<table width="100%" style="border-bottom:none; border-top:none; background-color:#;">
<tbody><tr>
<td style="vertical-align:middle; text-align:center; padding-left:<strong class=" width="80"><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle \beta =-\tan ^{-1}\left({\frac {\pm H}{\pm G}}\right)}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<mi>β</mi>
<mo>=</mo>
<mo>−</mo>
<msup>
<mi>tan</mi>
<mrow class="MJX-TeXAtom-ORD">
<mo>−</mo>
<mn>1</mn>
</mrow>
</msup>
<mo>⁡</mo>
<mrow>
<mo>(</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mrow>
<mo>±</mo>
<mi>H</mi>
</mrow>
<mrow>
<mo>±</mo>
<mi>G</mi>
</mrow>
</mfrac>
</mrow>
<mo>)</mo>
</mrow>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle \beta =-\tan ^{-1}\left({\frac {\pm H}{\pm G}}\right)}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/b3c43feb581a77f6335c44357b17e1f1b753ac5c.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.505ex; width:20.447ex; height:6.176ex;" alt="{\displaystyle \beta =-\tan ^{-1}\left({\frac {\pm H}{\pm G}}\right)}"></span>
</td>
<td style="vertical-align:middle; text-align:right;" width="20">(9)
</td></tr></tbody></table>

В данном случае ± определяет в какой четверти находится β по отношению к выбранному направлению. Как правило, экспозиция отсчитывается по часовой стрелке от северного направления географического меридиана, потому [(9)](#math_9) приобретает следующий вид:

<a id="math_10"></a>

<table width="100%" style="border-bottom:none; border-top:none; background-color:#;">
<tbody><tr>
<td style="vertical-align:middle; text-align:center; padding-left:<strong class=" width="80"><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle \beta =180^{\circ }-\tan ^{-1}\left({\frac {\pm H}{\pm G}}\right)+90^{\circ }\left({\frac {\pm G}{\left|G\right|}}\right)}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<mi>β</mi>
<mo>=</mo>
<msup>
<mn>180</mn>
<mrow class="MJX-TeXAtom-ORD">
<mo>∘</mo>
</mrow>
</msup>
<mo>−</mo>
<msup>
<mi>tan</mi>
<mrow class="MJX-TeXAtom-ORD">
<mo>−</mo>
<mn>1</mn>
</mrow>
</msup>
<mo>⁡</mo>
<mrow>
<mo>(</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mrow>
<mo>±</mo>
<mi>H</mi>
</mrow>
<mrow>
<mo>±</mo>
<mi>G</mi>
</mrow>
</mfrac>
</mrow>
<mo>)</mo>
</mrow>
<mo>+</mo>
<msup>
<mn>90</mn>
<mrow class="MJX-TeXAtom-ORD">
<mo>∘</mo>
</mrow>
</msup>
<mrow>
<mo>(</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mrow>
<mo>±</mo>
<mi>G</mi>
</mrow>
<mrow>
<mo>|</mo>
<mi>G</mi>
<mo>|</mo>
</mrow>
</mfrac>
</mrow>
<mo>)</mo>
</mrow>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle \beta =180^{\circ }-\tan ^{-1}\left({\frac {\pm H}{\pm G}}\right)+90^{\circ }\left({\frac {\pm G}{\left|G\right|}}\right)}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/a482f9e08fea82658190c5063135e98c585d861c.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.671ex; width:40.133ex; height:6.343ex;" alt="{\displaystyle \beta =180^{\circ }-\tan ^{-1}\left({\frac {\pm H}{\pm G}}\right)+90^{\circ }\left({\frac {\pm G}{\left|G\right|}}\right)}"></span>
</td>
<td style="vertical-align:middle; text-align:right;" width="20">(10)
</td></tr></tbody></table>

Рассмотрим алгоритм на примере рис. 4. Уже известно, что по [(5)](#math_5) G=-0.35, а по [(6)](#math_6) H=-0.05. Тогда экспозиция в центральной ячейке, рассчитанная по [(10)](#math_10) составит:

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle \beta =180^{\circ }-\tan ^{-1}\left({\frac {-0.05}{-0.35}}\right)+90^{\circ }\left({\frac {-0.35}{\left|0.35\right|}}\right)=}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>β</mi><mo>=</mo><msup><mn>180</mn><mrow class="MJX-TeXAtom-ORD"><mo>∘</mo></mrow></msup><mo>−</mo><msup><mi>tan</mi><mrow class="MJX-TeXAtom-ORD"><mo>−</mo><mn>1</mn></mrow></msup><mo>⁡</mo><mrow><mo>(</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><mo>−</mo><mn>0.05</mn></mrow><mrow><mo>−</mo><mn>0.35</mn></mrow></mfrac></mrow><mo>)</mo></mrow><mo>+</mo><msup><mn>90</mn><mrow class="MJX-TeXAtom-ORD"><mo>∘</mo></mrow></msup><mrow><mo>(</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><mo>−</mo><mn>0.35</mn></mrow><mrow><mo>|</mo><mn>0.35</mn><mo>|</mo></mrow></mfrac></mrow><mo>)</mo></mrow><mo>=</mo></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle &#92;beta =180^{&#92;circ }-&#92;tan ^{-1}&#92;left({&#92;frac {-0.05}{-0.35}}&#92;right)+90^{&#92;circ }&#92;left({&#92;frac {-0.35}{&#92;left|0.35&#92;right|}}&#92;right)=}</annotation></semantics></math></span><img src="/images/wiki/_math/229844dcbfa5a62dfc49f33b28ceb34f50c6e4cd.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.671ex; width:46.964ex; height:6.343ex;" alt="{\displaystyle \beta =180^{\circ }-\tan ^{-1}\left({\frac {-0.05}{-0.35}}\right)+90^{\circ }\left({\frac {-0.35}{\left|0.35\right|}}\right)=}"></span>\
<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle =180^{\circ }-\tan ^{-1}\left(0.1429\right)+90^{\circ }\left(-1\right)=180^{\circ }-8.1325^{\circ }-90^{\circ }=81.87^{\circ }}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mo>=</mo><msup><mn>180</mn><mrow class="MJX-TeXAtom-ORD"><mo>∘</mo></mrow></msup><mo>−</mo><msup><mi>tan</mi><mrow class="MJX-TeXAtom-ORD"><mo>−</mo><mn>1</mn></mrow></msup><mo>⁡</mo><mrow><mo>(</mo><mn>0.1429</mn><mo>)</mo></mrow><mo>+</mo><msup><mn>90</mn><mrow class="MJX-TeXAtom-ORD"><mo>∘</mo></mrow></msup><mrow><mo>(</mo><mrow><mo>−</mo><mn>1</mn></mrow><mo>)</mo></mrow><mo>=</mo><msup><mn>180</mn><mrow class="MJX-TeXAtom-ORD"><mo>∘</mo></mrow></msup><mo>−</mo><msup><mn>8.1325</mn><mrow class="MJX-TeXAtom-ORD"><mo>∘</mo></mrow></msup><mo>−</mo><msup><mn>90</mn><mrow class="MJX-TeXAtom-ORD"><mo>∘</mo></mrow></msup><mo>=</mo><msup><mn>81.87</mn><mrow class="MJX-TeXAtom-ORD"><mo>∘</mo></mrow></msup></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle =180^{&#92;circ }-&#92;tan ^{-1}&#92;left(0.1429&#92;right)+90^{&#92;circ }&#92;left(-1&#92;right)=180^{&#92;circ }-8.1325^{&#92;circ }-90^{&#92;circ }=81.87^{&#92;circ }}</annotation></semantics></math></span><img src="/images/wiki/_math/f892837335382ca0900b7373a0ab8a144e27f977.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.838ex; width:68.845ex; height:3.176ex;" alt="{\displaystyle =180^{\circ }-\tan ^{-1}\left(0.1429\right)+90^{\circ }\left(-1\right)=180^{\circ }-8.1325^{\circ }-90^{\circ }=81.87^{\circ }}"></span>

#### <a id="Интерпретация_2"></a>Интерпретация

Функциональная интерпретация экспозиции может вестись в нескольких направлениях, поскольку она характеризует:

- *основное направление линий тока*, т.е. когда вода (или другой способный к перемещению материал) движется под действием силы тяжести вниз по склону, он делает это в направлении, которое определяется экспозицией. Эта зависимость положена в основу гидрологических алгоритмов моделирования поверхностного стока.

- *ориентацию участка по отношению к потоку солнечных лучей*, а значит и количество радиации, получаемой земной поверхностью – инсоляцию. Благодаря этому экспозиция существенно влияет на локальный климат (микроклимат) участка. Например, в северном полушарии склоны южной экспозиции прогреваются лучше, чем северной. Кроме того, вследствие большей эвапотранспирации южные склоны суше северных. Количество солнечной радиации непосредственно определяет интенсивность развития растений и их биологическую продуктивность. Такие закономерности иногда обуславливают довольно-таки существенные азональные и локальные отличия в почвенном и растительном покрове, сезонном течении функциональных процессов.

Отмеченные выше особенности распределения тепла дополнительно усложняются тем, что склоны восточной и западной ориентации формально имея одинаковую экспозицию (по 90°), демонстрируют контрастность тепловых условий. Это объясняется тем, что на восточные склоны солнечные лучи попадают в утренние прохладные часы и тратятся на прогревание поверхности, а западные склоны освещаются во второй половине дня, когда поверхность уже прогрета. В результате, западные склоны несколько теплее и суше, чем восточные. М. Гродзинский (2013) отмечает, что при весьма значительной крутизне склонов (особенно в горных ландшафтах) склоны юго-западной экспозиции оказываются тепле и суше, чем южной экспозиции, а склоны северо-восточной экспозиции – холоднее и влажнее, чем северные. Еще раньше эту особенность отметил Р. Уиттекер (1980), который самым холодным считает не северное, а северо-восточное местоположение, а наиболее теплым – юго-западное.

Типология инсоляционных местоположений проводится по сторонам горизонта (румбам)

| северное | N | 0-22.5°; 337.5-360° |
| --- | --- | --- |
| северо-восточное | NE | 22.5-67.5° |
| восточное | E | 67.5-112.5° |
| юго-восточное | SE | 112.5-157.5° |
| южное | S | 157.5-202.5° |
| юго-западное | SW | 202.5-247.5° |
| западное | W | 247.5-292.5° |
| северо-западное | NW | 292.5-337.5° |

Определение соотношения по теплообеспеченности между этими типами может трактоваться по-разному с учетом того, как будут рассматриваться склоны восточной и западной экспозиций. Поэтому возможно несколько вариантов упорядочивания местоположений в инсоляционный ряд (рис. 6).

Варианты рядов тепло(влаго)обеспеченности по инсоляционной экспозиции (Гродзинский, 2013)

|  | Холодно =\> Тепло<br>Влажно =\> Сухо |
| --- | --- |
| Ориентационный ряд | N → NE=NW → E=W → SE=SW → S |
| Традиционный "компасный" ряд | N → NE → NW → E → W → SE → SW → S |
| Ряд Уиттекера | NE → N → NW → E → W → SE → S → SW |

<div class="thumb tnone"><div class="thumbinner" style="width:752px;"><a href="/images/wiki/geomorphometric-parameters-theory/Geomorpho_theory_06.png" class="image"><img alt="" src="/images/wiki/geomorphometric-parameters-theory/Geomorpho_theory_06.png" decoding="async" width="750" height="284" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/geomorphometric-parameters-theory/Geomorpho_theory_06.png" class="internal" title="Увеличить"></a></div>Рис. 6 Варианты типологии инсоляционных местоположений (Гродзинский 2013): а – по ориентационному, б – по «компасному», в – по экологическому (топографический ряд Уиттекера) принципу; 1-8 – типы местоположений (увеличение порядкового номера указывает на увеличение сухости местоположения).</div></div></div>

## <a id="Основные_геоморфометрические_параметры,_рассчитываемые_на_основе_производных_второго_порядка"></a>Основные геоморфометрические параметры, рассчитываемые на основе производных второго порядка

Для рассмотренных выше производных функции [(1)](#math_1) в свою очередь могут быть рассчитаны производные. И если первая производная описывала градиент поверхности (его величину и направление), то вторая фиксирует меру изменений этого градиента, т.е. является градиентом первой производной в заданном направлении. На производных второго порядка основывается система морфометрических кривизн, описывающих форму поверхности.

В общем, кривизну в некоторой точке поверхности можно описать как кривизну линии, образованную пересечением земной поверхности и плоскости определенной ориентации, которая проходит через заданную точку. Наиболее часто в геморфометрическом анализе используются горизонтальная (плановая), вертикальная (профильная) и (средняя, общая) кривизна. Рассмотрим особенности их расчета и физический смысл подробнее.

### <a id="Горизонтальная_(плановая)_кривизна_(Plane_Curvature)"></a>Горизонтальная (плановая) кривизна (Plane Curvature)

#### <a id="Понятие_3"></a>Понятие

*Горизонтальная (плановая) кривизна – кривизна линии, образованной пересечением земной поверхности с плоскостью, перпендикулярной к направлению ориентации максимального градиента (экспозиции). Как производная второго порядка, горизонтальная кривизна описывает градиент экспозиции вдоль заданного контура* (рис. 7).

<div class="thumb tnone"><div class="thumbinner" style="width:302px;"><a href="/images/wiki/geomorphometric-parameters-theory/Geomorpho_theory_07.png" class="image"><img alt="" src="/images/wiki/geomorphometric-parameters-theory/Geomorpho_theory_07.png" decoding="async" width="300" height="265" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/geomorphometric-parameters-theory/Geomorpho_theory_07.png" class="internal" title="Увеличить"></a></div>Рис. 7 Определение горизонтальной (плановой) кривизны</div></div></div>

Если земная поверхность представлена функцией [(1)](#math_1), то плановая кривизна является функцией ее частичных производных:

<a id="math_11"></a>

<table width="100%" style="border-bottom:none; border-top:none; background-color:#;">
<tbody><tr>
<td style="vertical-align:middle; text-align:left; padding-left:<strong class=" width="80"><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle PLANC={\frac {\left({\frac {\partial z}{\partial y}}\right)^{2}{\frac {\partial ^{2}z}{\partial x^{2}}}-2{\frac {\partial z}{\partial x}}{\frac {\partial z}{\partial y}}{\frac {\partial ^{2}z}{\partial x\partial y}}+\left({\frac {\partial z}{\partial x}}\right)^{2}{\frac {\partial ^{2}z}{\partial y^{2}}}}{\sqrt {\left(\left({\frac {\partial z}{\partial x}}\right)^{2}+\left({\frac {\partial z}{\partial y}}\right)^{2}\right)^{3}}}}}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<mi>P</mi>
<mi>L</mi>
<mi>A</mi>
<mi>N</mi>
<mi>C</mi>
<mo>=</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mrow>
<msup>
<mrow>
<mo>(</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mrow>
<mi mathvariant="normal">∂</mi>
<mi>z</mi>
</mrow>
<mrow>
<mi mathvariant="normal">∂</mi>
<mi>y</mi>
</mrow>
</mfrac>
</mrow>
<mo>)</mo>
</mrow>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mrow>
<msup>
<mi mathvariant="normal">∂</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
<mi>z</mi>
</mrow>
<mrow>
<mi mathvariant="normal">∂</mi>
<msup>
<mi>x</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
</mrow>
</mfrac>
</mrow>
<mo>−</mo>
<mn>2</mn>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mrow>
<mi mathvariant="normal">∂</mi>
<mi>z</mi>
</mrow>
<mrow>
<mi mathvariant="normal">∂</mi>
<mi>x</mi>
</mrow>
</mfrac>
</mrow>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mrow>
<mi mathvariant="normal">∂</mi>
<mi>z</mi>
</mrow>
<mrow>
<mi mathvariant="normal">∂</mi>
<mi>y</mi>
</mrow>
</mfrac>
</mrow>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mrow>
<msup>
<mi mathvariant="normal">∂</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
<mi>z</mi>
</mrow>
<mrow>
<mi mathvariant="normal">∂</mi>
<mi>x</mi>
<mi mathvariant="normal">∂</mi>
<mi>y</mi>
</mrow>
</mfrac>
</mrow>
<mo>+</mo>
<msup>
<mrow>
<mo>(</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mrow>
<mi mathvariant="normal">∂</mi>
<mi>z</mi>
</mrow>
<mrow>
<mi mathvariant="normal">∂</mi>
<mi>x</mi>
</mrow>
</mfrac>
</mrow>
<mo>)</mo>
</mrow>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mrow>
<msup>
<mi mathvariant="normal">∂</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
<mi>z</mi>
</mrow>
<mrow>
<mi mathvariant="normal">∂</mi>
<msup>
<mi>y</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
</mrow>
</mfrac>
</mrow>
</mrow>
<msqrt>
<msup>
<mrow>
<mo>(</mo>
<mrow>
<msup>
<mrow>
<mo>(</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mrow>
<mi mathvariant="normal">∂</mi>
<mi>z</mi>
</mrow>
<mrow>
<mi mathvariant="normal">∂</mi>
<mi>x</mi>
</mrow>
</mfrac>
</mrow>
<mo>)</mo>
</mrow>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
<mo>+</mo>
<msup>
<mrow>
<mo>(</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mrow>
<mi mathvariant="normal">∂</mi>
<mi>z</mi>
</mrow>
<mrow>
<mi mathvariant="normal">∂</mi>
<mi>y</mi>
</mrow>
</mfrac>
</mrow>
<mo>)</mo>
</mrow>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
</mrow>
<mo>)</mo>
</mrow>
<mrow class="MJX-TeXAtom-ORD">
<mn>3</mn>
</mrow>
</msup>
</msqrt>
</mfrac>
</mrow>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle PLANC={\frac {\left({\frac {\partial z}{\partial y}}\right)^{2}{\frac {\partial ^{2}z}{\partial x^{2}}}-2{\frac {\partial z}{\partial x}}{\frac {\partial z}{\partial y}}{\frac {\partial ^{2}z}{\partial x\partial y}}+\left({\frac {\partial z}{\partial x}}\right)^{2}{\frac {\partial ^{2}z}{\partial y^{2}}}}{\sqrt {\left(\left({\frac {\partial z}{\partial x}}\right)^{2}+\left({\frac {\partial z}{\partial y}}\right)^{2}\right)^{3}}}}}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/fd09e251c864db28cd0ffaa6d402222c73276993.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -7.338ex; width:49.344ex; height:13.509ex;" alt="{\displaystyle PLANC={\frac {\left({\frac {\partial z}{\partial y}}\right)^{2}{\frac {\partial ^{2}z}{\partial x^{2}}}-2{\frac {\partial z}{\partial x}}{\frac {\partial z}{\partial y}}{\frac {\partial ^{2}z}{\partial x\partial y}}+\left({\frac {\partial z}{\partial x}}\right)^{2}{\frac {\partial ^{2}z}{\partial y^{2}}}}{\sqrt {\left(\left({\frac {\partial z}{\partial x}}\right)^{2}+\left({\frac {\partial z}{\partial y}}\right)^{2}\right)^{3}}}}}"></span>
</td>
<td style="vertical-align:middle; text-align:right;" width="20">(11)
</td></tr></tbody></table>

#### <a id="Расчет_по_Zevenbergen-Thorne_3"></a>Расчет по Zevenbergen-Thorne

Для получения значения горизонтальной кривизны на основе алгоритма Zevenbergen-Thorne используют следующее выражение:

<a id="math_12"></a>

<table width="100%" style="border-bottom:none; border-top:none; background-color:#;">
<tbody><tr>
<td style="vertical-align:middle; text-align:left; padding-left:<strong class=" width="80"><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle PLANC={\frac {-2\left(DH^{2}+EG^{2}-FGH\right)}{\left(G^{2}+H^{2}\right)}}\times 100^{optionally}}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<mi>P</mi>
<mi>L</mi>
<mi>A</mi>
<mi>N</mi>
<mi>C</mi>
<mo>=</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mrow>
<mo>−</mo>
<mn>2</mn>
<mrow>
<mo>(</mo>
<mrow>
<mi>D</mi>
<msup>
<mi>H</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
<mo>+</mo>
<mi>E</mi>
<msup>
<mi>G</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
<mo>−</mo>
<mi>F</mi>
<mi>G</mi>
<mi>H</mi>
</mrow>
<mo>)</mo>
</mrow>
</mrow>
<mrow>
<mo>(</mo>
<mrow>
<msup>
<mi>G</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
<mo>+</mo>
<msup>
<mi>H</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
</mrow>
<mo>)</mo>
</mrow>
</mfrac>
</mrow>
<mo>×</mo>
<msup>
<mn>100</mn>
<mrow class="MJX-TeXAtom-ORD">
<mi>o</mi>
<mi>p</mi>
<mi>t</mi>
<mi>i</mi>
<mi>o</mi>
<mi>n</mi>
<mi>a</mi>
<mi>l</mi>
<mi>l</mi>
<mi>y</mi>
</mrow>
</msup>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle PLANC={\frac {-2\left(DH^{2}+EG^{2}-FGH\right)}{\left(G^{2}+H^{2}\right)}}\times 100^{optionally}}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/ac80a7c22bb9ceb09f0412cda242bc5249c55236.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.671ex; width:53.17ex; height:6.843ex;" alt="{\displaystyle PLANC={\frac {-2\left(DH^{2}+EG^{2}-FGH\right)}{\left(G^{2}+H^{2}\right)}}\times 100^{optionally}}"></span>
</td>
<td style="vertical-align:middle; text-align:right;" width="20">(12)
</td></tr></tbody></table>

В данном случае G и Н рассчитываются по выражениям [(5)](#math_5) и [(6)](#math_6) соответственно, а другие частные производные как:

<a id="math_13"></a>

<table width="100%" style="border-bottom:none; border-top:none; background-color:#;">
<tbody><tr>
<td style="vertical-align:middle; text-align:left; padding-left:<strong class=" width="80"><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle D={\frac {\left[{\frac {\left(z_{4}+z_{6}\right)}{2}}-z_{5}\right]}{l^{2}}}}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<mi>D</mi>
<mo>=</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mrow>
<mo>[</mo>
<mrow>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mrow>
<mo>(</mo>
<mrow>
<msub>
<mi>z</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>4</mn>
</mrow>
</msub>
<mo>+</mo>
<msub>
<mi>z</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>6</mn>
</mrow>
</msub>
</mrow>
<mo>)</mo>
</mrow>
<mn>2</mn>
</mfrac>
</mrow>
<mo>−</mo>
<msub>
<mi>z</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>5</mn>
</mrow>
</msub>
</mrow>
<mo>]</mo>
</mrow>
<msup>
<mi>l</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
</mfrac>
</mrow>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle D={\frac {\left[{\frac {\left(z_{4}+z_{6}\right)}{2}}-z_{5}\right]}{l^{2}}}}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/9aea8652a1ccc38b406d5737fb5491e1c44a1d21.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.171ex; width:19.616ex; height:7.843ex;" alt="{\displaystyle D={\frac {\left[{\frac {\left(z_{4}+z_{6}\right)}{2}}-z_{5}\right]}{l^{2}}}}"></span>
</td>
<td style="vertical-align:middle; text-align:right;" width="20">(13)
</td></tr></tbody></table>

<a id="math_14"></a>

<table width="100%" style="border-bottom:none; border-top:none; background-color:#;">
<tbody><tr>
<td style="vertical-align:middle; text-align:left; padding-left:<strong class=" width="80"><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle E={\frac {\left[{\frac {\left(z_{2}+z_{8}\right)}{2}}-z_{5}\right]}{l^{2}}}}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<mi>E</mi>
<mo>=</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mrow>
<mo>[</mo>
<mrow>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mrow>
<mo>(</mo>
<mrow>
<msub>
<mi>z</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msub>
<mo>+</mo>
<msub>
<mi>z</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>8</mn>
</mrow>
</msub>
</mrow>
<mo>)</mo>
</mrow>
<mn>2</mn>
</mfrac>
</mrow>
<mo>−</mo>
<msub>
<mi>z</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>5</mn>
</mrow>
</msub>
</mrow>
<mo>]</mo>
</mrow>
<msup>
<mi>l</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
</mfrac>
</mrow>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle E={\frac {\left[{\frac {\left(z_{2}+z_{8}\right)}{2}}-z_{5}\right]}{l^{2}}}}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/85a5168e2e46d6b484ccedc82e5ab86876a0015d.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.171ex; width:19.467ex; height:7.843ex;" alt="{\displaystyle E={\frac {\left[{\frac {\left(z_{2}+z_{8}\right)}{2}}-z_{5}\right]}{l^{2}}}}"></span>
</td>
<td style="vertical-align:middle; text-align:right;" width="20">(14)
</td></tr></tbody></table>

<a id="math_15"></a>

<table width="100%" style="border-bottom:none; border-top:none; background-color:#;">
<tbody><tr>
<td style="vertical-align:middle; text-align:left; padding-left:<strong class=" width="80"><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle F={\frac {\left(z_{3}-z_{1}+z_{7}-z_{9}\right)}{4l^{2}}}}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<mi>F</mi>
<mo>=</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mrow>
<mo>(</mo>
<mrow>
<msub>
<mi>z</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>3</mn>
</mrow>
</msub>
<mo>−</mo>
<msub>
<mi>z</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>1</mn>
</mrow>
</msub>
<mo>+</mo>
<msub>
<mi>z</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>7</mn>
</mrow>
</msub>
<mo>−</mo>
<msub>
<mi>z</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>9</mn>
</mrow>
</msub>
</mrow>
<mo>)</mo>
</mrow>
<mrow>
<mn>4</mn>
<msup>
<mi>l</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
</mrow>
</mfrac>
</mrow>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle F={\frac {\left(z_{3}-z_{1}+z_{7}-z_{9}\right)}{4l^{2}}}}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/cc94019f2c63fb922960e3ba8ad2ef0a8305031c.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.171ex; width:24.547ex; height:6.009ex;" alt="{\displaystyle F={\frac {\left(z_{3}-z_{1}+z_{7}-z_{9}\right)}{4l^{2}}}}"></span>
</td>
<td style="vertical-align:middle; text-align:right;" width="20">(15)
</td></tr></tbody></table>

Рассмотрим алгоритм на примере рис. 4. Уже известно, что по [(5)](#math_5) G=-0.35, а по [(6)](#math_6) H=-0.05. Рассчитаем другие частные производные:

по [(13)](#math_13) <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle D={\frac {\left[{\frac {\left(10+3\right)}{2}}-4\right]}{10^{2}}}={\frac {2.5}{100}}=0.025}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>D</mi><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><mo>&#91;</mo><mrow><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><mo>(</mo><mrow><mn>10</mn><mo>+</mo><mn>3</mn></mrow><mo>)</mo></mrow><mn>2</mn></mfrac></mrow><mo>−</mo><mn>4</mn></mrow><mo>&#93;</mo></mrow><msup><mn>10</mn><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msup></mfrac></mrow><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mn>2.5</mn><mn>100</mn></mfrac></mrow><mo>=</mo><mn>0.025</mn></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle D={&#92;frac {&#92;left&#91;{&#92;frac {&#92;left(10+3&#92;right)}{2}}-4&#92;right&#93;}{10^{2}}}={&#92;frac {2.5}{100}}=0.025}</annotation></semantics></math></span><img src="/images/wiki/_math/2c015b17f179873b28c3694673abfa6e5640d7fd.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.338ex; width:33.734ex; height:8.009ex;" alt="{\displaystyle D={\frac {\left[{\frac {\left(10+3\right)}{2}}-4\right]}{10^{2}}}={\frac {2.5}{100}}=0.025}"></span>

по [(14)](#math_14) <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle E={\frac {\left[{\frac {\left(6+7\right)}{2}}-4\right]}{10^{2}}}={\frac {2.5}{100}}=0.025}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>E</mi><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><mo>&#91;</mo><mrow><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><mo>(</mo><mrow><mn>6</mn><mo>+</mo><mn>7</mn></mrow><mo>)</mo></mrow><mn>2</mn></mfrac></mrow><mo>−</mo><mn>4</mn></mrow><mo>&#93;</mo></mrow><msup><mn>10</mn><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msup></mfrac></mrow><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mn>2.5</mn><mn>100</mn></mfrac></mrow><mo>=</mo><mn>0.025</mn></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle E={&#92;frac {&#92;left&#91;{&#92;frac {&#92;left(6+7&#92;right)}{2}}-4&#92;right&#93;}{10^{2}}}={&#92;frac {2.5}{100}}=0.025}</annotation></semantics></math></span><img src="/images/wiki/_math/6d065a3a884cc76bc4f0aedf0581461b8a185ea7.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.338ex; width:32.763ex; height:8.009ex;" alt="{\displaystyle E={\frac {\left[{\frac {\left(6+7\right)}{2}}-4\right]}{10^{2}}}={\frac {2.5}{100}}=0.025}"></span>

по [(15)](#math_15) <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle F={\frac {\left(9-4+8-1\right)}{4\times 10^{2}}}={\frac {12}{400}}=0.03}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>F</mi><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><mo>(</mo><mrow><mn>9</mn><mo>−</mo><mn>4</mn><mo>+</mo><mn>8</mn><mo>−</mo><mn>1</mn></mrow><mo>)</mo></mrow><mrow><mn>4</mn><mo>×</mo><msup><mn>10</mn><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msup></mrow></mfrac></mrow><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mn>12</mn><mn>400</mn></mfrac></mrow><mo>=</mo><mn>0.03</mn></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle F={&#92;frac {&#92;left(9-4+8-1&#92;right)}{4&#92;times 10^{2}}}={&#92;frac {12}{400}}=0.03}</annotation></semantics></math></span><img src="/images/wiki/_math/802fc753b7af9d387e4c71461898c576cd687b8b.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.338ex; width:35.31ex; height:6.176ex;" alt="{\displaystyle F={\frac {\left(9-4+8-1\right)}{4\times 10^{2}}}={\frac {12}{400}}=0.03}"></span>

Тогда горизонтальная кривизна для центральной ячейки, полученная по [(12)](#math_12) составит:

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle PLANC={\frac {-2\left(0.025\times \left(-0.05\right)^{2}+0.025\times \left(-0.35\right)^{2}-0.03\times \left(-0.35\right)\times \left(-0.05\right)\right)}{\left(-0.35\right)^{2}+\left(-0.05\right)^{2}}}=}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>P</mi><mi>L</mi><mi>A</mi><mi>N</mi><mi>C</mi><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><mo>−</mo><mn>2</mn><mrow><mo>(</mo><mrow><mn>0.025</mn><mo>×</mo><msup><mrow><mo>(</mo><mrow><mo>−</mo><mn>0.05</mn></mrow><mo>)</mo></mrow><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msup><mo>+</mo><mn>0.025</mn><mo>×</mo><msup><mrow><mo>(</mo><mrow><mo>−</mo><mn>0.35</mn></mrow><mo>)</mo></mrow><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msup><mo>−</mo><mn>0.03</mn><mo>×</mo><mrow><mo>(</mo><mrow><mo>−</mo><mn>0.35</mn></mrow><mo>)</mo></mrow><mo>×</mo><mrow><mo>(</mo><mrow><mo>−</mo><mn>0.05</mn></mrow><mo>)</mo></mrow></mrow><mo>)</mo></mrow></mrow><mrow><msup><mrow><mo>(</mo><mrow><mo>−</mo><mn>0.35</mn></mrow><mo>)</mo></mrow><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msup><mo>+</mo><msup><mrow><mo>(</mo><mrow><mo>−</mo><mn>0.05</mn></mrow><mo>)</mo></mrow><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msup></mrow></mfrac></mrow><mo>=</mo></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle PLANC={&#92;frac {-2&#92;left(0.025&#92;times &#92;left(-0.05&#92;right)^{2}+0.025&#92;times &#92;left(-0.35&#92;right)^{2}-0.03&#92;times &#92;left(-0.35&#92;right)&#92;times &#92;left(-0.05&#92;right)&#92;right)}{&#92;left(-0.35&#92;right)^{2}+&#92;left(-0.05&#92;right)^{2}}}=}</annotation></semantics></math></span><img src="/images/wiki/_math/6120c61032ea546731b4c6fed27c844db2088c77.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -3.171ex; width:86.307ex; height:8.843ex;" alt="{\displaystyle PLANC={\frac {-2\left(0.025\times \left(-0.05\right)^{2}+0.025\times \left(-0.35\right)^{2}-0.03\times \left(-0.35\right)\times \left(-0.05\right)\right)}{\left(-0.35\right)^{2}+\left(-0.05\right)^{2}}}=}"></span>\
<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle ={\frac {-2\left(0.025\times 0.0025+0.025\times 0.1225-0.000525\right)}{0.1225+0.0025}}={\frac {-0.0052}{0.125}}=-0.0416}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><mo>−</mo><mn>2</mn><mrow><mo>(</mo><mrow><mn>0.025</mn><mo>×</mo><mn>0.0025</mn><mo>+</mo><mn>0.025</mn><mo>×</mo><mn>0.1225</mn><mo>−</mo><mn>0.000525</mn></mrow><mo>)</mo></mrow></mrow><mrow><mn>0.1225</mn><mo>+</mo><mn>0.0025</mn></mrow></mfrac></mrow><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><mo>−</mo><mn>0.0052</mn></mrow><mn>0.125</mn></mfrac></mrow><mo>=</mo><mo>−</mo><mn>0.0416</mn></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle ={&#92;frac {-2&#92;left(0.025&#92;times 0.0025+0.025&#92;times 0.1225-0.000525&#92;right)}{0.1225+0.0025}}={&#92;frac {-0.0052}{0.125}}=-0.0416}</annotation></semantics></math></span><img src="/images/wiki/_math/da27b99b7951948af25ca80be93ee7f118c30c25.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.005ex; width:75.681ex; height:5.843ex;" alt="{\displaystyle ={\frac {-2\left(0.025\times 0.0025+0.025\times 0.1225-0.000525\right)}{0.1225+0.0025}}={\frac {-0.0052}{0.125}}=-0.0416}"></span>

#### <a id="Интерпретация_3"></a>Интерпретация

Единицами измерения кривизны земной поверхности являются 1/м, но в результате расчетов получаются в основном очень маленькие значения, потому для облегчения интерпретации рекомендуется умножать их на 100. В таком случае кривизна характеризует изменение определенного градиента (для горизонтальной кривизны – экспозиции) на 100 м движения вдоль определенного направления. При интерпретации значений кривизны нужно обращать внимание как на величину самого значения (модуль), так и на его знак.

Модуль кривизны обратный радиусу кривой в данной точке, т.е. линии с плавным изгибом (и большим радиусом) имеют малую кривизну, и наоборот – большие значения кривизны соответствуют сильно изогнутым кривым с малым радиусом. Иными словами, чем больше значение кривизны (без учета знака), тем более выгнутой/ выпуклой является поверхность и наоборот.

<div class="thumb tnone"><div class="thumbinner" style="width:402px;"><a href="/images/wiki/geomorphometric-parameters-theory/Geomorpho_theory_08.png" class="image"><img alt="" src="/images/wiki/geomorphometric-parameters-theory/Geomorpho_theory_08.png" decoding="async" width="400" height="163" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/geomorphometric-parameters-theory/Geomorpho_theory_08.png" class="internal" title="Увеличить"></a></div>Рис. 8 Кривизна линий в заданной точке составляет 1/R , т.е. обратна радиусу R круга, вписанного в кривую в данной точке. В науках про землю согласовано, что кривизна положительная для выпуклых форм поверхности (R<sub>2</sub>>0) и отрицательная – для вогнутых (R<sub>1</sub>&#x3C;0) (Geomorphometry 2008)</div></div></div>

Знак, который присваивается значению кривизны, зависит от конкретной реализации расчетного алгоритма. Например в оригинальной работе Zevenbergen-Thorne (1987) выражение [(12)](#math_12) не содержит знака «–», но реализация его в SAGA предусматривает умножение на –2. В результате, рассчитанная горизонтальная кривизна будет иметь положительные значения для выпуклых поверхностей и отрицательные для вогнутых, нулевые значения отвечают плоским в плане поверхностям (рис. 9).

<div class="thumb tnone"><div class="thumbinner" style="width:402px;"><a href="/images/wiki/geomorphometric-parameters-theory/Geomorpho_theory_09.png" class="image"><img alt="" src="/images/wiki/geomorphometric-parameters-theory/Geomorpho_theory_09.png" decoding="async" width="400" height="123" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/geomorphometric-parameters-theory/Geomorpho_theory_09.png" class="internal" title="Увеличить"></a></div>Рис. 9 Горизонтальная кривизна перпендикулярна направлению склона и влияет на конвергентность/ дивергентность поверхностного стока (Buckley 2010)</div></div></div>

Горизонтальная кривизна описывает так называемый первый механизм аккумуляции, который зависит от способности потока сворачиваться по мере движения по земной поверхности (рис. 10).

<div class="thumb tnone"><div class="thumbinner" style="width:302px;"><a href="/images/wiki/geomorphometric-parameters-theory/Geomorpho_theory_10.png" class="image"><img alt="" src="/images/wiki/geomorphometric-parameters-theory/Geomorpho_theory_10.png" decoding="async" width="300" height="387" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/geomorphometric-parameters-theory/Geomorpho_theory_10.png" class="internal" title="Увеличить"></a></div>Рис. 10 Первый механизм аккумуляции реализуется за счет сближения линий тока в плане (Шарый 2006)</div></div></div>

Области с отрицательной плановой кривизной отвечают за вогнутые участки – зоны конвергенции, где происходит схождение линий тока. Области с положительной плановой кривизной характеризуют выгнутые участки – зоны дивергенции, где происходит расхождение линий тока. Благодаря этому плановая кривизна может быть использована для различия гребней, которым свойственен снос материала, и долин, которые этот материал аккумулируют.

### <a id="Вертикальная_(профильная)_кривизна_(Profile_curvature)"></a>Вертикальная (профильная) кривизна (Profile curvature)

#### <a id="Понятие_4"></a>Понятие

*Вертикальная (профильная) кривизна – кривизна линии, образованной пересечением земной поверхности и вертикальной плоскости. Как производная второго порядка вертикальная кривизна описывает градиент уклона вдоль заданного контура* (рис. 11).

<div class="thumb tnone"><div class="thumbinner" style="width:302px;"><a href="/images/wiki/geomorphometric-parameters-theory/Geomorpho_theory_11.png" class="image"><img alt="" src="/images/wiki/geomorphometric-parameters-theory/Geomorpho_theory_11.png" decoding="async" width="300" height="265" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/geomorphometric-parameters-theory/Geomorpho_theory_11.png" class="internal" title="Увеличить"></a></div>Рис. 11 Определение вертикальной (профильной) кривизны</div></div></div>

Если земная поверхность представлена функцией [(1)](#math_1), то профильная кривизна является функцией ее частных производных:

<a id="math_16"></a>

<table width="100%" style="border-bottom:none; border-top:none; background-color:#;">
<tbody><tr>
<td style="vertical-align:middle; text-align:left; padding-left:<strong class=" width="80"><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle PROFC={\frac {\left({\frac {\partial z}{\partial y}}\right)^{2}{\frac {\partial ^{2}z}{\partial x^{2}}}+2{\frac {\partial z}{\partial x}}{\frac {\partial z}{\partial y}}{\frac {\partial ^{2}z}{\partial x\partial y}}+\left({\frac {\partial z}{\partial x}}\right)^{2}{\frac {\partial ^{2}z}{\partial y^{2}}}}{\left(\left({\frac {\partial z}{\partial x}}\right)^{2}+\left({\frac {\partial z}{\partial y}}\right)^{2}\right){\sqrt {\left(1+\left({\frac {\partial z}{\partial x}}\right)^{2}+\left({\frac {\partial z}{\partial y}}\right)^{2}\right)^{3}}}}}}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<mi>P</mi>
<mi>R</mi>
<mi>O</mi>
<mi>F</mi>
<mi>C</mi>
<mo>=</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mrow>
<msup>
<mrow>
<mo>(</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mrow>
<mi mathvariant="normal">∂</mi>
<mi>z</mi>
</mrow>
<mrow>
<mi mathvariant="normal">∂</mi>
<mi>y</mi>
</mrow>
</mfrac>
</mrow>
<mo>)</mo>
</mrow>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mrow>
<msup>
<mi mathvariant="normal">∂</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
<mi>z</mi>
</mrow>
<mrow>
<mi mathvariant="normal">∂</mi>
<msup>
<mi>x</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
</mrow>
</mfrac>
</mrow>
<mo>+</mo>
<mn>2</mn>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mrow>
<mi mathvariant="normal">∂</mi>
<mi>z</mi>
</mrow>
<mrow>
<mi mathvariant="normal">∂</mi>
<mi>x</mi>
</mrow>
</mfrac>
</mrow>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mrow>
<mi mathvariant="normal">∂</mi>
<mi>z</mi>
</mrow>
<mrow>
<mi mathvariant="normal">∂</mi>
<mi>y</mi>
</mrow>
</mfrac>
</mrow>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mrow>
<msup>
<mi mathvariant="normal">∂</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
<mi>z</mi>
</mrow>
<mrow>
<mi mathvariant="normal">∂</mi>
<mi>x</mi>
<mi mathvariant="normal">∂</mi>
<mi>y</mi>
</mrow>
</mfrac>
</mrow>
<mo>+</mo>
<msup>
<mrow>
<mo>(</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mrow>
<mi mathvariant="normal">∂</mi>
<mi>z</mi>
</mrow>
<mrow>
<mi mathvariant="normal">∂</mi>
<mi>x</mi>
</mrow>
</mfrac>
</mrow>
<mo>)</mo>
</mrow>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mrow>
<msup>
<mi mathvariant="normal">∂</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
<mi>z</mi>
</mrow>
<mrow>
<mi mathvariant="normal">∂</mi>
<msup>
<mi>y</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
</mrow>
</mfrac>
</mrow>
</mrow>
<mrow>
<mrow>
<mo>(</mo>
<mrow>
<msup>
<mrow>
<mo>(</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mrow>
<mi mathvariant="normal">∂</mi>
<mi>z</mi>
</mrow>
<mrow>
<mi mathvariant="normal">∂</mi>
<mi>x</mi>
</mrow>
</mfrac>
</mrow>
<mo>)</mo>
</mrow>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
<mo>+</mo>
<msup>
<mrow>
<mo>(</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mrow>
<mi mathvariant="normal">∂</mi>
<mi>z</mi>
</mrow>
<mrow>
<mi mathvariant="normal">∂</mi>
<mi>y</mi>
</mrow>
</mfrac>
</mrow>
<mo>)</mo>
</mrow>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
</mrow>
<mo>)</mo>
</mrow>
<mrow class="MJX-TeXAtom-ORD">
<msqrt>
<msup>
<mrow>
<mo>(</mo>
<mrow>
<mn>1</mn>
<mo>+</mo>
<msup>
<mrow>
<mo>(</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mrow>
<mi mathvariant="normal">∂</mi>
<mi>z</mi>
</mrow>
<mrow>
<mi mathvariant="normal">∂</mi>
<mi>x</mi>
</mrow>
</mfrac>
</mrow>
<mo>)</mo>
</mrow>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
<mo>+</mo>
<msup>
<mrow>
<mo>(</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mrow>
<mi mathvariant="normal">∂</mi>
<mi>z</mi>
</mrow>
<mrow>
<mi mathvariant="normal">∂</mi>
<mi>y</mi>
</mrow>
</mfrac>
</mrow>
<mo>)</mo>
</mrow>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
</mrow>
<mo>)</mo>
</mrow>
<mrow class="MJX-TeXAtom-ORD">
<mn>3</mn>
</mrow>
</msup>
</msqrt>
</mrow>
</mrow>
</mfrac>
</mrow>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle PROFC={\frac {\left({\frac {\partial z}{\partial y}}\right)^{2}{\frac {\partial ^{2}z}{\partial x^{2}}}+2{\frac {\partial z}{\partial x}}{\frac {\partial z}{\partial y}}{\frac {\partial ^{2}z}{\partial x\partial y}}+\left({\frac {\partial z}{\partial x}}\right)^{2}{\frac {\partial ^{2}z}{\partial y^{2}}}}{\left(\left({\frac {\partial z}{\partial x}}\right)^{2}+\left({\frac {\partial z}{\partial y}}\right)^{2}\right){\sqrt {\left(1+\left({\frac {\partial z}{\partial x}}\right)^{2}+\left({\frac {\partial z}{\partial y}}\right)^{2}\right)^{3}}}}}}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/35c1f82d8aeab909e022054b9c96333b724103b1.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -7.338ex; width:58.922ex; height:13.509ex;" alt="{\displaystyle PROFC={\frac {\left({\frac {\partial z}{\partial y}}\right)^{2}{\frac {\partial ^{2}z}{\partial x^{2}}}+2{\frac {\partial z}{\partial x}}{\frac {\partial z}{\partial y}}{\frac {\partial ^{2}z}{\partial x\partial y}}+\left({\frac {\partial z}{\partial x}}\right)^{2}{\frac {\partial ^{2}z}{\partial y^{2}}}}{\left(\left({\frac {\partial z}{\partial x}}\right)^{2}+\left({\frac {\partial z}{\partial y}}\right)^{2}\right){\sqrt {\left(1+\left({\frac {\partial z}{\partial x}}\right)^{2}+\left({\frac {\partial z}{\partial y}}\right)^{2}\right)^{3}}}}}}"></span>
</td>
<td style="vertical-align:middle; text-align:right;" width="20">(16)
</td></tr></tbody></table>

#### <a id="Расчет_по_Zevenbergen-Thorne_4"></a>Расчет по Zevenbergen-Thorne

Для получения значения вертикальной кривизны на основе алгоритма Zevenbergen-Thorne в SAGA используется следующее выражение:

<a id="math_17"></a>

<table width="100%" style="border-bottom:none; border-top:none; background-color:#;">
<tbody><tr>
<td style="vertical-align:middle; text-align:left; padding-left:<strong class=" width="80"><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle PLANC={\frac {-2\left(DG^{2}+EH^{2}+FGH\right)}{\left(G^{2}+H^{2}\right)}}\times 100^{optionally}}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<mi>P</mi>
<mi>L</mi>
<mi>A</mi>
<mi>N</mi>
<mi>C</mi>
<mo>=</mo>
<mrow class="MJX-TeXAtom-ORD">
<mfrac>
<mrow>
<mo>−</mo>
<mn>2</mn>
<mrow>
<mo>(</mo>
<mrow>
<mi>D</mi>
<msup>
<mi>G</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
<mo>+</mo>
<mi>E</mi>
<msup>
<mi>H</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
<mo>+</mo>
<mi>F</mi>
<mi>G</mi>
<mi>H</mi>
</mrow>
<mo>)</mo>
</mrow>
</mrow>
<mrow>
<mo>(</mo>
<mrow>
<msup>
<mi>G</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
<mo>+</mo>
<msup>
<mi>H</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
</mrow>
<mo>)</mo>
</mrow>
</mfrac>
</mrow>
<mo>×</mo>
<msup>
<mn>100</mn>
<mrow class="MJX-TeXAtom-ORD">
<mi>o</mi>
<mi>p</mi>
<mi>t</mi>
<mi>i</mi>
<mi>o</mi>
<mi>n</mi>
<mi>a</mi>
<mi>l</mi>
<mi>l</mi>
<mi>y</mi>
</mrow>
</msup>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle PLANC={\frac {-2\left(DG^{2}+EH^{2}+FGH\right)}{\left(G^{2}+H^{2}\right)}}\times 100^{optionally}}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/186085f6cb3168ad116c8e5ae391f7b670b40a34.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.671ex; width:53.17ex; height:6.843ex;" alt="{\displaystyle PLANC={\frac {-2\left(DG^{2}+EH^{2}+FGH\right)}{\left(G^{2}+H^{2}\right)}}\times 100^{optionally}}"></span>
</td>
<td style="vertical-align:middle; text-align:right;" width="20">(17)
</td></tr></tbody></table>

По уже известным выражениям рассчитываются D [(13)](#math_13), E [(14)](#math_14), F [(15)](#math_15), G [(5)](#math_5) и H [(6)](#math_6).

Рассмотрим алгоритм на примере рис. 4. Уже известно, что по [(5)](#math_5) G=-0.35, по [(6)](#math_6) H=-0.05, по [(13)](#math_13) D=0.025, по [(14)](#math_14) E=0.025, по [(15)](#math_15) F=0.03. Тогда горизонтальная кривизна для центральной ячейки, полученная по [(17)](#math_17) составит:

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle PROFC={\frac {-2\left(0.025\times \left(-0.35\right)^{2}+0.025\times \left(-0.05\right)^{2}+0.03\times \left(-0.35\right)\times \left(-0.05\right)\right)}{\left(-0.35\right)^{2}+\left(-0.05\right)^{2}}}=}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>P</mi><mi>R</mi><mi>O</mi><mi>F</mi><mi>C</mi><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><mo>−</mo><mn>2</mn><mrow><mo>(</mo><mrow><mn>0.025</mn><mo>×</mo><msup><mrow><mo>(</mo><mrow><mo>−</mo><mn>0.35</mn></mrow><mo>)</mo></mrow><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msup><mo>+</mo><mn>0.025</mn><mo>×</mo><msup><mrow><mo>(</mo><mrow><mo>−</mo><mn>0.05</mn></mrow><mo>)</mo></mrow><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msup><mo>+</mo><mn>0.03</mn><mo>×</mo><mrow><mo>(</mo><mrow><mo>−</mo><mn>0.35</mn></mrow><mo>)</mo></mrow><mo>×</mo><mrow><mo>(</mo><mrow><mo>−</mo><mn>0.05</mn></mrow><mo>)</mo></mrow></mrow><mo>)</mo></mrow></mrow><mrow><msup><mrow><mo>(</mo><mrow><mo>−</mo><mn>0.35</mn></mrow><mo>)</mo></mrow><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msup><mo>+</mo><msup><mrow><mo>(</mo><mrow><mo>−</mo><mn>0.05</mn></mrow><mo>)</mo></mrow><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msup></mrow></mfrac></mrow><mo>=</mo></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle PROFC={&#92;frac {-2&#92;left(0.025&#92;times &#92;left(-0.35&#92;right)^{2}+0.025&#92;times &#92;left(-0.05&#92;right)^{2}+0.03&#92;times &#92;left(-0.35&#92;right)&#92;times &#92;left(-0.05&#92;right)&#92;right)}{&#92;left(-0.35&#92;right)^{2}+&#92;left(-0.05&#92;right)^{2}}}=}</annotation></semantics></math></span><img src="/images/wiki/_math/ca8c0f0642ed43576ea8bb5bd7ae81b88f13c085.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -3.171ex; width:86.196ex; height:8.843ex;" alt="{\displaystyle PROFC={\frac {-2\left(0.025\times \left(-0.35\right)^{2}+0.025\times \left(-0.05\right)^{2}+0.03\times \left(-0.35\right)\times \left(-0.05\right)\right)}{\left(-0.35\right)^{2}+\left(-0.05\right)^{2}}}=}"></span>\
<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle ={\frac {-2\left(0.025\times 0.1225+0.025\times 0.0025+0.000525\right)}{0.1225+0.0025}}={\frac {-0.0073}{0.125}}=-0.0584}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><mo>−</mo><mn>2</mn><mrow><mo>(</mo><mrow><mn>0.025</mn><mo>×</mo><mn>0.1225</mn><mo>+</mo><mn>0.025</mn><mo>×</mo><mn>0.0025</mn><mo>+</mo><mn>0.000525</mn></mrow><mo>)</mo></mrow></mrow><mrow><mn>0.1225</mn><mo>+</mo><mn>0.0025</mn></mrow></mfrac></mrow><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><mo>−</mo><mn>0.0073</mn></mrow><mn>0.125</mn></mfrac></mrow><mo>=</mo><mo>−</mo><mn>0.0584</mn></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle ={&#92;frac {-2&#92;left(0.025&#92;times 0.1225+0.025&#92;times 0.0025+0.000525&#92;right)}{0.1225+0.0025}}={&#92;frac {-0.0073}{0.125}}=-0.0584}</annotation></semantics></math></span><img src="/images/wiki/_math/5fa48096f6a7c4ea9fab7bdd619260633e5f1a12.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.005ex; width:75.681ex; height:5.843ex;" alt="{\displaystyle ={\frac {-2\left(0.025\times 0.1225+0.025\times 0.0025+0.000525\right)}{0.1225+0.0025}}={\frac {-0.0073}{0.125}}=-0.0584}"></span>

#### <a id="Интерпретация_4"></a>Интерпретация

Профильная кривизна – вертикальная составляющая второй производной высоты, которая описывает меру изменения градиента. При интерпретации ее значений справедливы те же закономерности, что были перечислены выше для горизонтальной кривизн. Единицами измерения так же являются 1/м , которые для удобства умножаются на 100, т.е. вертикальная кривизна характеризует изменение уклона поверхности на 100 м вдоль его основного направления. Чем больше значения вертикальной кривизны, тем более выпуклая/ вогнутая поверхность в заданном направлении.

Следует отметить, что реализация алгоритма Zevenbergen-Thorne (1987) в SAGA предусматривает умножение на –2, потому выпуклые участки будут характеризоваться положительными значениями, а вогнутые – отрицательными, нулевые значения будут отвечать плоским в профиле поверхностям (рис. 12).

<div class="thumb tnone"><div class="thumbinner" style="width:402px;"><a href="/images/wiki/geomorphometric-parameters-theory/Geomorpho_theory_12.png" class="image"><img alt="" src="/images/wiki/geomorphometric-parameters-theory/Geomorpho_theory_12.png" decoding="async" width="400" height="117" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/geomorphometric-parameters-theory/Geomorpho_theory_12.png" class="internal" title="Увеличить"></a></div>Рис. 12 Профильная кривизна параллельна направлению максимального уклона, характеризует кривизну линии тока в вертикальной плоскости (Buckley 2010)</div></div></div>

Поскольку профильная кривизна является мерой изменения градиента, она может быть использована для характеристики скорости стока и процессов транспорта седиментов, т.е. так называемого второго механизма аккумуляции (рис. 13).

<div class="thumb tnone"><div class="thumbinner" style="width:302px;"><a href="/images/wiki/geomorphometric-parameters-theory/Geomorpho_theory_13.png" class="image"><img alt="" src="/images/wiki/geomorphometric-parameters-theory/Geomorpho_theory_13.png" decoding="async" width="300" height="387" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/geomorphometric-parameters-theory/Geomorpho_theory_13.png" class="internal" title="Увеличить"></a></div>Рис. 13 Второй механизм аккумуляции зависит от относительной скорости потока в профиле (Шарый 2006)</div></div></div>

На вогнутых участках скорость поверхностного и внутрипочвенного стока замедляется, а на выпуклых – ускоряется. Таким образом, при помощи вертикальной кривизн можно определять местоположение зон аккумуляции материала на вогнутых участках и зон его сноса – на выпуклых.

### <a id="Кривизна_(Curvature)"></a>Кривизна (Curvature)

#### <a id="Понятие_5"></a>Понятие

Для обобщения информации о кривизне поверхности в разных направлениях используется синтезирующий показатель, который в зависимости от метода расчета может быть выражен как средняя (mean), суммарная (total) или общая кривизна (general curvature). В данном случае речь пойдет про *общую кривизну как совокупную меру кривизны земной поверхности, которая идентифицирует ее выпуклые участки положительными значениями, а вогнутые – отрицательными независимо от направления.*

#### <a id="Расчет_по_Zevenbergen-Thorne_5"></a>Расчет по Zevenbergen-Thorne

По предложению [Moore et al. (1991)](http://www.srnr.arizona.edu/rnr/rnr419/publications/mooreetal1991.pdf) общая кривизна на основе алгоритма Zevenbergen-Thorne может быть рассчитана как:

<a id="math_18"></a>

<table width="100%" style="border-bottom:none; border-top:none; background-color:#;">
<tbody><tr>
<td style="vertical-align:middle; text-align:left; padding-left:<strong class=" width="80"><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle CURV=-2\left(E+D\right)\times 100^{optionally}}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<mi>C</mi>
<mi>U</mi>
<mi>R</mi>
<mi>V</mi>
<mo>=</mo>
<mo>−</mo>
<mn>2</mn>
<mrow>
<mo>(</mo>
<mrow>
<mi>E</mi>
<mo>+</mo>
<mi>D</mi>
</mrow>
<mo>)</mo>
</mrow>
<mo>×</mo>
<msup>
<mn>100</mn>
<mrow class="MJX-TeXAtom-ORD">
<mi>o</mi>
<mi>p</mi>
<mi>t</mi>
<mi>i</mi>
<mi>o</mi>
<mi>n</mi>
<mi>a</mi>
<mi>l</mi>
<mi>l</mi>
<mi>y</mi>
</mrow>
</msup>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle CURV=-2\left(E+D\right)\times 100^{optionally}}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/fe60a9de484f03d2315e2d15a257527e81e1bfae.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.838ex; width:35.702ex; height:3.176ex;" alt="{\displaystyle CURV=-2\left(E+D\right)\times 100^{optionally}}"></span>
</td>
<td style="vertical-align:middle; text-align:right;" width="20">(18)
</td></tr></tbody></table>

где D и E рассчитываются по [(13)](#math_13) и [(14)](#math_14) соответственно.

Рассмотрим алгоритм на примере рис. 4. Уже известно, что по [(13)](#math_13) D=0.025, по [(14)](#math_14) E=0.025. Тогда общая кривизна для центральной ячейки, полученная по [(18)](#math_18) составит:

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle CURV=-2\left(0.025+0.025)\right)=-0.1}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>C</mi><mi>U</mi><mi>R</mi><mi>V</mi><mo>=</mo><mo>−</mo><mn>2</mn><mrow><mo>(</mo><mrow><mn>0.025</mn><mo>+</mo><mn>0.025</mn><mo stretchy="false">)</mo></mrow><mo>)</mo></mrow><mo>=</mo><mo>−</mo><mn>0.1</mn></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle CURV=-2&#92;left(0.025+0.025)&#92;right)=-0.1}</annotation></semantics></math></span><img src="/images/wiki/_math/7b8fa2df7bd9a39449ea88e5cd321f27da3df99c.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.838ex; width:37.582ex; height:2.843ex;" alt="{\displaystyle CURV=-2\left(0.025+0.025)\right)=-0.1}"></span>

#### <a id="Интерпретация_5"></a>Интерпретация

Для анализа количественных значений кривизны актуальными остаются все закономерности, определенные ранее для горизонтальной и вертикальной составляющих. Диапазон возможных значений для всех трех кривизн будет колебаться от -0.5 до +0.5 для территорий с равнинным рельефом и от -4 до +4 для горных районов.

Практическое удобство общей кривизны состоит в том, что она в равной мере характеризует оба механизма аккумуляции. Уклон поверхности характеризует относительную интенсивность сноса материала, а экспозиция – его направление. Таким образом, вертикальная кривизна определяет закономерности эрозии и аккумуляции, а горизонтальная – пространственную неоднородность стока. Одновременный учет их обеих помогает лучше понять закономерности перераспределения материала по поверхности в жидкой или твердой форме. Простейшим обобщением этих закономерностей является классификация форм рельефа Ф. Трёха (Troeh 1964), основанная на знаках вертикальной и горизонтальной кривизн (рис. 14).

<div class="thumb tnone"><div class="thumbinner" style="width:302px;"><a href="/images/wiki/geomorphometric-parameters-theory/Geomorpho_theory_14.png" class="image"><img alt="" src="/images/wiki/geomorphometric-parameters-theory/Geomorpho_theory_14.png" decoding="async" width="300" height="300" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/geomorphometric-parameters-theory/Geomorpho_theory_14.png" class="internal" title="Увеличить"></a></div>Рис. 14 Типы форм рельефа классификации Трёха (Troeh 1964, Шарый 2006)</div></div></div>

Зоны относительной аккумуляции в ней отвечают одновременному действию двух механизмов аккумуляции, а зоны относительного сноса – одновременному действию этих механизмов в противоположном направлении, т.е. как рассеивающих потоки.

## <a id="Использованные_материалы"></a>Использованные материалы

1. *Гродзинский М.Д.* Ландшафтная экология: Учебник. – Киев, 2013 (укр.)
2. *Жучкова В.К., Раковская Э.М.* Методы комплексных физико-географических исследований: Учеб. пособие для студентов вузов. – Москва, 2004. - 368 с.
3. *Миллер Г.П.* Полевая ландшафтная съемка горных территорий. - Киев, 1996 (укр.)
4. *Шарый П.А.* [Геоморфометрия в науках о земле и экологии, обзор методов и приложений](http://www.ssc.smr.ru/media/journals/izvestia/2006/2006_2_458_473.pdf) // Известия Самарского научного центра РАН. 2006, 8(2) – с. 458-473
5. *Buckley A.* [Understanding curvature rasters](http://blogs.esri.com/esri/arcgis/2010/10/27/understanding-curvature-rasters/)/ ArcGIS Resources, 2010
6. *Cadell W.* [Report on the generation and analysis of DEMs for spatial modeling](http://www.macaulay.ac.uk/LADSS/documents/DEMs-for-spatial-modelling.pdf). – The James Hutton Institute (formerly The Macaulay Land Use Research Institute), 2002. – 28 р.
7. *de Smith M., Goodchild M., Longley P.* [Geospatial Analysis – A comprehensive guide to principles, techniques and software tools](http://www.spatialanalysisonline.com/HTML/index.html) \[A free web-based GIS resource\] / 4th Edition, 2013
8. *Geomorphometry*: Concepts, Software, Applications. Developments in Soil Science, vol. 33. / Hengl T., Reuter H.I. (Eds.) – Elsevier, 2008 – 772 p.
9. *Jenness J.* [DEM Surface Tools for ArcGIS](http://www.jennessent.com/downloads/DEM%20Surface%20Tools%20for%20ArcGIS.pdf). – Flagstaff, AZ: Jenness Enterprises, 2013
10. *Li Z., Zhu Q., Gold C.* Digital Terrain Modeling: Principles and Methodology. – CRC Press, 2004. – 323 p.
11. *Moore I.D., Grayson R.B., Ladson A.R.* [Digital terrain modelling: A review of hydrological, geomorphological, and biological applications](http://www.srnr.arizona.edu/rnr/rnr419/publications/mooreetal1991.pdf)// Hydrological Processes. 1991, 5(1) – p. 3-30
12. *Terrain Analysis*: Principles and Applications / Wilson J.P., Gallant J.C. (Eds.). – Wiley, 2000 – 479 p.
13. *Shary P.A., Sharaya L. S., Mitusov A.V.* [Fundamental quantitative methods of land surface analysis](ftp://ftp.ecn.purdue.edu/jshan/curvature/Shary_Fundamental_quantative_2002.pdf) // Geoderma. 2002, 107(1-2) – р.1-32
14. *Zevenbergen L.W., Thorne C.R.* [Quantitive analysis of land surface topography](http://solim.geography.wisc.edu/axing/teaching/geog579/lectures/references/ZevenbergenAndThorne_DigitalTerrain_EarthSurfaceProcesses1987.pdf)// Earth Surface Processes and Landforms. 1987, 12(1) – pp. 47–56
