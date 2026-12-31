---
title: 'Конвертация данных Landsat TM/ETM+ в значения температуры - Теория'
ann: 'Техническое описание процесса пересчета данных 6 канала Landsat 4,5,7) в температуру.'
created: 2005-02-16
authors:
  - name: 'Анна Костикова'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=31'
forumThread: 264
---

Для конвертации данных TM используется канал номер 6, для конвертации данных ETM+ используются каналы 61 и 62.

Конвертация данных полученных со спутников Landsat 4, 5 и 7 в значения температур земной поверхности осуществляется в два этапа:

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Пересчет значения DN в значения излучения приходящего на сенсор](#Пересчет_значения_DN_в_значения_излучения_приходящего_на_сенсор)
- [2 Пересчет значений излучения на сенсоре в значения температуры](#Пересчет_значений_излучения_на_сенсоре_в_значения_температуры)
- [3 Важные замечания, о которых нужно помнить](#Важные_замечания,_о_которых_нужно_помнить)
- [4 Ссылки по теме](#Ссылки_по_теме)

### <a id="Пересчет_значения_DN_в_значения_излучения_приходящего_на_сенсор"></a>Пересчет значения DN в значения излучения приходящего на сенсор

Пересчет осуществляется по формуле:

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle L_{\lambda }={\frac {L_{max\lambda }-L_{min\lambda }}{Q_{calmax}-Q_{calmin}}}\cdot \left(Q_{cal}-Q_{calmin}\right)+L_{min\lambda }}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>L</mi><mrow class="MJX-TeXAtom-ORD"><mi>λ</mi></mrow></msub><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><msub><mi>L</mi><mrow class="MJX-TeXAtom-ORD"><mi>m</mi><mi>a</mi><mi>x</mi><mi>λ</mi></mrow></msub><mo>−</mo><msub><mi>L</mi><mrow class="MJX-TeXAtom-ORD"><mi>m</mi><mi>i</mi><mi>n</mi><mi>λ</mi></mrow></msub></mrow><mrow><msub><mi>Q</mi><mrow class="MJX-TeXAtom-ORD"><mi>c</mi><mi>a</mi><mi>l</mi><mi>m</mi><mi>a</mi><mi>x</mi></mrow></msub><mo>−</mo><msub><mi>Q</mi><mrow class="MJX-TeXAtom-ORD"><mi>c</mi><mi>a</mi><mi>l</mi><mi>m</mi><mi>i</mi><mi>n</mi></mrow></msub></mrow></mfrac></mrow><mo>⋅</mo><mrow><mo>(</mo><mrow><msub><mi>Q</mi><mrow class="MJX-TeXAtom-ORD"><mi>c</mi><mi>a</mi><mi>l</mi></mrow></msub><mo>−</mo><msub><mi>Q</mi><mrow class="MJX-TeXAtom-ORD"><mi>c</mi><mi>a</mi><mi>l</mi><mi>m</mi><mi>i</mi><mi>n</mi></mrow></msub></mrow><mo>)</mo></mrow><mo>+</mo><msub><mi>L</mi><mrow class="MJX-TeXAtom-ORD"><mi>m</mi><mi>i</mi><mi>n</mi><mi>λ</mi></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle L&#95;{&#92;lambda }={&#92;frac {L&#95;{max&#92;lambda }-L&#95;{min&#92;lambda }}{Q&#95;{calmax}-Q&#95;{calmin}}}&#92;cdot &#92;left(Q&#95;{cal}-Q&#95;{calmin}&#92;right)+L&#95;{min&#92;lambda }}</annotation></semantics></math></span><img src="/images/wiki/_math/a3e6d0f38f7ead4872688c13488a7ef38ca4acef.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.338ex; width:50.302ex; height:5.676ex;" alt="{\displaystyle L_{\lambda }={\frac {L_{max\lambda }-L_{min\lambda }}{Q_{calmax}-Q_{calmin}}}\cdot \left(Q_{cal}-Q_{calmin}\right)+L_{min\lambda }}"></span>

Подробнее о конвертации данных TM, ETM+ в показатели излучения на сенсоре см. [здесь](/qa/dn2radiance/). Подробнее о том, какие значения могут принимать параметры <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle Q_{calmax}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>Q</mi><mrow class="MJX-TeXAtom-ORD"><mi>c</mi><mi>a</mi><mi>l</mi><mi>m</mi><mi>a</mi><mi>x</mi></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle Q&#95;{calmax}}</annotation></semantics></math></span><img src="/images/wiki/_math/8ce46e4478243cf5d84b61afca61aa5561d69382.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:7.395ex; height:2.509ex;" alt="{\displaystyle Q_{calmax}}"></span>, <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle Q_{calmin}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>Q</mi><mrow class="MJX-TeXAtom-ORD"><mi>c</mi><mi>a</mi><mi>l</mi><mi>m</mi><mi>i</mi><mi>n</mi></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle Q&#95;{calmin}}</annotation></semantics></math></span><img src="/images/wiki/_math/218fb139f56cba27c5ef0cfdea6870e9a549053c.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:7.139ex; height:2.509ex;" alt="{\displaystyle Q_{calmin}}"></span> см. [практическую часть](/qa/dn2temperature-sa/).

Таблица 1. Параметры пересчета данных 6-ого канала в излучение, приходящее на сенсор (at-sensor radiance) \[watts/(meter squared \* ster \* μm)\] для сенсора ETM+

<table class="wikitable">
<tbody><tr>
<th colspan="2">Low Gain
</th>
<th colspan="2">High Gain
</th></tr>
<tr>
<th><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle L_{min\lambda }}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<msub>
<mi>L</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>m</mi>
<mi>i</mi>
<mi>n</mi>
<mi>λ</mi>
</mrow>
</msub>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle L_{min\lambda }}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/a91a7b9387ef7472bc14ff003d558a4a9db20053.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:5.77ex; height:2.509ex;" alt="{\displaystyle L_{min\lambda }}"></span>
</th>
<th><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle L_{max\lambda }}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<msub>
<mi>L</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>m</mi>
<mi>a</mi>
<mi>x</mi>
<mi>λ</mi>
</mrow>
</msub>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle L_{max\lambda }}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/d8934834e5e1964388d3f47b407a8b90898a86a0.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:6.026ex; height:2.509ex;" alt="{\displaystyle L_{max\lambda }}"></span>
</th>
<th><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle L_{min\lambda }}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<msub>
<mi>L</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>m</mi>
<mi>i</mi>
<mi>n</mi>
<mi>λ</mi>
</mrow>
</msub>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle L_{min\lambda }}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/a91a7b9387ef7472bc14ff003d558a4a9db20053.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:5.77ex; height:2.509ex;" alt="{\displaystyle L_{min\lambda }}"></span>
</th>
<th><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle L_{max\lambda }}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<msub>
<mi>L</mi>
<mrow class="MJX-TeXAtom-ORD">
<mi>m</mi>
<mi>a</mi>
<mi>x</mi>
<mi>λ</mi>
</mrow>
</msub>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle L_{max\lambda }}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/d8934834e5e1964388d3f47b407a8b90898a86a0.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:6.026ex; height:2.509ex;" alt="{\displaystyle L_{max\lambda }}"></span>
</th></tr>
<tr>
<td>0.0
</td>
<td>17.04
</td>
<td>3.2
</td>
<td>12.65
</td></tr></tbody></table>

