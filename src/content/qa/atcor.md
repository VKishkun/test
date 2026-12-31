---
title: 'Атмосферная коррекция данных Landsat/ETM+ (COST метод)'
ann: 'Практика. Модифицированная методика атмосферной коррекции снимков.'
created: 2006-03-07
authors:
  - name: 'Анна Костикова'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=31'
forumThread: 954
---

Одним из наиболее важных этапов предварительной обработки космических снимков является атмосферная коррекция. В настоящее время, большая часть данных попадающих в руки конечного пользователя уже атмосферно скорректирована. Однако, в связи с тем, что процесс коррекции больших объемов данных полностью автоматизирован, то используемые для коррекции алгоритмы рассчитываются исходя из усредненных показателей и не учитывают особенностией получения каждого конкретного снимка.

Часто встречающаяся проблема при использование космических снимков - облачность. Ряд программных пакетов для обработки ДЗЗ относительно успешно справляется с уменьшением влияния облачности на изображение, но стоит отдельных денег, применим далеко не во всех случаях, иногда требует дополнительных данных о состоянии атмосферы на момент проведения съемки (см. например модуль ATCOR для ERDAS Imagine).

В данной статье описывается методика атмосферной коррекции данных Landsat/ETM+ с использованием алгоритма разработанного Chavez, P. S. в 1988 году и в дальнейшем усовершенстованная (Chavez, 1996) ([скачать статью](/docs/chavez_1988.zip)). Изначально методика была описана для атмосферной коррекции данных со спутника Landsat/TM. Модель для ERDAS Imagine позволяющую откорректировать данные Landsat/TM можно [скачать здесь](http://gis.leica-geosystems.com/LGISub2x236x22.aspx) (потребуется регистрация на сайте). В данной статье рассматривается модель и алгоритм для обработки данных Landsat ETM+ и не приводится теоретическое обоснование метода.

Для модифицирования модели под конретный снимок и выполнения коррекции необходимо выполнить следующие шаги: Основные этапы методики:

- [Получить метаданные](#Получение_метаданных)
- [Анализ данных](#Анализ_данных)
- [Модификация модели](#Модификация_модели)
- [Запуск модели](#Запуск_модели)

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Получение метаданных](#Получение_метаданных)
- [2 Анализ данных](#Анализ_данных)
- [3 Модификация модели](#Модификация_модели)
- [4 Запуск модели](#Запуск_модели)
- [5 Ссылки по теме](#Ссылки_по_теме)

### <a id="Получение_метаданных"></a>Получение метаданных

В первую очередь нужно проверить наличие файла с метаданными (чаще всего находится в той же папке, что и снимок и имеет расширение .met). Если его нет, то можно попробовать загрузить файл с [ftp-сервера GLCF](ftp://ftp.glcf.umiacs.umd.edu/glcf/Landsat/).

### <a id="Анализ_данных"></a>Анализ данных

На данном этапе потребуется "получить" значения необходимые для модели.

a) В метафайле нужно найти следующие параметры:

- ACQUISITION_DATE (значение 1)
- SUN_ELEVATION (значение 2)
- SUN_AZIMUTH (значение 3)

*(Для значений SUN_ELEVATION меньше, чем 40, необходимо провести тестирование, этому будет посвящена готовящаяся статья «Тестирование данных для атмосферной коррекции»)*

б) Определить [расстояния от Солнца до Земли](/qa/earthsundist/) в момент съемки (Sun-Earth Distance) (значение 4)

в) Выбрать минимальное значение DN (digital number) для каждого канала. Для этого необходимо поочередно загрузить каждый канал в режиме pseudo-color во Viewer ERDAS Imagine, открыть атрибутивную таблицу канала (Raster -\> Attributes), выделить все строки, в которых значение в столбце Histogram равно или близко к нулю и перекрасить эти строки в другой цвет (выделить столбец Color, нажать правой кнопкой мыши по заголовку столбца и из списка выбрать Сolor).

Далее необходимо постепенно менять цвет расположенных ниже строк до тех пор, пока окрашенные пиксели не станут видны в пределах снимка. Обычно, в такой строке количество пикселей с определенным значением возрастает в несколько раз по сравнению с количеством пикселей в предыдущей строке.

В приведенном ниже примере, резкий скачок в количестве пикселей наблюдается между строками 43 и 44 (с 939 до 3013). Поэтому необходимо выделить все строки до 44 - это позволяет определить наиболее темные объекты в данном канале ([теоретическое объяснение процесса](/docs/chavez_1988.zip)). Номер строки необходимо запомнить (43 строка в нашем случае). Тоже самое повторить для остальных каналов (значение 5.1 — для первого канала, 5.2 — для второго канала, и т.д.).

[![Atcor-01.gif](/images/wiki/atcor/Atcor-01.gif)](/images/wiki/atcor/Atcor-01.gif) [![Atcor-02.gif](/images/wiki/atcor/Atcor-02.gif)](/images/wiki/atcor/Atcor-02.gif)

Рассчитать значение зенитного расстояния (*SolarZenithAngle*) (значение 6) зная высоту светила по формуле:

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle SolarZenithAngle=90-SunElevationAngle}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>S</mi><mi>o</mi><mi>l</mi><mi>a</mi><mi>r</mi><mi>Z</mi><mi>e</mi><mi>n</mi><mi>i</mi><mi>t</mi><mi>h</mi><mi>A</mi><mi>n</mi><mi>g</mi><mi>l</mi><mi>e</mi><mo>=</mo><mn>90</mn><mo>−</mo><mi>S</mi><mi>u</mi><mi>n</mi><mi>E</mi><mi>l</mi><mi>e</mi><mi>v</mi><mi>a</mi><mi>t</mi><mi>i</mi><mi>o</mi><mi>n</mi><mi>A</mi><mi>n</mi><mi>g</mi><mi>l</mi><mi>e</mi></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle SolarZenithAngle=90-SunElevationAngle}</annotation></semantics></math></span><img src="/images/wiki/_math/68cb604653c386a969995d49a11a59d4f6f53b99.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:47.361ex; height:2.509ex;" alt="{\displaystyle SolarZenithAngle=90-SunElevationAngle}"></span>

где *SunElevationAngle* берется из файла с метаданными (Значение 2 — SUN_ELEVATION)

д) Сконвертировать каждое минимальное значение DN (значения 5.1, 5.2, и т.д) в значения at sattelite-radiance (значения 7.1, 7.2, и т.д.)

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle L_{\lambda }={\frac {L_{max\lambda }-L_{min\lambda }}{Q_{calmax}-Q_{calmin}}}\cdot \left(Q_{cal}-Q_{calmin}\right)\cdot L_{min\lambda }}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>L</mi><mrow class="MJX-TeXAtom-ORD"><mi>λ</mi></mrow></msub><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><msub><mi>L</mi><mrow class="MJX-TeXAtom-ORD"><mi>m</mi><mi>a</mi><mi>x</mi><mi>λ</mi></mrow></msub><mo>−</mo><msub><mi>L</mi><mrow class="MJX-TeXAtom-ORD"><mi>m</mi><mi>i</mi><mi>n</mi><mi>λ</mi></mrow></msub></mrow><mrow><msub><mi>Q</mi><mrow class="MJX-TeXAtom-ORD"><mi>c</mi><mi>a</mi><mi>l</mi><mi>m</mi><mi>a</mi><mi>x</mi></mrow></msub><mo>−</mo><msub><mi>Q</mi><mrow class="MJX-TeXAtom-ORD"><mi>c</mi><mi>a</mi><mi>l</mi><mi>m</mi><mi>i</mi><mi>n</mi></mrow></msub></mrow></mfrac></mrow><mo>⋅</mo><mrow><mo>(</mo><mrow><msub><mi>Q</mi><mrow class="MJX-TeXAtom-ORD"><mi>c</mi><mi>a</mi><mi>l</mi></mrow></msub><mo>−</mo><msub><mi>Q</mi><mrow class="MJX-TeXAtom-ORD"><mi>c</mi><mi>a</mi><mi>l</mi><mi>m</mi><mi>i</mi><mi>n</mi></mrow></msub></mrow><mo>)</mo></mrow><mo>⋅</mo><msub><mi>L</mi><mrow class="MJX-TeXAtom-ORD"><mi>m</mi><mi>i</mi><mi>n</mi><mi>λ</mi></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle L&#95;{&#92;lambda }={&#92;frac {L&#95;{max&#92;lambda }-L&#95;{min&#92;lambda }}{Q&#95;{calmax}-Q&#95;{calmin}}}&#92;cdot &#92;left(Q&#95;{cal}-Q&#95;{calmin}&#92;right)&#92;cdot L&#95;{min&#92;lambda }}</annotation></semantics></math></span><img src="/images/wiki/_math/4d2ad241275c49ecbd4233a2c59f098e6f3c1f07.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.338ex; width:49.141ex; height:5.676ex;" alt="{\displaystyle L_{\lambda }={\frac {L_{max\lambda }-L_{min\lambda }}{Q_{calmax}-Q_{calmin}}}\cdot \left(Q_{cal}-Q_{calmin}\right)\cdot L_{min\lambda }}"></span>

Подробнее об этом этапе процесса коррекции в статье «[Конвертация данных TM/ETM+ в показатели излучения на сенсоре](/qa/dn2radiance/)».

е) Рассчитать теоретическое значение излучения на сенсоре «темного объекта» для каждого канала (значения 8.1, 8.2, и т.д.)

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle L={\frac {0.01\cdot ESUN\cdot \cos ^{2}Q}{\pi \cdot d^{2}}}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>L</mi><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><mn>0.01</mn><mo>⋅</mo><mi>E</mi><mi>S</mi><mi>U</mi><mi>N</mi><mo>⋅</mo><msup><mi>cos</mi><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msup><mo>⁡</mo><mi>Q</mi></mrow><mrow><mi>π</mi><mo>⋅</mo><msup><mi>d</mi><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msup></mrow></mfrac></mrow></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle L={&#92;frac {0.01&#92;cdot ESUN&#92;cdot &#92;cos ^{2}Q}{&#92;pi &#92;cdot d^{2}}}}</annotation></semantics></math></span><img src="/images/wiki/_math/32d8a359403d5cb0fcf20f8110ff6891a6ee9dcf.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.171ex; width:26.522ex; height:6.009ex;" alt="{\displaystyle L={\frac {0.01\cdot ESUN\cdot \cos ^{2}Q}{\pi \cdot d^{2}}}}"></span>

где, *d* — расстояние от Земли до Солнца в точке получения снимка на момент съемки (см. значение 4 — Sun-Earth Distance)

*Q* — зенитное расстояние (см. значение 6 — SolarZehithElevation)

*ESUN* — Mean Solar Exoatmospheric Spectral Irradiance (см. таблицу ниже)

| Канал | ESUN |
| --- | --- |
| 1 | 1969.000 |
| 2 | 1840.000 |
| 3 | 1551.000 |
| 4 | 1044.000 |
| 5 | 225.700 |
| 7 | 82.07 |
| 8 | 1368.000 |

ж) Рассчитать константу газовой коррекции для каждого канала по формуле (значения 9.1, 9.2, и т.д.)

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle L_{haze}=L_{\lambda }-L}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>L</mi><mrow class="MJX-TeXAtom-ORD"><mi>h</mi><mi>a</mi><mi>z</mi><mi>e</mi></mrow></msub><mo>=</mo><msub><mi>L</mi><mrow class="MJX-TeXAtom-ORD"><mi>λ</mi></mrow></msub><mo>−</mo><mi>L</mi></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle L&#95;{haze}=L&#95;{&#92;lambda }-L}</annotation></semantics></math></span><img src="/images/wiki/_math/d5b798e6c5bf9ddb0d6f740be2642d68c8f43d77.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:15.462ex; height:2.509ex;" alt="{\displaystyle L_{haze}=L_{\lambda }-L}"></span>

где, <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle L_{\lambda }}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>L</mi><mrow class="MJX-TeXAtom-ORD"><mi>λ</mi></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle L&#95;{&#92;lambda }}</annotation></semantics></math></span><img src="/images/wiki/_math/baa209659a0691ab6442b0deb7da8798f1c63ebd.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:2.773ex; height:2.509ex;" alt="{\displaystyle L_{\lambda }}"></span> — значения DN для каждого канала сконвертированные в at sattelite-radiance (7.1, 7.2, и т.д.)

