---
title: 'Конвертация данных TM, ETM+ в показатели излучения на сенсоре'
ann: 'Описание одной из базовых операций подготовки исходного изображения для последующего анализа совместно с данными другого типа (полученных другим прибором).'
created: 2004-10-07
authors:
  - name: 'Анна Костикова'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=31'
forumThread: 185
---

Данные дистанционного зондирования полученные со спутников серии Landsat получаемые конечными пользователями (а ими является большинство из нас) проходят определенную обработку, включающую радиометрическую коррекцию и масштабирование полученных значений на шкалу возможных значений яркости элемента изображения. Эти данные зависят от радиометрического разрешения матрицы (количества уровней яркости) и представляют собой, таким образом, значения пропорциональные количеству приходящей радиации (т.н. DN - digital numbers). DN - те значения, которые мы имеем исходно, получив снимок. Чем больше радиометрическое разрешение матрицы, тем больше диапазон значений, который может принимать преобразованный из излучения сигнал, для камеры MSS этот диапазон - 0..63 (2<sup>6</sup>, 64 возможных значения), для TM (ETM+) - 0.255 (2<sup>8</sup>, 256 возможных значений), что говорит о ее более высоком радиометрическом разрешении.

Значения DN безразмерны и пропорциональны количеству восходящего излучения и излучения попадающего на сенсор (в литературе также можно встретиться следующие синонимы upwelling radiance at-sensor, at-sensor radiance, spectral radiance), которое измеряется в следующих единицах:

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle {\frac {W}{m^{2}\cdot ster\cdot \mu m}}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mrow class="MJX-TeXAtom-ORD"><mfrac><mi>W</mi><mrow><msup><mi>m</mi><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msup><mo>⋅</mo><mi>s</mi><mi>t</mi><mi>e</mi><mi>r</mi><mo>⋅</mo><mi>μ</mi><mi>m</mi></mrow></mfrac></mrow></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle {&#92;frac {W}{m^{2}&#92;cdot ster&#92;cdot &#92;mu m}}}</annotation></semantics></math></span><img src="/images/wiki/_math/a9037f4af2931993c040ca251969a689216f855b.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.505ex; width:14.793ex; height:5.843ex;" alt="{\displaystyle {\frac {W}{m^{2}\cdot ster\cdot \mu m}}}"></span>

то есть: поток энергии (ватт) на квадратный метр земной поверхности на один стерадиан (трехмерный угол от точки на поверхности Земли к сенсору) на единицу измеряемой длины волны.

Перед тем как запустить прибор в космос на земле определяется соотношение между DN и измеряемым потоком энергии. Этот процесс носит название калибровки сенсора.

В большинстве операций по обработке данных дистанционного зондирования (например при классификации изображения) использовать истинные значения излучения не обязательно, вполне достаточно значений масштабированных значений DN. Однако, когда в операции используются одновременно данные из нескольких разных источников (полученные с помощью разных камер, TM-ETM+, MSS-TM и т.д.), например для анализа изменений (change detection), следует понимать, что разные камеры калибруются по разному и свести эти данные полученные с них к единому знаменателю. Это достигается засчет перевода данных из DN в реальные значения приходящего излучения с помощью специальных формул.

Основная формула, используемая для пересчета:

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle L_{\lambda }={\frac {L_{max\lambda }-L_{min\lambda }}{Q_{calmax}-Q_{calmin}}}\cdot \left(Q_{cal}-Q_{calmin}\right)+L_{min\lambda }}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>L</mi><mrow class="MJX-TeXAtom-ORD"><mi>λ</mi></mrow></msub><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><msub><mi>L</mi><mrow class="MJX-TeXAtom-ORD"><mi>m</mi><mi>a</mi><mi>x</mi><mi>λ</mi></mrow></msub><mo>−</mo><msub><mi>L</mi><mrow class="MJX-TeXAtom-ORD"><mi>m</mi><mi>i</mi><mi>n</mi><mi>λ</mi></mrow></msub></mrow><mrow><msub><mi>Q</mi><mrow class="MJX-TeXAtom-ORD"><mi>c</mi><mi>a</mi><mi>l</mi><mi>m</mi><mi>a</mi><mi>x</mi></mrow></msub><mo>−</mo><msub><mi>Q</mi><mrow class="MJX-TeXAtom-ORD"><mi>c</mi><mi>a</mi><mi>l</mi><mi>m</mi><mi>i</mi><mi>n</mi></mrow></msub></mrow></mfrac></mrow><mo>⋅</mo><mrow><mo>(</mo><mrow><msub><mi>Q</mi><mrow class="MJX-TeXAtom-ORD"><mi>c</mi><mi>a</mi><mi>l</mi></mrow></msub><mo>−</mo><msub><mi>Q</mi><mrow class="MJX-TeXAtom-ORD"><mi>c</mi><mi>a</mi><mi>l</mi><mi>m</mi><mi>i</mi><mi>n</mi></mrow></msub></mrow><mo>)</mo></mrow><mo>+</mo><msub><mi>L</mi><mrow class="MJX-TeXAtom-ORD"><mi>m</mi><mi>i</mi><mi>n</mi><mi>λ</mi></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle L&#95;{&#92;lambda }={&#92;frac {L&#95;{max&#92;lambda }-L&#95;{min&#92;lambda }}{Q&#95;{calmax}-Q&#95;{calmin}}}&#92;cdot &#92;left(Q&#95;{cal}-Q&#95;{calmin}&#92;right)+L&#95;{min&#92;lambda }}</annotation></semantics></math></span><img src="/images/wiki/_math/a3e6d0f38f7ead4872688c13488a7ef38ca4acef.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.338ex; width:50.302ex; height:5.676ex;" alt="{\displaystyle L_{\lambda }={\frac {L_{max\lambda }-L_{min\lambda }}{Q_{calmax}-Q_{calmin}}}\cdot \left(Q_{cal}-Q_{calmin}\right)+L_{min\lambda }}"></span>