Обратите внимание, что в отличие от других каналов значения LMINλ и LMAXλ 6-ого канала остаются неизменными для снимков полученных после 1 Июля 2000.

Таблица 2. Параметры пересчета данных 6-ого канала в излучение, приходящее на сенсор (at-sensor radiance) \[watts/(meter squared \* ster \* μm)\] для сенсора TM, различий в Low Gain и High Gain нет, 6 канал только один.

| <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle L_{min\lambda }}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>L</mi><mrow class="MJX-TeXAtom-ORD"><mi>m</mi><mi>i</mi><mi>n</mi><mi>λ</mi></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle L&#95;{min&#92;lambda }}</annotation></semantics></math></span><img src="/images/wiki/_math/a91a7b9387ef7472bc14ff003d558a4a9db20053.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:5.77ex; height:2.509ex;" alt="{\displaystyle L_{min\lambda }}"></span> | <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle L_{max\lambda }}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>L</mi><mrow class="MJX-TeXAtom-ORD"><mi>m</mi><mi>a</mi><mi>x</mi><mi>λ</mi></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle L&#95;{max&#92;lambda }}</annotation></semantics></math></span><img src="/images/wiki/_math/d8934834e5e1964388d3f47b407a8b90898a86a0.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:6.026ex; height:2.509ex;" alt="{\displaystyle L_{max\lambda }}"></span> |
| --- | --- |
| 1.2378 | 15.303 |

