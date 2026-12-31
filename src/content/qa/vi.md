---
title: 'Вегетационные индексы'
ann: 'Перечень индексов и формул их определения'
created: 2006-09-06
authors:
  - name: 'Максим Дубинин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2'
forumThread: 1169
---

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Введение](#Введение)
- [2 Случай разреженной растительности](#Случай_разреженной_растительности)
- [3 Выбор ВИ](#Выбор_ВИ)
  - [3.1 Относительный ВИ (Ratio VI, RVI)](<#Относительный_ВИ_(Ratio_VI,_RVI)>)
  - [3.2 Нормализованный разностный ВИ (Normalized Difference VI, NDVI)](<#Нормализованный_разностный_ВИ_(Normalized_Difference_VI,_NDVI)>)
  - [3.3 Инфракрасный ВИ (Infrared Percentage VI, IPVI)](<#Инфракрасный_ВИ_(Infrared_Percentage_VI,_IPVI)>)
  - [3.4 Разностный ВИ (Difference VI, DVI)](<#Разностный_ВИ_(Difference_VI,_DVI)>)
  - [3.5 Перпендикулярный ВИ (Perpendicular VI, PVI)](<#Перпендикулярный_ВИ_(Perpendicular_VI,_PVI)>)
  - [3.6 Взвешенный разностный ВИ (Weighted Difference VI, WDVI)](<#Взвешенный_разностный_ВИ_(Weighted_Difference_VI,_WDVI)>)
  - [3.7 Трансформированный ВИ (Transformed VI, TVI)](<#Трансформированный_ВИ_(Transformed_VI,_TVI)>)
- [4 Индексы устойчивые к влиянию почвы](#Индексы_устойчивые_к_влиянию_почвы)
  - [4.1 Почвенный ВИ (Soil Adjusted VI, SAVI)](<#Почвенный_ВИ_(Soil_Adjusted_VI,_SAVI)>)
  - [4.2 Трансформированный почвенный ВИ (Transformed Soil Adjusted VI, TSAVI)](<#Трансформированный_почвенный_ВИ_(Transformed_Soil_Adjusted_VI,_TSAVI)>)
  - [4.3 Модифицированный почвенный ВИ (Modified Soil Adjusted VI, MSAVI)](<#Модифицированный_почвенный_ВИ_(Modified_Soil_Adjusted_VI,_MSAVI)>)
  - [4.4 Модифицированный почвенный ВИ - 2 (Modified Soil Adjusted VI - 2, MSAVI2)](<#Модифицированный_почвенный_ВИ_-_2_(Modified_Soil_Adjusted_VI_-_2,_MSAVI2)>)
- [5 Индексы устойчивые к влиянию атмосферы](#Индексы_устойчивые_к_влиянию_атмосферы)
  - [5.1 Индекс глобального мониторинга окружающей среды (Global Environmental Monitoring Index, GEMI)](<#Индекс_глобального_мониторинга_окружающей_среды_(Global_Environmental_Monitoring_Index,_GEMI)>)
  - [5.2 ВИ устойчивый ко влиянию атмосферы (Atmospherically Resistant VI, ARVI)](<#ВИ_устойчивый_ко_влиянию_атмосферы_(Atmospherically_Resistant_VI,_ARVI)>)
  - [5.3 Почвенный ВИ устойчивый ко влиянию атмосферы (Soil Adjusted and Atmospherically Resistant VI, SARVI)](<#Почвенный_ВИ_устойчивый_ко_влиянию_атмосферы_(Soil_Adjusted_and_Atmospherically_Resistant_VI,_SARVI)>)
  - [5.4 ВИ зелености (Green VI, GVI)](<#ВИ_зелености_(Green_VI,_GVI)>)
- [6 Литература:](#Литература:)
- [7 Ссылки по теме](#Ссылки_по_теме)

## <a id="Введение"></a>Введение

Вегетационный индекс (ВИ) это показатель, рассчитываемый в результате операций с разными спектральными диапазонами (каналами) ДДЗ, и имеющий отношение к параметрам растительности в данном пикселе снимка. Эффективность ВИ определяется особенностями отражения; эти индексы выведены, главном образом, эмпирически.

Основное предположение по использованию ВИ состоит в том, что некоторые математические операции с разными каналами ДЗЗ могут дать полезную информацию о растительности. Это подтверждается множеством эмпирических данных. Второе предположение – это идея, что открытая почва на снимке будет формировать в спектральном пространстве прямую линию (т.н. [почвенная линия](/qa/vi-soilline/)). Почти все распространенные вегетационные индексы используют только соотношение красного – ближнего инфракрасного каналов, предполагая, что в ближней инфракрасной области лежит линия открытой почвы. Подразумевается, что эта линия означает нулевое количество растительности.

На этот момент мы имеем две разных идеи о направлении линий одинаковой растительности (изовегетационных линий):

1. Все изовегетационные линии сходятся в одной точке. Индексы, которые придерживаются этого предположения – это «ratio-based», относительные индексы, которые измеряют наклон линий между точкой конвергенции и точки RED-NIR соотношения в пикселе. Примерами являются индексы: NDVI, SAVI, и RVI.
2. Все изовегетационные линии идут параллельно почвенной линии. Эти индексы обычно называют «перпендикулярными» индексами, они измеряют перпендикулярное расстояние от почвенной линии до точки RED-NIR в пикселе. Примеры: PVI, WDVI, и DVI.

## <a id="Случай_разреженной_растительности"></a>Случай разреженной растительности

При всем своем разнообразии большей частью вегетационные индексы работают для территорий с разреженным растительным покровом очень плохо. Если растительный покров скудный, то спектр снимка в основном зависит от почвы. Почвы могут различаться очень сильно по отражению, даже если для анализа используются очень широкие спектральные диапазоны. Huete et al. (1985) и Elvidge and Lyon (1985) показали, что почвенный фон сильно влияет на индексы – если он яркий, то значение индекса будет меньше, если фон темный, то индекс будет больше. Elvidge and Lyon (1985) показали, что многие фоновые материалы (почва, камни, растительная подстилка) сильно варьируют в красном – ближнем инфракрасном диапазоне, и это может сильно изменить индекс. Для решения этих проблем более эффективным методом является применение анализа спектральных смесей.

Для определенных ВИ существуют свои пороги чувствительности к разреженности растительности (например NDVI не стоит применять, если растительный покров меньше 30%):

- RVI, NDVI, IPVI = 30%
- SAVI, MSAVI1, MSAVI2 = 15%
- DVI = 30%
- PVI, WDVI, GVI = 15%

## <a id="Выбор_ВИ"></a>Выбор ВИ

[NDVI](/qa/vi/#ndvi) - самый известный индекс и ему больше всего доверяют. NDVI прост для вычисления, имеет самый широкий динамический диапазон из распространенных ВИ, и лучшую чувствительность к изменениям в растительном покрове. Он умеренно чувствителен к изменениям почвенного и атмосферного фона, кроме случаев с бедной растительностью. Для того чтобы просто посмотреть на растительность на снимке с количественной точки зрения, нет ничего лучшего, чем NDVI, только если вы не имеете территорию с бедной растительностью.

[PVI](/qa/vi/#pvi) – несколько менее, но тоже широко распространен. Имеет узкий динамический диапазон и меньшую чувствительность и очень чувствителен к изменению атмосферы. Относительно прост в использовании и нахождении почвенной линии, что важно для использования других индексов. Иногда он лучше чем [NDVI](/qa/vi/#ndvi) если вы имеете бедную растительность.

[SAVI](/qa/vi/#savi) - хороший вариант, если цель исследования - разреженная растительность. В этом случае, если вы используете корректирующий фактор L больше чем 0.5, вы должны быть готовы к указанию статьи Huete (1988) и того факта, что корректирующий фактор должен быть больше чем 0.5, если растительный покров мал. [MSAVI](/qa/vi/#msavi) также хорош, но он очень редко используется. Многие индексы, корректирующие вличние почвы, требуют предварительной атмосферой коррекции. Если вы всерьез планируете использовать вегетационные индексы для долговременного мониторинга, вы должны очень внимательно проанализировать вариабельность почв и выполнить атмосферную коррекцию. Существуют некоторые нюансы в изменениях значений вегетационных индексов, если точка съемки отличается от надира, но это может быть не важно в вашем случае.

| Вегетационные индексы (ВИ) | ВИ минимизирующие влияние почвы | ВИ минимизирующие влияние атмосферы |
| --- | --- | --- |
| [RVI](/qa/vi/#rvi) | [SAVI](/qa/vi/#savi) | [GEMI](/qa/vi/#gemi) |
| [NDVI](/qa/vi/#ndvi) | [TSAVI](/qa/vi/#tsavi) | [ARVI](/qa/vi/#arvi) |
| [IPVI](/qa/vi/#ipvi) | [MSAVI](/qa/vi/#msavi) | [SARVI](/qa/vi/#sarvi) |
| [WDVI](/qa/vi/#wdvi) | [MSAVI2](/qa/vi/#msavi2) | [GVI](/qa/vi/#gvi) |

### <a id="Относительный_ВИ_(Ratio_VI,_RVI)"></a><a id="rvi"></a>Относительный ВИ (Ratio VI, RVI)

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle ~RVI=NIR/RED}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mtext> </mtext><mi>R</mi><mi>V</mi><mi>I</mi><mo>=</mo><mi>N</mi><mi>I</mi><mi>R</mi><mrow class="MJX-TeXAtom-ORD"><mo>/</mo></mrow><mi>R</mi><mi>E</mi><mi>D</mi></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle ~RVI=NIR/RED}</annotation></semantics></math></span><img src="/images/wiki/_math/e005764b9e12457f3312d0bba4683e7d4e706fe5.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.838ex; width:20.028ex; height:2.843ex;" alt="{\displaystyle ~RVI=NIR/RED}"></span>

Впервые описан - Jordan (1969). Наиболее широко распространенный индекс растительности, хотя его редко так называют. Обычная практика в обработке данных ДЗЗ - использование отношений каналов для нивелирования различных эффектов альбедо. Отношение NIR к RED как вегетационный компонент снимка

Параметры индекса:

- Изовегетационные линии сходятся в начале координат;
- Почвенная линия: наклон = 1 проходит через начало координат;
- Возможные значения: 0..бесконечность.

### <a id="Нормализованный_разностный_ВИ_(Normalized_Difference_VI,_NDVI)"></a><a id="ndvi"></a>Нормализованный разностный ВИ (Normalized Difference VI, NDVI)

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle ~NDVI=(NIR-RED)/(NIR+RED)=(RVI-1)/(RVI+1)}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mtext> </mtext><mi>N</mi><mi>D</mi><mi>V</mi><mi>I</mi><mo>=</mo><mo stretchy="false">(</mo><mi>N</mi><mi>I</mi><mi>R</mi><mo>−</mo><mi>R</mi><mi>E</mi><mi>D</mi><mo stretchy="false">)</mo><mrow class="MJX-TeXAtom-ORD"><mo>/</mo></mrow><mo stretchy="false">(</mo><mi>N</mi><mi>I</mi><mi>R</mi><mo>+</mo><mi>R</mi><mi>E</mi><mi>D</mi><mo stretchy="false">)</mo><mo>=</mo><mo stretchy="false">(</mo><mi>R</mi><mi>V</mi><mi>I</mi><mo>−</mo><mn>1</mn><mo stretchy="false">)</mo><mrow class="MJX-TeXAtom-ORD"><mo>/</mo></mrow><mo stretchy="false">(</mo><mi>R</mi><mi>V</mi><mi>I</mi><mo>+</mo><mn>1</mn><mo stretchy="false">)</mo></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle ~NDVI=(NIR-RED)/(NIR+RED)=(RVI-1)/(RVI+1)}</annotation></semantics></math></span><img src="/images/wiki/_math/7ce6a6ef2dd5aa875c62eb22ee6cda4247332b49.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.838ex; width:67.346ex; height:2.843ex;" alt="{\displaystyle ~NDVI=(NIR-RED)/(NIR+RED)=(RVI-1)/(RVI+1)}"></span>

Впервые описан - Rouse et al. (1973), концепция впервые представлена - Kriegler et al. (1969). NDVI чаще всего имееют в виду при упоминании вегетационного индекса. Одно из преимуществ состоит в том, что его значения изменяются от -1 до 1, в отличие от RVI. [Подробнее о NDVI](/qa/ndvi/).

RVI и NDVI функционально равнозначны и связаны друг с другом следующим образом:

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle ~NDVI=(RVI-1)/(RVI+1)}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mtext> </mtext><mi>N</mi><mi>D</mi><mi>V</mi><mi>I</mi><mo>=</mo><mo stretchy="false">(</mo><mi>R</mi><mi>V</mi><mi>I</mi><mo>−</mo><mn>1</mn><mo stretchy="false">)</mo><mrow class="MJX-TeXAtom-ORD"><mo>/</mo></mrow><mo stretchy="false">(</mo><mi>R</mi><mi>V</mi><mi>I</mi><mo>+</mo><mn>1</mn><mo stretchy="false">)</mo></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle ~NDVI=(RVI-1)/(RVI+1)}</annotation></semantics></math></span><img src="/images/wiki/_math/ec3b7d25e7f64fa3854a3cd186c28ffbf0d5417b.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.838ex; width:32.859ex; height:2.843ex;" alt="{\displaystyle ~NDVI=(RVI-1)/(RVI+1)}"></span>

Параметры индекса:

- Изовегетационные линии сходятся в начале координат;
- Почвенная линия: наклон = 1, проходит через начало координат;
- Возможные значения: -1..+1

### <a id="Инфракрасный_ВИ_(Infrared_Percentage_VI,_IPVI)"></a><a id="ipvi"></a>Инфракрасный ВИ (Infrared Percentage VI, IPVI)

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle ~IPVI=NIR/(NIR+RED)=(NDVI+1)/2}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mtext> </mtext><mi>I</mi><mi>P</mi><mi>V</mi><mi>I</mi><mo>=</mo><mi>N</mi><mi>I</mi><mi>R</mi><mrow class="MJX-TeXAtom-ORD"><mo>/</mo></mrow><mo stretchy="false">(</mo><mi>N</mi><mi>I</mi><mi>R</mi><mo>+</mo><mi>R</mi><mi>E</mi><mi>D</mi><mo stretchy="false">)</mo><mo>=</mo><mo stretchy="false">(</mo><mi>N</mi><mi>D</mi><mi>V</mi><mi>I</mi><mo>+</mo><mn>1</mn><mo stretchy="false">)</mo><mrow class="MJX-TeXAtom-ORD"><mo>/</mo></mrow><mn>2</mn></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle ~IPVI=NIR/(NIR+RED)=(NDVI+1)/2}</annotation></semantics></math></span><img src="/images/wiki/_math/90507800e327c6dfc57d8a407521dfafef74026b.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.838ex; width:49.012ex; height:2.843ex;" alt="{\displaystyle ~IPVI=NIR/(NIR+RED)=(NDVI+1)/2}"></span>

Впервые описан - Crippen (1990), который обнаружил, что вычитание красной компоненты из числителя не обязательно, что делает этот индекс более быстрым с точки зрения вычислений. Индекс может принимать значения от 0 до 1, что устраняет необходимость хранить знак, так же как убирает концептуально странные, отрицательные значения индекса. Фукнционально IPVI и NDVI эквивалентны.

Параметры индекса:

- Изовегетационные линии сходятся в начале координат;
- Почвенная линия: наклон = 1, проходит через начало координат;
- Возможные значения: 0..+1

### <a id="Разностный_ВИ_(Difference_VI,_DVI)"></a>Разностный ВИ (Difference VI, DVI)

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle ~DVI=NIR-RED}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mtext> </mtext><mi>D</mi><mi>V</mi><mi>I</mi><mo>=</mo><mi>N</mi><mi>I</mi><mi>R</mi><mo>−</mo><mi>R</mi><mi>E</mi><mi>D</mi></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle ~DVI=NIR-RED}</annotation></semantics></math></span><img src="/images/wiki/_math/0ed4bb13e4c2e4993a33e1219fc9c0e7dcf701d0.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.505ex; width:21.866ex; height:2.343ex;" alt="{\displaystyle ~DVI=NIR-RED}"></span>

Впервые описан как самостоятельный индекс - Richardson and Everitt (1992), упоминается у Lillesand and Kiefer (1987).

Параметры индекса:

- Перпендикулярный индекс
- Изовегетационная линия может иметь произвольный наклон и проходит через начало координат;
- Возможные значения: любые

### <a id="Перпендикулярный_ВИ_(Perpendicular_VI,_PVI)"></a><a id="pvi"></a>Перпендикулярный ВИ (Perpendicular VI, PVI)

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle ~PVI=\sin(\alpha )*NIR-\cos(\alpha )*RED}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mtext> </mtext><mi>P</mi><mi>V</mi><mi>I</mi><mo>=</mo><mi>sin</mi><mo>⁡</mo><mo stretchy="false">(</mo><mi>α</mi><mo stretchy="false">)</mo><mo>∗</mo><mi>N</mi><mi>I</mi><mi>R</mi><mo>−</mo><mi>cos</mi><mo>⁡</mo><mo stretchy="false">(</mo><mi>α</mi><mo stretchy="false">)</mo><mo>∗</mo><mi>R</mi><mi>E</mi><mi>D</mi></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle ~PVI=&#92;sin(&#92;alpha )&#42;NIR-&#92;cos(&#92;alpha )&#42;RED}</annotation></semantics></math></span><img src="/images/wiki/_math/3580ff7b42ae34c5f1b12665e9b5ecce920f12c7.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.838ex; width:38.637ex; height:2.843ex;" alt="{\displaystyle ~PVI=\sin(\alpha )*NIR-\cos(\alpha )*RED}"></span>

где, <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle ~\alpha }"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mtext> </mtext><mi>α</mi></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle ~&#92;alpha }</annotation></semantics></math></span><img src="/images/wiki/_math/dfe167eda084d51229fd2e71fcca8b3447ae2509.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.338ex; width:2.068ex; height:1.676ex;" alt="{\displaystyle ~\alpha }"></span> - угол между почвенной линией и осью NIR

Впервые описан - Richardson and Wiegand (1977). Можем рассматриваться как обобщение DVI, с различным наклоном почвенной линии. PVI довольно чувствителен к влиянию атмосферы (Qi et al., 1994). Сравнение значений PVI для данных различных дат некорректно, если не была проведена атмосферная коррекция этих данных.

Параметры индекса:

- Перпендикулярный индекс
- Изовегетационные линии параллельны почвенной линии;
- Почвенная линия: может иметь разный наклон, проходит через начало координат;
- Возможные значения: -1..1

### <a id="Взвешенный_разностный_ВИ_(Weighted_Difference_VI,_WDVI)"></a><a id="wdvi"></a>Взвешенный разностный ВИ (Weighted Difference VI, WDVI)

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle ~WDVI=NIR-\rho *red}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mtext> </mtext><mi>W</mi><mi>D</mi><mi>V</mi><mi>I</mi><mo>=</mo><mi>N</mi><mi>I</mi><mi>R</mi><mo>−</mo><mi>ρ</mi><mo>∗</mo><mi>r</mi><mi>e</mi><mi>d</mi></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle ~WDVI=NIR-&#92;rho &#42;red}</annotation></semantics></math></span><img src="/images/wiki/_math/d4aab629fd0132626fdbb4e32c8bc5fa8f8d796c.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.838ex; width:25.582ex; height:2.676ex;" alt="{\displaystyle ~WDVI=NIR-\rho *red}"></span>

где, <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle ~\rho }"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mtext> </mtext><mi>ρ</mi></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle ~&#92;rho }</annotation></semantics></math></span><img src="/images/wiki/_math/b49963d03c1a9539aa9d9d8b72b0d2688c5f42e7.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.838ex; width:1.783ex; height:2.176ex;" alt="{\displaystyle ~\rho }"></span> - наклон почвенной линии

Впервые описан - Clevers (1988). Связан с PVI примерно так же, как IPVI связан с NDVI. WDVI это математически более простой вариант PVI, но имеет неограниченный диапазон значений. Как и PVI, WDVI очень чувствителен к атмосферному воздействию (Qi et al., 1994).

Параметры индекса:

- Перпендикулярный индекс
- Изовегетационные линии параллельны почвенной линии;
- Почвенная линия: может иметь разный наклон, проходит через начало координат;
- Возможные значения: любые

### <a id="Трансформированный_ВИ_(Transformed_VI,_TVI)"></a>Трансформированный ВИ (Transformed VI, TVI)

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle ~TVI={\sqrt {NDVI+0,5}}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mtext> </mtext><mi>T</mi><mi>V</mi><mi>I</mi><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><msqrt><mi>N</mi><mi>D</mi><mi>V</mi><mi>I</mi><mo>+</mo><mn>0</mn><mo>,</mo><mn>5</mn></msqrt></mrow></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle ~TVI={&#92;sqrt {NDVI+0,5}}}</annotation></semantics></math></span><img src="/images/wiki/_math/af24ee6d00ef75b1085273c5ca9a020fd7e5e7fe.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -1.171ex; width:23.744ex; height:3.509ex;" alt="{\displaystyle ~TVI={\sqrt {NDVI+0,5}}}"></span>

## <a id="Индексы_устойчивые_к_влиянию_почвы"></a>Индексы устойчивые к влиянию почвы

Все почвы различаются между собой. Различные почвы имеют разные спектры отражения. Как обсуждалось выше, все вегетационные индексы подразумевают, что существует почвенная линия, которая имеет один наклон в пространстве Red-NIR. Однако часто случается так, что почвы различаются очень сильно и они имеют разные угла наклона на одном и том же снимке. Таким же образом, понятие о изовегетационных линиях (параллельных или пересекающихся в точке «0») является не совсем верным, потому что изменения влажности почвы (которые идут вдоль изовегетационных линий) будут вносить ошибки в определение значения индекса. Проблема почвенного шума наиболее актуальна для тех территорий, где растительность разрежена. Эта группа индексов стремится уменьшить почвенный шум, изменяя характер поведения изовегетационных линий. Все они являются относительными, и способ, которым они пытаются уменьшить почвенный шум, это сдвиг точки, где встречаются изовегетационные линии.

ПРЕДУПРЕЖДЕНИЕ: Эти индексы уменьшают почвенный шум, ценой уменьшения динамического диапазона (dynamic range) индекса. Эти индексы немного менее чувствительны к изменению растительного покрова, чем NDVI, но более чувствительны, чем PVI, см. Qi et al. (1994).

### <a id="Почвенный_ВИ_(Soil_Adjusted_VI,_SAVI)"></a><a id="savi"></a>Почвенный ВИ (Soil Adjusted VI, SAVI)

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle ~SAVI={\frac {NIR-RED}{NIR+RED+L}}*(1+L)}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mtext> </mtext><mi>S</mi><mi>A</mi><mi>V</mi><mi>I</mi><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><mi>N</mi><mi>I</mi><mi>R</mi><mo>−</mo><mi>R</mi><mi>E</mi><mi>D</mi></mrow><mrow><mi>N</mi><mi>I</mi><mi>R</mi><mo>+</mo><mi>R</mi><mi>E</mi><mi>D</mi><mo>+</mo><mi>L</mi></mrow></mfrac></mrow><mo>∗</mo><mo stretchy="false">(</mo><mn>1</mn><mo>+</mo><mi>L</mi><mo stretchy="false">)</mo></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle ~SAVI={&#92;frac {NIR-RED}{NIR+RED+L}}&#42;(1+L)}</annotation></semantics></math></span><img src="/images/wiki/_math/840029dce6573e233cecac19e13349465ad28552.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.005ex; width:38.033ex; height:5.343ex;" alt="{\displaystyle ~SAVI={\frac {NIR-RED}{NIR+RED+L}}*(1+L)}"></span>

где, L = \[0;1\], L = 0 для наибольшего индекса облиствения, L = 1 для наименьшего, оптимальное значение L = 0.5

L+1 - множительный фактор, присутствующий в SAVI и MSAVI и приводящий к тому, что их значения варьируют от –1 до 1, введен для того, чтобы свести эти индексу к виду NDVI при L, стремящемся к 0

Введен Huete в 1988 году. Индекс представляет из себя нечто среднее между относительными и перпендикулярными индексами. Изовегетационные линии не являются параллельными и не сходятся в одной точке. Исходно формулировка индекса была основата на измерении отражения хлопка и пастбищной травы на темной и светлой почвах, и эмпирическом уточнении фактора L, до тех пор, пока индекс не начинал выдавать одинаковый результат для разных типов почв. В результате получился относительный индекс, где точка пересечения изолиний не является точкой «0». Точка пересечения должна находиться в квадранте отрицательных значений в Red и NIR, что приводит к тому, что изовегетационные линии являются более параллельными в области положительных Red и NIR, чем в случае RVI, NDVI и IPVI. Huete (1988) представил теоретические основы для этого индекса, построенные на простом излучательном переносе (radiative transfer), что делает этот индекс одним из самых теоретически обоснованых. С другой стороны, теоретические вычисления дают существенно различающийся корректирующий фактор L для LAI = 1 (0.5) вместо эмпирически найденного (0.75). Показано, что корректирующий фактор может варьировать от 0 для очень плотных областей, до 1 для очень разреженных областей. В большинстве приложений, для промежуточных плотностей растительности используется стандартное значение 0.5.

Параметры индекса:

- Относительный индекс;
- Изовегетационные линии сходятся в квадранте отрицательных значений Red и NIR;
- Почвенная линия имеет наклон 1 и проходит через точку «0»;
- Возможные значения: –1..1.

### <a id="Трансформированный_почвенный_ВИ_(Transformed_Soil_Adjusted_VI,_TSAVI)"></a><a id="tsavi"></a>Трансформированный почвенный ВИ (Transformed Soil Adjusted VI, TSAVI)

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle ~TSAVI={\frac {s*(NIR-s*RED-a)}{(a*NIR+RED-a*s+X*(1+s^{2}))}}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mtext> </mtext><mi>T</mi><mi>S</mi><mi>A</mi><mi>V</mi><mi>I</mi><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><mi>s</mi><mo>∗</mo><mo stretchy="false">(</mo><mi>N</mi><mi>I</mi><mi>R</mi><mo>−</mo><mi>s</mi><mo>∗</mo><mi>R</mi><mi>E</mi><mi>D</mi><mo>−</mo><mi>a</mi><mo stretchy="false">)</mo></mrow><mrow><mo stretchy="false">(</mo><mi>a</mi><mo>∗</mo><mi>N</mi><mi>I</mi><mi>R</mi><mo>+</mo><mi>R</mi><mi>E</mi><mi>D</mi><mo>−</mo><mi>a</mi><mo>∗</mo><mi>s</mi><mo>+</mo><mi>X</mi><mo>∗</mo><mo stretchy="false">(</mo><mn>1</mn><mo>+</mo><msup><mi>s</mi><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msup><mo stretchy="false">)</mo><mo stretchy="false">)</mo></mrow></mfrac></mrow></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle ~TSAVI={&#92;frac {s&#42;(NIR-s&#42;RED-a)}{(a&#42;NIR+RED-a&#42;s+X&#42;(1+s^{2}))}}}</annotation></semantics></math></span><img src="/images/wiki/_math/fde802edaed258017fabb749a8cbbcd3d8b67ac0.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.671ex; width:53.218ex; height:6.509ex;" alt="{\displaystyle ~TSAVI={\frac {s*(NIR-s*RED-a)}{(a*NIR+RED-a*s+X*(1+s^{2}))}}}"></span>

где, a - координата пересечения почвенной линии с осью NIR, s - наклон почвенной линии, X - коэффициент коррекции, для уменьшения почвенного шума, (в оригинальной статье X=0.08)

TSAVI - Transformed Soil Adjusted Vegetation Index трансформированный корректированный почвенный индекс растительности, разработанный Baret et al. (1989) и Baret and Guyot (1991). Этот индекс предполагает, что почвенная линия может иметь произвольный наклон и пересечение с осью координат , и позволяет использование этих величин для уточнения вегетационного индекса. Это могло быть хорошим способом избежать неопределенности в выборе фактора L в SAVI, если бы не необходимость введения дополнительного параметра. Параметр «Х» введен для «коректировки для уменьшения фонового почвенного влияния». В авторской статье этот фактор указан как 0.08. Точка пересечения изовегетационных линий лежит между точкой 0 и точкой, используемой в индексе SAVI для L=0.5.

Параметры индекса:

- Относительный индекс;
- Изовегетационные линии сходятся в квадранте отрицательных значений Red и NIR;
- Почвенная линия имеет произвольный наклон и точку пересечения;
- Возможные значения: –1..1

### <a id="Модифицированный_почвенный_ВИ_(Modified_Soil_Adjusted_VI,_MSAVI)"></a><a id="msavi"></a>Модифицированный почвенный ВИ (Modified Soil Adjusted VI, MSAVI)

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle ~SAVI={\frac {(NIR-RED)}{(NIR+RED-L)}}*(1+L)}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mtext> </mtext><mi>S</mi><mi>A</mi><mi>V</mi><mi>I</mi><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><mo stretchy="false">(</mo><mi>N</mi><mi>I</mi><mi>R</mi><mo>−</mo><mi>R</mi><mi>E</mi><mi>D</mi><mo stretchy="false">)</mo></mrow><mrow><mo stretchy="false">(</mo><mi>N</mi><mi>I</mi><mi>R</mi><mo>+</mo><mi>R</mi><mi>E</mi><mi>D</mi><mo>−</mo><mi>L</mi><mo stretchy="false">)</mo></mrow></mfrac></mrow><mo>∗</mo><mo stretchy="false">(</mo><mn>1</mn><mo>+</mo><mi>L</mi><mo stretchy="false">)</mo></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle ~SAVI={&#92;frac {(NIR-RED)}{(NIR+RED-L)}}&#42;(1+L)}</annotation></semantics></math></span><img src="/images/wiki/_math/1db1ce8f2df0201111c27d2982ff8fe20eacf9ac.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.671ex; width:39.842ex; height:6.509ex;" alt="{\displaystyle ~SAVI={\frac {(NIR-RED)}{(NIR+RED-L)}}*(1+L)}"></span>

где, <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle ~L=1-2*s*NDVI*WDVI}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mtext> </mtext><mi>L</mi><mo>=</mo><mn>1</mn><mo>−</mo><mn>2</mn><mo>∗</mo><mi>s</mi><mo>∗</mo><mi>N</mi><mi>D</mi><mi>V</mi><mi>I</mi><mo>∗</mo><mi>W</mi><mi>D</mi><mi>V</mi><mi>I</mi></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle ~L=1-2&#42;s&#42;NDVI&#42;WDVI}</annotation></semantics></math></span><img src="/images/wiki/_math/3734bbdbd9ebf7a68f637b7e54d346f6c46d39a5.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.505ex; width:32.367ex; height:2.343ex;" alt="{\displaystyle ~L=1-2*s*NDVI*WDVI}"></span>

MSAVI – Modified Soil Adjusted Vegetation Index, модифицированный корректированный почвенный индекс, разработанный Qi et al. (1994). Как сказано выше, корректирующий фактор L для индекса SAVI зависит от наблюдаемого растительного покрова, что ведет к замкнутому кругу – мы должны узнавать состояние вегетативного покрова перед вычислением индекса, который должен описать нам растительность. Основная идея MSAVI была в том, чтобы найти изменяющийся корректировочный фактор L. В этом индексе используется корректировочный фактор, полученный в результате вычисления NDVI и WDVI. Это приводит к тому, что изовегетационные линии не сходятся в одной точке.

Параметры индекса:

- Относительный индекс;
- Изовегетационные линии пересекают почвенную линию в разных точках;
- Почвенная линия может иметь произвольный наклон и проходит через точку «0»;
- Возможные значения: –1..1

### <a id="Модифицированный_почвенный_ВИ_-_2_(Modified_Soil_Adjusted_VI_-_2,_MSAVI2)"></a><a id="msavi2"></a>Модифицированный почвенный ВИ - 2 (Modified Soil Adjusted VI - 2, MSAVI2)

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle ~SAVI={\frac {(NIR-RED)}{(NIR+RED-L)}}*(1+L)}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mtext> </mtext><mi>S</mi><mi>A</mi><mi>V</mi><mi>I</mi><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><mo stretchy="false">(</mo><mi>N</mi><mi>I</mi><mi>R</mi><mo>−</mo><mi>R</mi><mi>E</mi><mi>D</mi><mo stretchy="false">)</mo></mrow><mrow><mo stretchy="false">(</mo><mi>N</mi><mi>I</mi><mi>R</mi><mo>+</mo><mi>R</mi><mi>E</mi><mi>D</mi><mo>−</mo><mi>L</mi><mo stretchy="false">)</mo></mrow></mfrac></mrow><mo>∗</mo><mo stretchy="false">(</mo><mn>1</mn><mo>+</mo><mi>L</mi><mo stretchy="false">)</mo></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle ~SAVI={&#92;frac {(NIR-RED)}{(NIR+RED-L)}}&#42;(1+L)}</annotation></semantics></math></span><img src="/images/wiki/_math/1db1ce8f2df0201111c27d2982ff8fe20eacf9ac.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.671ex; width:39.842ex; height:6.509ex;" alt="{\displaystyle ~SAVI={\frac {(NIR-RED)}{(NIR+RED-L)}}*(1+L)}"></span>

где, <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle ~L=1-{\frac {2*NIR+1-{\sqrt {(2*NIR+1)^{2}-8*(NIR*RED)}}}{2}}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mtext> </mtext><mi>L</mi><mo>=</mo><mn>1</mn><mo>−</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><mn>2</mn><mo>∗</mo><mi>N</mi><mi>I</mi><mi>R</mi><mo>+</mo><mn>1</mn><mo>−</mo><mrow class="MJX-TeXAtom-ORD"><msqrt><mo stretchy="false">(</mo><mn>2</mn><mo>∗</mo><mi>N</mi><mi>I</mi><mi>R</mi><mo>+</mo><mn>1</mn><msup><mo stretchy="false">)</mo><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msup><mo>−</mo><mn>8</mn><mo>∗</mo><mo stretchy="false">(</mo><mi>N</mi><mi>I</mi><mi>R</mi><mo>∗</mo><mi>R</mi><mi>E</mi><mi>D</mi><mo stretchy="false">)</mo></msqrt></mrow></mrow><mn>2</mn></mfrac></mrow></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle ~L=1-{&#92;frac {2&#42;NIR+1-{&#92;sqrt {(2&#42;NIR+1)^{2}-8&#42;(NIR&#42;RED)}}}{2}}}</annotation></semantics></math></span><img src="/images/wiki/_math/ba6bf86f3179f92de00380808f11dd61210079d9.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -1.838ex; width:63.512ex; height:6.176ex;" alt="{\displaystyle ~L=1-{\frac {2*NIR+1-{\sqrt {(2*NIR+1)^{2}-8*(NIR*RED)}}}{2}}}"></span>

MSAVI2 – это второй модифицированный почвенный индекс, разработанный Qi et al. (1994), как рекурсивный вариант MSAVI. При его вычислении используется итеративный процесс, и 1-MSAVI(n-1) подставляется вместо фактора L в формулу подсчета MSAVI(n). Этот процесс повторяется до тех пор, пока не будет выполнено условие MSAVI(n-1)=MSAVI(n). Вычисление WDVI и NDVI и нахождение почвенной линии теперь не нужно.

Параметры индекса:

- Относительный индекс;
- Изовегетационные линии пересекают почвенную линию в разных точках;
- Почвенная линия может иметь произвольный наклон и проходит через точку «0»;
- Возможные значения: –1..1

## <a id="Индексы_устойчивые_к_влиянию_атмосферы"></a>Индексы устойчивые к влиянию атмосферы

Состояние атмосферы все время изменятся. Воздушная прослойка поглощает некоторое количество света, проходящее через нее, а также рассеивает его, благодаря взвешенным аэрозолям. Атмосфера может изменяться очень сильно на протяжении одной сцены, особенно на территории с высоким рельефом. Это изменяет количество света, попадающее на приборы, и может вызвать ошибки в вычислении индексов. Особенно сильно эта проблема сказывается на сравнении результатов полученных в разное время. Следующие индексы пытаются решить эту проблему без применения специальной атмосферной коррекции. ВНИМАНИЕ: Эти индексы достигают уменьшения чувствительности к влиянию атмосферу ценой уменьшения динамического диапазона. В целом, они менее чувствительны к изменению растительного покрова чем NDVI. Если растительность невысока, они подвержены сильному влиянию почвенного слоя. (См. Qi et al. (1994) для обсуждения).

### <a id="Индекс_глобального_мониторинга_окружающей_среды_(Global_Environmental_Monitoring_Index,_GEMI)"></a><a id="gemi"></a>Индекс глобального мониторинга окружающей среды (Global Environmental Monitoring Index, GEMI)

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle ~GEMI=E*(1-0,25*E)-{\frac {RED-0,125}{1-RED}}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mtext> </mtext><mi>G</mi><mi>E</mi><mi>M</mi><mi>I</mi><mo>=</mo><mi>E</mi><mo>∗</mo><mo stretchy="false">(</mo><mn>1</mn><mo>−</mo><mn>0</mn><mo>,</mo><mn>25</mn><mo>∗</mo><mi>E</mi><mo stretchy="false">)</mo><mo>−</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><mi>R</mi><mi>E</mi><mi>D</mi><mo>−</mo><mn>0</mn><mo>,</mo><mn>125</mn></mrow><mrow><mn>1</mn><mo>−</mo><mi>R</mi><mi>E</mi><mi>D</mi></mrow></mfrac></mrow></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle ~GEMI=E&#42;(1-0,25&#42;E)-{&#92;frac {RED-0,125}{1-RED}}}</annotation></semantics></math></span><img src="/images/wiki/_math/30ace2461af58223282aa56ec992f6f92fa6ccb2.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.005ex; width:46.834ex; height:5.509ex;" alt="{\displaystyle ~GEMI=E*(1-0,25*E)-{\frac {RED-0,125}{1-RED}}}"></span>

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle ~E={\frac {2*(NIR^{2}-RED^{2})+1,5*NIR+0,5*RED}{NIR+RED+0,5}}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mtext> </mtext><mi>E</mi><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><mn>2</mn><mo>∗</mo><mo stretchy="false">(</mo><mi>N</mi><mi>I</mi><msup><mi>R</mi><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msup><mo>−</mo><mi>R</mi><mi>E</mi><msup><mi>D</mi><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msup><mo stretchy="false">)</mo><mo>+</mo><mn>1</mn><mo>,</mo><mn>5</mn><mo>∗</mo><mi>N</mi><mi>I</mi><mi>R</mi><mo>+</mo><mn>0</mn><mo>,</mo><mn>5</mn><mo>∗</mo><mi>R</mi><mi>E</mi><mi>D</mi></mrow><mrow><mi>N</mi><mi>I</mi><mi>R</mi><mo>+</mo><mi>R</mi><mi>E</mi><mi>D</mi><mo>+</mo><mn>0</mn><mo>,</mo><mn>5</mn></mrow></mfrac></mrow></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle ~E={&#92;frac {2&#42;(NIR^{2}-RED^{2})+1,5&#42;NIR+0,5&#42;RED}{NIR+RED+0,5}}}</annotation></semantics></math></span><img src="/images/wiki/_math/c97a96105e58b74996bdd0a13312938ea8bd3e64.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.338ex; width:54.121ex; height:6.343ex;" alt="{\displaystyle ~E={\frac {2*(NIR^{2}-RED^{2})+1,5*NIR+0,5*RED}{NIR+RED+0,5}}}"></span>

GEMI – Global Environmental Monitoring Index, индекс глобального мониторинга окружающей среды, разработанный Pinty and Verstraete (1991). Они пытались избежать необходимости проводить детальную атмосферную коррекцию путем конструирования общего набора атмосферной коррекции для вегетативного индекса. Авторы не привели подробной аргументации этого индекса, кроме того, что опытным путем установили его нечувствительность к атмосферному влиянию. Leprieur et al. (1994) утверждают, что этот индекс превосходит другие, однако A. Chehbouni (между прочим, он был четвертым автором этой статьи) показал некоторые примеры с использованием реальных данных (в статье использовалась модель), которые явно противоречат Leprieur et al. (1994). Qi et al. (1994) показал случаи явных ошибок GEMI из-за почвенного шума при низком растительном покрове. Сейчас проводится множество исследований этого индекса и заключение делать еще рано.

Параметры индекса:

- Нелинейный индекс;
- Сложные вегетационные изолинии;
- Возможные значения: 0..1

### <a id="ВИ_устойчивый_ко_влиянию_атмосферы_(Atmospherically_Resistant_VI,_ARVI)"></a><a id="arvi"></a>ВИ устойчивый ко влиянию атмосферы (Atmospherically Resistant VI, ARVI)

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle ~ARVI={\frac {NIR-Rb}{NIR+Rb}}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mtext> </mtext><mi>A</mi><mi>R</mi><mi>V</mi><mi>I</mi><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><mi>N</mi><mi>I</mi><mi>R</mi><mo>−</mo><mi>R</mi><mi>b</mi></mrow><mrow><mi>N</mi><mi>I</mi><mi>R</mi><mo>+</mo><mi>R</mi><mi>b</mi></mrow></mfrac></mrow></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle ~ARVI={&#92;frac {NIR-Rb}{NIR+Rb}}}</annotation></semantics></math></span><img src="/images/wiki/_math/61e689e4e83db5075281a7c3b342a17351eb0ea7.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.171ex; width:21.583ex; height:5.676ex;" alt="{\displaystyle ~ARVI={\frac {NIR-Rb}{NIR+Rb}}}"></span>

где, <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle ~Rb=RED-a*(RED-BLUE)}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mtext> </mtext><mi>R</mi><mi>b</mi><mo>=</mo><mi>R</mi><mi>E</mi><mi>D</mi><mo>−</mo><mi>a</mi><mo>∗</mo><mo stretchy="false">(</mo><mi>R</mi><mi>E</mi><mi>D</mi><mo>−</mo><mi>B</mi><mi>L</mi><mi>U</mi><mi>E</mi><mo stretchy="false">)</mo></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle ~Rb=RED-a&#42;(RED-BLUE)}</annotation></semantics></math></span><img src="/images/wiki/_math/6097c5478e687ee3569bc2bd1d3299bc7400407a.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.838ex; width:35.188ex; height:2.843ex;" alt="{\displaystyle ~Rb=RED-a*(RED-BLUE)}"></span>, как правило, a=1, при малом покрытии растительности и неизвестном типе атмосферы a=0.5 \[23\]

Первый атмосфероустойчивый вегетационный индекс, введенный Kaufman and Tanre (1992).

Kaufman и Tanre (1994) также предложили провести такую замену и в индексе SAVI, получив индекс SARVI (атмосфероустойчивый скорректированный почвенный вегетативный индекс, Soil adjusted Atmospherically Resistant Vegetation Index).

Qi et al. (1994) предложил сделать эту же замену и в индексе MSAVI2, получив в результате ASVI (Atmosphere-Soil-Vegetation Index, атмосферно-почвенный вегетационный индекс). Очевидно, эту замену можно произвести и для индексов MSAVI или TSAVI. Qi et al. (1994) показал, что этот класс индексов немного более чувствителен к изменению растительного покрова чем GEMI, и немного менее чувствителен к почвенному и атмосферному шуму чем GEMI, если растительность средняя или высокая. Устойчивость к атмосферному и почвенному шуму резко падает, если растительный покров низкий.

Параметры индекса:

- Относительный индекс;
- Изовегетационные линии ведут себя как в исходных индексах;
- Почвенные линии ведут себя как в исходных индексах;
- Возможные значения: –1..1

### <a id="Почвенный_ВИ_устойчивый_ко_влиянию_атмосферы_(Soil_Adjusted_and_Atmospherically_Resistant_VI,_SARVI)"></a><a id="sarvi"></a>Почвенный ВИ устойчивый ко влиянию атмосферы (Soil Adjusted and Atmospherically Resistant VI, SARVI)

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle ~SARVI={\frac {NIR-Rb}{NIR+Rb}}*(1+L)}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mtext> </mtext><mi>S</mi><mi>A</mi><mi>R</mi><mi>V</mi><mi>I</mi><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><mi>N</mi><mi>I</mi><mi>R</mi><mo>−</mo><mi>R</mi><mi>b</mi></mrow><mrow><mi>N</mi><mi>I</mi><mi>R</mi><mo>+</mo><mi>R</mi><mi>b</mi></mrow></mfrac></mrow><mo>∗</mo><mo stretchy="false">(</mo><mn>1</mn><mo>+</mo><mi>L</mi><mo stretchy="false">)</mo></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle ~SARVI={&#92;frac {NIR-Rb}{NIR+Rb}}&#42;(1+L)}</annotation></semantics></math></span><img src="/images/wiki/_math/d4b93688419b97aade3c0b2ef8c8aee7019ab6f5.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.171ex; width:32.672ex; height:5.676ex;" alt="{\displaystyle ~SARVI={\frac {NIR-Rb}{NIR+Rb}}*(1+L)}"></span>

### <a id="ВИ_зелености_(Green_VI,_GVI)"></a><a id="gvi"></a>ВИ зелености (Green VI, GVI)

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle ~GVI=-0,29*MSS4-0,56*MSS5+0,6*MSS6+0,49*MSS7;}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mtext> </mtext><mi>G</mi><mi>V</mi><mi>I</mi><mo>=</mo><mo>−</mo><mn>0</mn><mo>,</mo><mn>29</mn><mo>∗</mo><mi>M</mi><mi>S</mi><mi>S</mi><mn>4</mn><mo>−</mo><mn>0</mn><mo>,</mo><mn>56</mn><mo>∗</mo><mi>M</mi><mi>S</mi><mi>S</mi><mn>5</mn><mo>+</mo><mn>0</mn><mo>,</mo><mn>6</mn><mo>∗</mo><mi>M</mi><mi>S</mi><mi>S</mi><mn>6</mn><mo>+</mo><mn>0</mn><mo>,</mo><mn>49</mn><mo>∗</mo><mi>M</mi><mi>S</mi><mi>S</mi><mn>7</mn><mo>;</mo></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle ~GVI=-0,29&#42;MSS4-0,56&#42;MSS5+0,6&#42;MSS6+0,49&#42;MSS7;}</annotation></semantics></math></span><img src="/images/wiki/_math/6480de3ec7fc8fd0ae0f1a2c30809fe9a94474fb.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:71.555ex; height:2.509ex;" alt="{\displaystyle ~GVI=-0,29*MSS4-0,56*MSS5+0,6*MSS6+0,49*MSS7;}"></span> <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle ~GVI=-0,2848*TM1-0,2435*TM2-0,5436*TM3+0,7243*TM4+0,0840*TM5-0,1800*TM7}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mtext> </mtext><mi>G</mi><mi>V</mi><mi>I</mi><mo>=</mo><mo>−</mo><mn>0</mn><mo>,</mo><mn>2848</mn><mo>∗</mo><mi>T</mi><mi>M</mi><mn>1</mn><mo>−</mo><mn>0</mn><mo>,</mo><mn>2435</mn><mo>∗</mo><mi>T</mi><mi>M</mi><mn>2</mn><mo>−</mo><mn>0</mn><mo>,</mo><mn>5436</mn><mo>∗</mo><mi>T</mi><mi>M</mi><mn>3</mn><mo>+</mo><mn>0</mn><mo>,</mo><mn>7243</mn><mo>∗</mo><mi>T</mi><mi>M</mi><mn>4</mn><mo>+</mo><mn>0</mn><mo>,</mo><mn>0840</mn><mo>∗</mo><mi>T</mi><mi>M</mi><mn>5</mn><mo>−</mo><mn>0</mn><mo>,</mo><mn>1800</mn><mo>∗</mo><mi>T</mi><mi>M</mi><mn>7</mn></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle ~GVI=-0,2848&#42;TM1-0,2435&#42;TM2-0,5436&#42;TM3+0,7243&#42;TM4+0,0840&#42;TM5-0,1800&#42;TM7}</annotation></semantics></math></span><img src="/images/wiki/_math/7158b93f96e3f7b4368701e2a16cb71e98cd9054.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:110.166ex; height:2.509ex;" alt="{\displaystyle ~GVI=-0,2848*TM1-0,2435*TM2-0,5436*TM3+0,7243*TM4+0,0840*TM5-0,1800*TM7}"></span>

где MSSn - в n канале сенсора MSS, аналогично для TM

Существует несколько GVI. В их основе лежит использование двух или более участков открытой почвы для построения почвенной линии, затем используется ортогонализация Грама-Шмидта (Gram-Schmidt orthogonalization), для нахождения «зеленой» линии ("greenness" line), которая проходит через точку 100%(очень обильного) растительного покрова, и является перпендикуляром к почвенной линии. Расстояние в пикселях спектрального пространства от почвенной линии вдоль по «зеленой» оси это и есть значение индекса. PVI это 2-х канальная версия индекса, Kauth and Thomas (1976) разработали 4-х канальный вариант индекса для MSS снимков, Crist and Cicone (1984) создали 6 канальный вариант для TM, и Jackson (1983) описал как создать n-канальную версию.

Параметры индекса:

- Перпендикулярный вегетационный индекс использующий n каналов;
- Изовегетационные линии параллельны почвенной линии;
- Почвенная линия может иметь произвольный наклон n-мерном пространстве;
- Возможные значения: –1..1

## <a id=".D0.9B.D0.B8.D1.82.D0.B5.D1.80.D0.B0.D1.82.D1.83.D1.80.D0.B0:"></a><a id="Литература:"></a>Литература:

1. Baret, F., Guyot, G., and Major, D. (1989) "TSAVI: A vegetation index which minimizes soil brightness effects on LAI or APAR estimation," in 12th Canadian Symposium on Remote Sensing and IGARSS 1990, Vancouver, Canada, July\`10-14.
2. Baret, F. and Guyot, G. (1881) "Potentials and limits of vegetation indices for LAI and APAR assessment, Remote Sensing of Environment, vol. 35, pp. 161-173.
3. Clevers, J. G. P. W. (1988) "The derivation of a simplified reflectance model for the estimation of leaf area index, Remote Sensing of Environment, vol 35., pp. 53-70.
4. Crippen, R. E. (1990) "Calculating the Vegetation Index Faster," Remote Sensing of Environment, vol 34., pp. 71-73.
5. Crist, E. P. and Cicone, R. C. (1984) "Application of the tasseled cap concept to simulated thematic mapper data," Photogrammetric Engineering and Remote Sensing, vol. 50, pp. 343-352.
6. Elvidge, C. D. and Lyon, R. J. P. (1985) "Influence of rock-soil spectral variation on the assessment of green biomass," Remote Sensing of Environment, vol. 17, pp. 265-269.
7. Huete, A. R., Jackson, R. D., and Post, D. F. (1985) "Spectral response of a plant canopy with different soil backgrounds, Remote Sensing of Environment, vol. 17,, pp.37-53.
8. Huete, A. R. (1988) "A Soil-Adjusted Vegetation Index (SAVI)," Remote Sensing of Environment, vol. 25, pp. 295-309.
9. Jackson, R. D. (1983) "Spectral indices in n-space," Remote Sensing of Environment, vol. 13, pp. 409-421.
10. Jordan, C. F. (1969) "Derivation of leaf area index from quality of light on the forest floor," Ecology, vol. 50, pp. 663-666.
11. Kaufman, Y. J., Tanre, D. (1992) "Atmospherically resistant vegetation index (ARVI) for EOS-MODIS, in Proc. IEEE Int. Geosci. and Remote Sensing Symp. '92\_, IEEE, New York, 261-270.
12. Kauth, R. J. and Thomas, G.S. (1976) "The tasseled cap--A graphic description of the spectral-temporal development of agricultural crops as seen by Landsat," Proceedings of the Symposium on Machine
13. Processing of Remotely Sensed Data, Purdue University, West Lafayette, Indiana, pp. 41-51
14. Kriegler, F. J., Malila, W. A., Nalepka, R. F., and Richardson, W. (1969) "Preprocessing transformations and their effects on multispectral recognition, in \_Proceedings of the Sixth International Symposium on Remote Sensing of Environment, University of Michigan, Ann Arbor, MI, pp.97-131.
15. Leprieur, C., Verstraete, M.M., Pinty, B., Chehbouni, A. (1994) "NOAA/AVHRR Vegetation Indices: Suitability for Monitoring Fractional Vegetation Cover of the Terrestrial Biosphere," in Proc. of Physical Measurements and Signatures in Remote Sensing, ISPRS, 1103-1110.
16. Lillesand, T. M. and Kiefer, R. W. (1987) Remote Sensing and Image Interpretation, 2nd edition, John Wiley and Sons, New York, Chichester, Brisbane, Toronto, Singapore, 721 p.
17. Pinty, B. and Verstraete, M. M. (1991) "GEMI: A Non-Linear Index to Monitor Global Vegetation from Satellites," Vegetation, vol. 101, 15-20.
18. Qi, J., Chehbouni, A., Huete, A. R., and Kerr, Y. H. (1994) "Modified Soil Adjusted Vegetation Index (MSAVI)," Remote Sensing of Environment, vol. 48, pp. 119-126.
19. Qi, J., Kerr, Y., and Chehbouni, A. (1994) "External Factor Consideration in Vegetation Index Development," in Proc. of Physical Measurements and Signatures in Remote Sensing, ISPRS, 723-730.
20. Richardson, A. J. and Everitt, J. H. (1992) "Using spectra vegetation indices to estimate rangeland productivity, Geocarto International, vol. 1, pp. 63-69.
21. Richardson, A. J. and Wiegand, C. L. (1977) "Distinguishing vegetation from soil background information," Photogrammetric Engineering and Remote Sensing, vol. 43, pp. 1541-1552.
22. Rouse, J. W., Haas, R. H., Schell, J. A., and Deering, D. W. (1973) "Monitoring vegetation systems in the great plains with ERTS," \_Third ERTS Symposium, NASA SP-351, vol. 1, pp.309-317.

**В статье использованы материалы Terril Ray (A FAQ on Vegetation in Remote Sensing)**

## <a id="Ссылки_по_теме"></a>Ссылки по теме

- [Вегетационные индексы и их определение](/qa/vi/)
- [NDVI - теория и практика](/qa/ndvi/)