где, <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle L_{\lambda }}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>L</mi><mrow class="MJX-TeXAtom-ORD"><mi>λ</mi></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle L&#95;{&#92;lambda }}</annotation></semantics></math></span><img src="/images/wiki/_math/baa209659a0691ab6442b0deb7da8798f1c63ebd.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:2.773ex; height:2.509ex;" alt="{\displaystyle L_{\lambda }}"></span> — количество приходящего излучения <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle L_{min}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>L</mi><mrow class="MJX-TeXAtom-ORD"><mi>m</mi><mi>i</mi><mi>n</mi></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle L&#95;{min}}</annotation></semantics></math></span><img src="/images/wiki/_math/c4643bf0c69bc1581285339d57ee671cdb0ad3fb.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:4.812ex; height:2.509ex;" alt="{\displaystyle L_{min}}"></span> — количество приходящего излучения которое после масштабирования становится Qmin <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle L_{max}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>L</mi><mrow class="MJX-TeXAtom-ORD"><mi>m</mi><mi>a</mi><mi>x</mi></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle L&#95;{max}}</annotation></semantics></math></span><img src="/images/wiki/_math/437e7081680c98f2446203950c28984125d0718e.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:5.068ex; height:2.509ex;" alt="{\displaystyle L_{max}}"></span> — количество приходящего излучения которое после масштабирования становится Qmax <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle Q_{calmin}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>Q</mi><mrow class="MJX-TeXAtom-ORD"><mi>c</mi><mi>a</mi><mi>l</mi><mi>m</mi><mi>i</mi><mi>n</mi></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle Q&#95;{calmin}}</annotation></semantics></math></span><img src="/images/wiki/_math/218fb139f56cba27c5ef0cfdea6870e9a549053c.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:7.139ex; height:2.509ex;" alt="{\displaystyle Q_{calmin}}"></span> — минимальное калиброванное значение DN (0 или 1) <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle Q_{calmax}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>Q</mi><mrow class="MJX-TeXAtom-ORD"><mi>c</mi><mi>a</mi><mi>l</mi><mi>m</mi><mi>a</mi><mi>x</mi></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle Q&#95;{calmax}}</annotation></semantics></math></span><img src="/images/wiki/_math/8ce46e4478243cf5d84b61afca61aa5561d69382.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:7.395ex; height:2.509ex;" alt="{\displaystyle Q_{calmax}}"></span> — максимальное калиброванное значение DN (255) <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle Q_{cal}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>Q</mi><mrow class="MJX-TeXAtom-ORD"><mi>c</mi><mi>a</mi><mi>l</mi></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle Q&#95;{cal}}</annotation></semantics></math></span><img src="/images/wiki/_math/89495c82dafd0200c135cf44e7564083735c936e.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:4.142ex; height:2.509ex;" alt="{\displaystyle Q_{cal}}"></span> — калиброванное значение (DN)

Параметры которые нужно подставить в уравнение обычно распространяются с самими данными Landsat, если источник ваших данных — архив GLCF, то искать эти параметры следует в файле с расширением `met`, фрагмент файла с выделенными параметрами приведен ниже ([загрузить пример файла](/other/p111r026_7x20010904.zip)).

[![Dn2radiance-01.gif](/images/wiki/dn2radiance/Dn2radiance-01.gif)](/images/wiki/dn2radiance/Dn2radiance-01.gif)

[![Dn2radiance-02.gif](/images/wiki/dn2radiance/Dn2radiance-02.gif)](/images/wiki/dn2radiance/Dn2radiance-02.gif)