Обратите внимание, что в отличие от других каналов значения <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle L_{min\lambda }}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>L</mi><mrow class="MJX-TeXAtom-ORD"><mi>m</mi><mi>i</mi><mi>n</mi><mi>λ</mi></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle L&#95;{min&#92;lambda }}</annotation></semantics></math></span><img src="/images/wiki/_math/a91a7b9387ef7472bc14ff003d558a4a9db20053.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:5.77ex; height:2.509ex;" alt="{\displaystyle L_{min\lambda }}"></span> и <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle L_{max\lambda }}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>L</mi><mrow class="MJX-TeXAtom-ORD"><mi>m</mi><mi>a</mi><mi>x</mi><mi>λ</mi></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle L&#95;{max&#92;lambda }}</annotation></semantics></math></span><img src="/images/wiki/_math/d8934834e5e1964388d3f47b407a8b90898a86a0.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:6.026ex; height:2.509ex;" alt="{\displaystyle L_{max\lambda }}"></span> 6-ого канала остаются неизменными для снимков полученных после 5 мая 2003.

Для данных TM (Landsat 4, 5) <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle Q_{calmin}=0}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>Q</mi><mrow class="MJX-TeXAtom-ORD"><mi>c</mi><mi>a</mi><mi>l</mi><mi>m</mi><mi>i</mi><mi>n</mi></mrow></msub><mo>=</mo><mn>0</mn></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle Q&#95;{calmin}=0}</annotation></semantics></math></span><img src="/images/wiki/_math/fbbd721e4bbc5fc10f0b3e7171e6aed98843f46c.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:11.4ex; height:2.509ex;" alt="{\displaystyle Q_{calmin}=0}"></span> и формула пересчета соответственно:

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle L_{\lambda }={\frac {L_{max\lambda }-L_{min\lambda }}{Q_{calmax}}}\cdot Q_{cal}+L_{min\lambda }}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>L</mi><mrow class="MJX-TeXAtom-ORD"><mi>λ</mi></mrow></msub><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><msub><mi>L</mi><mrow class="MJX-TeXAtom-ORD"><mi>m</mi><mi>a</mi><mi>x</mi><mi>λ</mi></mrow></msub><mo>−</mo><msub><mi>L</mi><mrow class="MJX-TeXAtom-ORD"><mi>m</mi><mi>i</mi><mi>n</mi><mi>λ</mi></mrow></msub></mrow><msub><mi>Q</mi><mrow class="MJX-TeXAtom-ORD"><mi>c</mi><mi>a</mi><mi>l</mi><mi>m</mi><mi>a</mi><mi>x</mi></mrow></msub></mfrac></mrow><mo>⋅</mo><msub><mi>Q</mi><mrow class="MJX-TeXAtom-ORD"><mi>c</mi><mi>a</mi><mi>l</mi></mrow></msub><mo>+</mo><msub><mi>L</mi><mrow class="MJX-TeXAtom-ORD"><mi>m</mi><mi>i</mi><mi>n</mi><mi>λ</mi></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle L&#95;{&#92;lambda }={&#92;frac {L&#95;{max&#92;lambda }-L&#95;{min&#92;lambda }}{Q&#95;{calmax}}}&#92;cdot Q&#95;{cal}+L&#95;{min&#92;lambda }}</annotation></semantics></math></span><img src="/images/wiki/_math/310a2f509ab107a8e4021aaad3d6d623f1a5c0e3.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.338ex; width:35.776ex; height:5.676ex;" alt="{\displaystyle L_{\lambda }={\frac {L_{max\lambda }-L_{min\lambda }}{Q_{calmax}}}\cdot Q_{cal}+L_{min\lambda }}"></span>

### <a id="Пересчет_значений_излучения_на_сенсоре_в_значения_температуры"></a>Пересчет значений излучения на сенсоре в значения температуры