*L* — значения теоретическое значение излучения на сенсоре "темного объекта" для каждого канала (8.1, 8.2, и т.д.)

з) Последний шаг — рассчет атмоферно-скорректированных значений по формуле

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle V_{value}={\frac {\pi \cdot d^{2}\cdot \left(DN-L_{haze}\right)}{ESUN\cdot \cos ^{2}Q}}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>V</mi><mrow class="MJX-TeXAtom-ORD"><mi>v</mi><mi>a</mi><mi>l</mi><mi>u</mi><mi>e</mi></mrow></msub><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><mi>π</mi><mo>⋅</mo><msup><mi>d</mi><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msup><mo>⋅</mo><mrow><mo>(</mo><mrow><mi>D</mi><mi>N</mi><mo>−</mo><msub><mi>L</mi><mrow class="MJX-TeXAtom-ORD"><mi>h</mi><mi>a</mi><mi>z</mi><mi>e</mi></mrow></msub></mrow><mo>)</mo></mrow></mrow><mrow><mi>E</mi><mi>S</mi><mi>U</mi><mi>N</mi><mo>⋅</mo><msup><mi>cos</mi><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msup><mo>⁡</mo><mi>Q</mi></mrow></mfrac></mrow></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle V&#95;{value}={&#92;frac {&#92;pi &#92;cdot d^{2}&#92;cdot &#92;left(DN-L&#95;{haze}&#92;right)}{ESUN&#92;cdot &#92;cos ^{2}Q}}}</annotation></semantics></math></span><img src="/images/wiki/_math/8cff2998f236db2315ef02fb48263fc0435b48dd.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.505ex; width:30.153ex; height:6.509ex;" alt="{\displaystyle V_{value}={\frac {\pi \cdot d^{2}\cdot \left(DN-L_{haze}\right)}{ESUN\cdot \cos ^{2}Q}}}"></span>