Если в поставке ваших данных файла с параметрами нет, то их можно найти на официальной странице [программы Landsat](http://landsat.usgs.gov/). На этой странице хранятся файлы CPF (calibration parameter file) в которых содержится много информации о настройках параметров калибровки сенсора, в том числе параметров которые используются прибором для перевода количества приходящего излучения в DN (Lmin,Lmax,Qmin,Qmax). Этими же можем воспользоваться этими значениями для обратного перехода из DN в количество приходящего излучения.

Файлы калибровки для Landsat-7\\ETM+ (начиная с 2-ой четверти 1999 г.) [\>\>\>](http://landsat.usgs.gov/technical_details/calibration_files/cpfs.php)

Файлы калибровки для Landsat-5\\MSS (начиная с Марта, 2002 г.) [\>\>\>](http://landsat.usgs.gov/technical_details/calibration_files/cpfs.php?sat=5)

[![Dn2radiance-03.gif](/images/wiki/dn2radiance/Dn2radiance-03.gif)](/images/wiki/dn2radiance/Dn2radiance-03.gif)

Приборы TM, ETM+ периодически перенастраиваются, поэтому определенному периоду времени соответствует свой набор параметров и, соответственно, свой фай CPF. После того, как вы определите дату съемки своего изображения, нужно выбрать соответствующий файл CPF и найти в нем нужные параметры.

<i>\*Настройки получаемые вместе с данными через GLCF (met-файлы), как правило, совпадают с официальными данными.</i>

### <a id="Определение_режима_съемки_(gain)"></a>Определение режима съемки (gain)

Если вы используете параметры из файла CPF, то перед вами встанет вопрос, какие параметры использовать, для режима Low Gain или High Gain (подробнее о режимах съемки). Определить в каком режиме была произведена съемка можно используя метаданные поставляемые вместе со съемкой, в метафайле GLCF этот пункт выглядит вот так:

[![Dn2radiance-04.gif](/images/wiki/dn2radiance/Dn2radiance-04.gif)](/images/wiki/dn2radiance/Dn2radiance-04.gif)

### <a id="Применение_полученных_параметров"></a>Применение полученных параметров

Получив параметры и используя приведенную выше формулу можно достаточно легко пересчитать имеющиеся данные Landsat, расчет производится для каждого канала отдельно.

При пересчете следует учитывать следующие особенности:

- Если система обработки Landsat - NLAPS (USGS, Eros Data Center) то значение <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle Q_{min}=0}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>Q</mi><mrow class="MJX-TeXAtom-ORD"><mi>m</mi><mi>i</mi><mi>n</mi></mrow></msub><mo>=</mo><mn>0</mn></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle Q&#95;{min}=0}</annotation></semantics></math></span><img src="/images/wiki/_math/85b9ed788f0deb48117acdef629b6c05157522b7.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:9.328ex; height:2.509ex;" alt="{\displaystyle Q_{min}=0}"></span>, если ECS, то <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle Q_{calmin}=1}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>Q</mi><mrow class="MJX-TeXAtom-ORD"><mi>c</mi><mi>a</mi><mi>l</mi><mi>m</mi><mi>i</mi><mi>n</mi></mrow></msub><mo>=</mo><mn>1</mn></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle Q&#95;{calmin}=1}</annotation></semantics></math></span><img src="/images/wiki/_math/eae215ef61d218dcbfc2845432f780621475e806.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:11.4ex; height:2.509ex;" alt="{\displaystyle Q_{calmin}=1}"></span>. Определить систему обработки NLAPS можно по наличию файла \*.h1 в поставке данных, в этом же файле хранятся параметры пересчета;
- Для данных TM (Landsat5) <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle Q_{calmin}=0}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>Q</mi><mrow class="MJX-TeXAtom-ORD"><mi>c</mi><mi>a</mi><mi>l</mi><mi>m</mi><mi>i</mi><mi>n</mi></mrow></msub><mo>=</mo><mn>0</mn></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle Q&#95;{calmin}=0}</annotation></semantics></math></span><img src="/images/wiki/_math/fbbd721e4bbc5fc10f0b3e7171e6aed98843f46c.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:11.4ex; height:2.509ex;" alt="{\displaystyle Q_{calmin}=0}"></span>; Соответственно формула пересчета выглядит так:

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle L_{\lambda }={\frac {L_{max\lambda }-L_{min\lambda }}{Q_{calmax}}}\cdot Q_{cal}+L_{min\lambda }}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>L</mi><mrow class="MJX-TeXAtom-ORD"><mi>λ</mi></mrow></msub><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><msub><mi>L</mi><mrow class="MJX-TeXAtom-ORD"><mi>m</mi><mi>a</mi><mi>x</mi><mi>λ</mi></mrow></msub><mo>−</mo><msub><mi>L</mi><mrow class="MJX-TeXAtom-ORD"><mi>m</mi><mi>i</mi><mi>n</mi><mi>λ</mi></mrow></msub></mrow><msub><mi>Q</mi><mrow class="MJX-TeXAtom-ORD"><mi>c</mi><mi>a</mi><mi>l</mi><mi>m</mi><mi>a</mi><mi>x</mi></mrow></msub></mfrac></mrow><mo>⋅</mo><msub><mi>Q</mi><mrow class="MJX-TeXAtom-ORD"><mi>c</mi><mi>a</mi><mi>l</mi></mrow></msub><mo>+</mo><msub><mi>L</mi><mrow class="MJX-TeXAtom-ORD"><mi>m</mi><mi>i</mi><mi>n</mi><mi>λ</mi></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle L&#95;{&#92;lambda }={&#92;frac {L&#95;{max&#92;lambda }-L&#95;{min&#92;lambda }}{Q&#95;{calmax}}}&#92;cdot Q&#95;{cal}+L&#95;{min&#92;lambda }}</annotation></semantics></math></span><img src="/images/wiki/_math/310a2f509ab107a8e4021aaad3d6d623f1a5c0e3.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.338ex; width:35.776ex; height:5.676ex;" alt="{\displaystyle L_{\lambda }={\frac {L_{max\lambda }-L_{min\lambda }}{Q_{calmax}}}\cdot Q_{cal}+L_{min\lambda }}"></span>