Пересчет осуществляется по формуле:

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle T={\frac {K_{2}}{\ln \left({\frac {K_{1}}{L_{\lambda }}}+1\right)}}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>T</mi><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><msub><mi>K</mi><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msub><mrow><mi>ln</mi><mo>⁡</mo><mrow><mo>(</mo><mrow><mrow class="MJX-TeXAtom-ORD"><mfrac><msub><mi>K</mi><mrow class="MJX-TeXAtom-ORD"><mn>1</mn></mrow></msub><msub><mi>L</mi><mrow class="MJX-TeXAtom-ORD"><mi>λ</mi></mrow></msub></mfrac></mrow><mo>+</mo><mn>1</mn></mrow><mo>)</mo></mrow></mrow></mfrac></mrow></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle T={&#92;frac {K&#95;{2}}{&#92;ln &#92;left({&#92;frac {K&#95;{1}}{L&#95;{&#92;lambda }}}+1&#92;right)}}}</annotation></semantics></math></span><img src="/images/wiki/_math/89f186b920fca37af27c73cda1d2fd1510d99e40.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -4.505ex; width:17.351ex; height:7.843ex;" alt="{\displaystyle T={\frac {K_{2}}{\ln \left({\frac {K_{1}}{L_{\lambda }}}+1\right)}}}"></span>

где, *T* — абсолютная температура в Кельвинах

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle K_{1}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>K</mi><mrow class="MJX-TeXAtom-ORD"><mn>1</mn></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle K&#95;{1}}</annotation></semantics></math></span><img src="/images/wiki/_math/8520077dbcf03c2aabefd98d41a2269ed41a54fa.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:3.027ex; height:2.509ex;" alt="{\displaystyle K_{1}}"></span> — калибровочная константа 1

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle K_{2}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>K</mi><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle K&#95;{2}}</annotation></semantics></math></span><img src="/images/wiki/_math/57e1b324cf5b68f2729a8634ff76e396b634b75d.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:3.027ex; height:2.509ex;" alt="{\displaystyle K_{2}}"></span> — калибровочная константа 2

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle L_{\lambda }}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>L</mi><mrow class="MJX-TeXAtom-ORD"><mi>λ</mi></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle L&#95;{&#92;lambda }}</annotation></semantics></math></span><img src="/images/wiki/_math/baa209659a0691ab6442b0deb7da8798f1c63ebd.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:2.773ex; height:2.509ex;" alt="{\displaystyle L_{\lambda }}"></span> — излучение на сенсоре, полученное на этапе 1 \[watts/(meter squared \* ster \* m)\]

\[Источник: 1, стр.120\]

Константы 1 и 2 получаются из следующей таблицы:

| Камера/Единицы измерения | \[watts/(meter squared \* ster \* m)\] | Кельвин |
| --- | --- | --- |
| Константа | 1 | 2 |
| TM 4 | 671.62 | 1284.30 |
| TM 5 | 607.76 | 1260.56 |
| ETM + | 666.09 | 1282.71 |

*(Источники: 1. ETM+ - [Landsat Science Data Users Handbook](http://landsathandbook.gsfc.nasa.gov/pdfs/Landsat7_Handbook.pdf), 2. TM - [Revised Landsat-5 TM Radiometric Calibration Procedures and Postcalibration Dynamic Ranges](http://landsat.usgs.gov/documents/L5_TM_Cal_2003.pdf))*

### <a id="Важные_замечания,_о_которых_нужно_помнить"></a>Важные замечания, о которых нужно помнить

1. Данные будут конвертированы в значения абсолютных температур, выраженных в градусах Кельвина
2. Чувствительность данных (разница температур, которая может быть зафиксирована)
   - 0,5 К - для low gain режима
   - 0,48 K - для high gain режима
3. Для данных полученных с сенсора ETM+ до 20 декабря 2000 (LPGS) (до 30 октября 2000 для IAS и до 1 октября 2000 для NLAPS) существует погрешность, связанная с неправильной калибровкой 6 канала, поэтому все значения примерно на 3 градуса Кельвина выше реальных. Для того, чтобы компенсировать эту погрешность, необходимо вычесть из полученного на 1 этапе значения излучения, приходящего на сенсор, величину равную 0.31 \[watts/(meter squared \* ster \* μm)\]. Это условие обязательно для данных уровня обработки Level 1R и Level 1G.

### <a id="Ссылки_по_теме"></a>Ссылки по теме

- [Дистанционное геотермическое картографирование](/qa/thermal/)
- [Конвертация данных TM, ETM+ в показатели излучения на сенсоре](/qa/dn2radiance/)
- [Landsat Science Data Users Handbook. Data Products](http://ltpwww.gsfc.nasa.gov/IAS/handbook/handbook_htmls/chapter11/chapter11.html)