где, *d* — расстояние от Земли до Солнца в точке получения снимка на момент съемки (см. значение 4 — Sun-Earth Distance)

*Q* — зенитное расстояние (см. значение 6 — SolarZehithElevation)

*DN* (digital numbers) — значение яркости каждого пикселя снимка

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle L_{haze}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>L</mi><mrow class="MJX-TeXAtom-ORD"><mi>h</mi><mi>a</mi><mi>z</mi><mi>e</mi></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle L&#95;{haze}}</annotation></semantics></math></span><img src="/images/wiki/_math/ea10b68228e21fc5aae21c5dfbf706cd125eb1d8.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:5.167ex; height:2.509ex;" alt="{\displaystyle L_{haze}}"></span> — константа газовой коррекции для каждого канала (см. значение 9.1, 9.2, и т.д.)

*ESUN* — Mean Solar Exoatmospheric Spectral Irradiance (см. Таблицу выше)

### <a id="Модификация_модели"></a>Модификация модели

В связи с тем, что описанный выше алгоритм может представляться достаточно сложными и требующими больших вычислительных затрат, нами была модифицирова модель и дополнительный файл в формате Excel, разработанные для ERDAS Imagine в [Arizona Remote Sensing Center](http://arsc.arid.arizona.edu/), позволяющие максимально автоматизировать процесс пересчета исходных значений DN в атмосферно-откорректированные. Получение трех входных значений для модели (расстояние от Земли до Солнца, минимальные значения DN и SUN_ELEVATION) описано выше. [Скачать модель ATCOR.gmd и файл COST-ETM7.xls](/other/atcor.zip).

### <a id="Запуск_модели"></a>Запуск модели

Для запуска модели откройте ERDAS Imagine, выберите в главном меню «Modeler → Model Maker» и откройте файл [ATCOR.gmd](/other/atcor.zip). Введите новые формулы в соответсвии с описанием в файле `COST-ETM7.xls` и запустите модель — Run. Входной снимок в модели должен из себя представлять единый, многоканальный файл (каналы 1, 2, 3, 4, 5, 7, объединенные с помощью команды Layer Stack). Результатом работы программы является атмосферно-откорректированный снимок, формат файлов - float (числа с дробной частью) поэтому размер занимаемый ими на диске значительно больше исходных.

Список литературы:

1. Chavez, P. S. Jr, 1988. An Improved Dark-Object Subtraction Technique for Atmospheric Scattering Correction of Multispectral Data. Remote Sensing of the Environment, 24, 459-479 [\>\>\>](/docs/chavez_1988.zip)
2. Chavez, P. S. Jr, 1989. Radiometric Calibration of Landsat Thematic Mapper Multispectral Images. Photogrammetric Engineering and Remote Sensing 55(9), 1285-1294 [\>\>\>](/docs/chavez_1989.zip)
3. Chavez, P.S. Jr., 1996. Image-based atmospheric corrections—revisited and revised. Photogrammetric Engineering and Remote Sensing 62(9):1025-1036 [\>\>\>](/docs/chavez_1996.zip)

### <a id="Ссылки_по_теме"></a>Ссылки по теме

- [Конвертация данных TM/ETM+ в показатели излучения на сенсоре](/qa/dn2radiance/)
- [Дополнительные модели для ERDAS Imagine на сайте Leica Geosystems LLC](http://gis.leica-geosystems.com/LGISub2x217x0.aspx)
- [5 Atmospheric and Radiometric Correction](http://arsc.arid.arizona.edu/resources/image_processing/landsat/ls5-atmo.htmlLandsat)
- [New and Improved Procedure for Minimum DN Selection for input to the COST Model for Atmospheric Correction](http://arsc.arid.arizona.edu/resources/image_processing/landsat/minimum-dn.html)