- Набор параметров для пересчета данных TM (Landsat-5) можно взять из этой таблицы, нужно обратить внимание, что в зависимости от даты съемки — коэффициенты разные ([источник](/docs/revised_landsat-5_tm_radiometric_calibration_procedures_and_postcalibration_dynamic_ranges.pdf)):

<table class="wikitable">
<tbody><tr>
<th>Дата съемки
</th>
<th colspan="2">01.03.1984 - 04.05.2003
</th>
<th colspan="2">с 05.05.2003
</th></tr>
<tr>
<th>Канал
</th>
<th>L<sub>min</sub>
</th>
<th>L<sub>max</sub>
</th>
<th>L<sub>min</sub>
</th>
<th>L<sub>max</sub>
</th></tr>
<tr>
<td>1
</td>
<td>-1.52
</td>
<td>152.10
</td>
<td>-1.52
</td>
<td>193.0
</td></tr>
<tr>
<td>2
</td>
<td>-2.84
</td>
<td>296.81
</td>
<td>-2.84
</td>
<td>365.0
</td></tr>
<tr>
<td>3
</td>
<td>-1.17
</td>
<td>204.30
</td>
<td>-1.17
</td>
<td>264.0
</td></tr>
<tr>
<td>4
</td>
<td>-1.51
</td>
<td>206.20
</td>
<td>-1.51
</td>
<td>221.0
</td></tr>
<tr>
<td>5
</td>
<td>-0.37
</td>
<td>27.19
</td>
<td>-0.37
</td>
<td>30.2
</td></tr>
<tr>
<td>6
</td>
<td>1.2378
</td>
<td>15.303
</td>
<td>1.2378
</td>
<td>15.303
</td></tr>
<tr>
<td>7
</td>
<td>-0.15
</td>
<td>14.38
</td>
<td>-0.15
</td>
<td>16.5
</td></tr></tbody></table>

Обычно, следующим шагом после пересчета DN в количество приходящего на сенсор излучения является пересчет полученных значений в абсолютные безразмерные значения отражения (reflectance), которые характеризуют отношение количества поступившего на объект света и количество света им отраженного. Такие данные удобны тем, что они не зависят от времени и сезона съемки, влияния атмосферы и зависят только от самого объекта. О том, как пересчитать излучение на сенсоре в отражение читайте в следующих заметках.

Пользователи ERDAS IMAGINE 8.x могут воспользоваться этим [файлом модели](/programs/mdl/dn2at-sensor-radiance.mdl), который легко переделать для других данных. Для выполнения файла, выберите Modeler\\Model Librarian...\\Run. Результатом работы программы являются пересчитанные в значения излучения на сенсоре, формат файлов — float (числа с дробной частью) поэтому размер занимаемый ими на диске значительно больше исходных.

Значительно облегчить процесс пересчета (особенно если сцен много) можно используя ERDAS IMAGINE и специальный генератор MDL-файлов, разработанный специально для этой задачи.

Описание и саму программу можно взять здесь (в разработке).

### <a id="Ссылки_по_теме"></a>Ссылки по теме

- [Gyanesh Chander, Brian Markham. Revised Landsat-5 TM radiometric calibration procedures and postcalibration dynamic ranges](/docs/revised_landsat-5_tm_radiometric_calibration_procedures_and_postcalibration_dynamic_ranges.pdf)
- [Landsat Science Data Users Handbook. Data Products](http://landsathandbook.gsfc.nasa.gov/handbook/handbook_htmls/chapter11/chapter11.html)
