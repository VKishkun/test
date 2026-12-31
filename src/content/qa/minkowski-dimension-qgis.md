---
title: 'Расчёт фрактальной размерности Минковского для векторных объектов в QGIS'
ann: 'Фрактальная размерность Минковского, применение подобных фрактальных размерностей в географии, описание QGIS модуля для расчета размерности Минковского для векторных объектов.'
created: 2015-12-20
authors:
  - name: 'Эдуард Казаков'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=16669'
forumThread: 20341
---

В географических исследованиях время от времени обращаются к оценке фрактальных размерностей изучаемых объектов, предпринимаются попытки интерпретировать различные значения этих фрактальных размерностей, сравнивать их между собой. В этой статье кратко рассмотрена сущность вычисления размерности Минковского, приведены примеры применения фрактальных размерностей в географии, а также представлен простой QGIS-модуль, позволяющий произвести оценку размерности Минковского для объектов из любого набора линейных векторных геоданных.

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Фрактальная размерность Минковского](#Фрактальная_размерность_Минковского)
- [2 Примеры применения фрактальных размерностей в географии](#Примеры_применения_фрактальных_размерностей_в_географии)
- [3 QGIS-модуль для вычисления размерности Минковского](#QGIS-модуль_для_вычисления_размерности_Минковского)
  - [3.1 Общая информация](#Общая_информация)
  - [3.2 Описание](#Описание)
  - [3.3 Пример использования](#Пример_использования)
- [4 См. также](#См._также)
- [5 Литература](#Литература)

## <a id="Фрактальная_размерность_Минковского"></a>Фрактальная размерность Минковского

Понятие пространственной размерности (в т.ч. фрактальной) корректно толкуется только с использованием математической терминологии и не имеет простого интуитивного описания. Подробную информацию можно найти в соответствующих трудах \[1\]. Говоря о фрактальной размерности, можно грубо определить, что она характеризует геометрическую *сложность* пространственного объекта \[2\]. Существует ряд методов и подходов к определению (и трактованию) фрактальных размерностей, среди которых, благодаря относительной простоте определения и распространенности, выделяется **размерность Минковского**, также известная как **Minsowki-Bouligand dimension** или **box-counting dimension** \[3, раздел 5.1\]. Технически её вычисление сводится к следующей процедуре:

- Объект покрывается квадратной сеткой с ячейками известного размера
- Подсчитывается количество ячеек, которые оказались содержащими фрагмент исследуемого объекта. Сохраняется пара значений "размер (длина стороны) ячейки" - "количество ячеек содержащих объект".
- Сетка детализируется - т.е. размер ячеек уменьшается, и, соответственно, количество ячеек, содержащих объект, увеличивается. Сохраняется новая пара значений.
- Процедура детализации повторяется многократно.

В качестве примера посчитаем количество квадратов и их размеры для какого-нибудь полигона. Получим два следующих ряда:

```
Размеры ячеек (e): [200000, 195365, 190731, 186097, 181463, 176829, 172195, 167560, 162926, 158292, 153658, 149024, 144390, 139756, 135121, 130487, 125853, 121219, 116585, 111951, 107317, 102682, 98048, 93414, 88780, 84146, 79512, 74878, 70243, 65609, 60975, 56341, 51707, 47073, 42439, 37804, 33170, 28536, 23902, 19268, 14634, 10000]

Количество содержащих объект ячеек(N): [44, 44, 43, 41, 44, 46, 49, 48, 52, 52, 54, 58, 59, 62, 62, 67, 64, 74, 77, 76, 87, 88, 96, 90, 106, 111, 120, 122, 143, 149, 158, 181, 192, 217, 242, 276, 333, 380, 458, 584, 799, 1223]
```

Согласно методу вычисления размерности Минковского, её значение будет равно угловому коэффициенту линии регрессии, построенной на плоскости по рядам значений log(N) и log(1/e). Без графических построений такая задача решается, к примеру, с использованием [NumPy](http://www.numpy.org/). Но для наглядности изобразим:

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/minkowski-dimension-qgis/MinkowskyDimCalculatorRegressionLine.png" class="image"><img alt="" src="/images/wiki/minkowski-dimension-qgis/MinkowskyDimCalculatorRegressionLine.png" decoding="async" width="600" height="448" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/minkowski-dimension-qgis/MinkowskyDimCalculatorRegressionLine.png" class="internal" title="Увеличить"></a></div>График и линия регрессии</div></div></div>

Искомая размерность составила 1.14523476825017.

## <a id="Примеры_применения_фрактальных_размерностей_в_географии"></a>Примеры применения фрактальных размерностей в географии

Вместе с развитием теоретических основ фрактальной геометрии естественным образом возникали попытки их применения в естественных науках - геологии, географии, биологии и других. Сегодня можно найти немало статей и даже больших книг \[4,5\], посвященных различным аспектам географической интерпретации фракталов.

В урбанистике исследователи часто пытаются связать различные аспекты городского пространства с фрактальной размерностью контуров города и её изменениями во времени. Вот, к примеру, фрактальная размерность крупных городов мира \[6\]:

<div class="thumb tnone"><div class="thumbinner" style="width:402px;"><a href="/images/wiki/minkowski-dimension-qgis/MinkowskyDimCalculator_cities.png" class="image"><img alt="" src="/images/wiki/minkowski-dimension-qgis/MinkowskyDimCalculator_cities.png" decoding="async" width="400" height="513" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/minkowski-dimension-qgis/MinkowskyDimCalculator_cities.png" class="internal" title="Увеличить"></a></div>Фрактальная размерность крупных городов мира [6]</div></div></div>

Авторы оценивают фрактальные размерности в совокупности с большим набором социально-экономических показателей развития города, таких как ИРЧП, обеспеченность населения автотранспортом, динамика численности населения и других.

Множество работ в области урбанистики посвящено фрактальным исследованиям транспортных сетей \[7\], границ городов, в том числе и с использованием размерности Минковского \[8\], и других аспектов \[9\].

Широкий интерес к фракталам обнаруживается и в области гидрологии. Оценка фрактальных характеристик речных систем позволяет расширить понимание их генезиса и спрогнозировать дальнейшую динамику развития, а также оценить взаимосвязь различных геометрических и гидродинамических параметров рек \[10, 11, 12, 13\].

На этой карте отображено распределение величины фрактальной размерности речных систем по территории Северной Евразии \[14\]

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/minkowski-dimension-qgis/MinkowskyDimCalculator_river_map.png" class="image"><img alt="" src="/images/wiki/minkowski-dimension-qgis/MinkowskyDimCalculator_river_map.png" decoding="async" width="700" height="462" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/minkowski-dimension-qgis/MinkowskyDimCalculator_river_map.png" class="internal" title="Увеличить"></a></div>Фрактальная размерность речных систем Северной Евразии [14]</div></div></div>

Автор отмечает связь между фрактальной размерностью и высотой речного водосбора, глубиной вреза речной сети, а также с увлажненностью территории.

Подобные исследования можно найти в решениях задач ландшафтоведения \[15\], геоботаники \[16\], физической географии \[17\], экологии \[18\] и многих других.

## <a id="QGIS-модуль_для_вычисления_размерности_Минковского"></a>QGIS-модуль для вычисления размерности Минковского

### <a id="Общая_информация"></a>Общая информация

Разработанный простой модуль позволяет вычислить размерность Минковского для объектов из наборов векторных геоданных с линейным типом геометрии. Не требует дополнительных библиотек, распространяется по лицензии [GNU GPL v2](http://www.gnu.org/licenses/old-licenses/gpl-2.0.html), поддерживается версиями QGIS от 2.0 и выше.

Для установки модуля достаточно загрузить архив и распаковать его содержимое как директорию в \<home dir\>/.qgis2/python/plugins/

Например, в Windows это может быть папка C:/users/silent/.qgis2/python/plugins/minkowskiDimCalculator/

В Linux: /home/silent/.qgis2/python/plugins/minkowskiDimCalculator/

[Модуль в репозитории QGIS](http://plugins.qgis.org/plugins/minkowskiDimCalculator/)

[GitHub](https://github.com/silenteddie/minkowskiDimCalculator)

### <a id="Описание"></a>Описание

Основным результатом работы модуля является создание нового (или перезапись существующего) атрибута векторного слоя с записью в него для каждого объекта его фрактальной размерности. Пользователь выбирает исследуемый векторный слой, а также задаёт имя атрибута, в который будет записан результат. Далее, в зависимости от выбранного подхода построения сетки, задаёт параметры.

Модуль поддерживает два подхода к построению сеток для вычисления фрактальной размерности: Layer Grid и Feature Grid.

<table><tbody><tr><td><div class="center"><div class="thumb tnone"><div class="thumbinner" style="width:342px;"><a href="/images/wiki/minkowski-dimension-qgis/MinkowskyDimCalculator_interface1.png" class="image"><img alt="" src="/images/wiki/minkowski-dimension-qgis/MinkowskyDimCalculator_interface1.png" decoding="async" width="340" height="348" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/minkowski-dimension-qgis/MinkowskyDimCalculator_interface1.png" class="internal" title="Увеличить"></a></div>Интерфейс. Активен Layer Grid</div></div></div></div></td><td><div class="center"><div class="thumb tnone"><div class="thumbinner" style="width:342px;"><a href="/images/wiki/minkowski-dimension-qgis/MinkowskyDimCalculator_interface2.png" class="image"><img alt="" src="/images/wiki/minkowski-dimension-qgis/MinkowskyDimCalculator_interface2.png" decoding="async" width="340" height="349" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/minkowski-dimension-qgis/MinkowskyDimCalculator_interface2.png" class="internal" title="Увеличить"></a></div>Интерфейс. Активен Feature Grid</div></div></div></div></td></tr></tbody></table>

Метод Layer Grid подразумевает построение единой сетки на всю исследуемую территорию (фактически, охват сетки совпадет с охватом слоя или выделенных объектов), и одновременный расчет необходимых показателей для всех объектов по ней. При этом параметры сетки (начальный и конечный размер, количество шагов) задаются пользователем один раз. Такой подход позволяет корректно сравнивать размерности различных объектов слоя, так как измерения производятся одними и теми же ячейками. Требуется, чтобы сложность объектов (и их масштаб) была сопоставимой и её можно было бы определять единой сеткой. Предположим, мы хотим вычислить размерность Минковского для границ Индии, Туркменистана и Саудовской Аравии (данные [Natural Earth Data](http://www.naturalearthdata.com/)). В режиме Layer Grid расчёт будет производиться следующим образом:

[<img alt="Принцип расчета в режиме Layer Grid" src="/images/wiki/minkowski-dimension-qgis/MinkowskyDimCalculatorLayerGridAnimantion.gif" decoding="async" width="600" height="377">](/images/wiki/minkowski-dimension-qgis/MinkowskyDimCalculatorLayerGridAnimantion.gif "Принцип расчета в режиме Layer Grid")

Метод Feature Grid подразумевает построение отдельных сеток для каждого отдельного объекта, с возможностью задания параметров сетки через атрибуты. В таком режиме пользователь может аккуратно и с требуемой точностью задать параметры сеток для каждого отдельного объекта, с учётом их сложности и масштаба, и получить точные размерности для каждого из них. Вот как будет производиться расчёт для границ тех же государств в режиме Feature Grid:

[<img alt="Принцип расчета в режиме Feature Grid" src="/images/wiki/minkowski-dimension-qgis/MinkowskyDimCalculatorFeatureGridAnimation.gif" decoding="async" width="600" height="376">](/images/wiki/minkowski-dimension-qgis/MinkowskyDimCalculatorFeatureGridAnimation.gif "Принцип расчета в режиме Feature Grid")

Исходной информацией для построения сеток являются три параметра: размер начальной ячейки (наибольшей), размер конечной ячейки (наименьшей), количество шагов от начального к конечному размерам. Выбирать значения следует исходя из сложности и масштаба объектов.

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/minkowski-dimension-qgis/MinkowskyDimCalculatorSteps.png" class="image"><img alt="" src="/images/wiki/minkowski-dimension-qgis/MinkowskyDimCalculatorSteps.png" decoding="async" width="600" height="203" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/minkowski-dimension-qgis/MinkowskyDimCalculatorSteps.png" class="internal" title="Увеличить"></a></div>Исходные данные для построения сетки</div></div></div>

При обоих способах возможен автоматический подбор параметров, на данном этапе реализованный довольно примитивно (основан на охвате объектов слоя).

### <a id="Пример_использования"></a>Пример использования

Рассчитаем размерность Минковского для некоторых условных границ. В данном случае объект один, и нет разницы в использовании подходов Layer Grid / Feature Grid. При автоматическом подборе параметров, как видно, размер самой маленькой ячейки довольно большой, и расчет сложности будет произведен довольно грубо. Зато быстро, так как не придётся строить сетки огромной подробности (в чём и заключается основная проблема).

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/minkowski-dimension-qgis/MinkowskyDimCalculatorRussia.png" class="image"><img alt="" src="/images/wiki/minkowski-dimension-qgis/MinkowskyDimCalculatorRussia.png" decoding="async" width="600" height="449" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/minkowski-dimension-qgis/MinkowskyDimCalculatorRussia.png" class="internal" title="Увеличить"></a></div>Расчёт</div></div></div>

Теоретически, наиболее правильный результат для векторного объекта будет получен в том случае, если размер наименьшей ячейки сетки будет равен наименьшему (или близкому к нему) расстоянию между соседними узлами. Так алгоритм учтёт все особенности. Очевидно, однако, что при таком выборе расчёт займет огромное время. Такая уж у нас с вами страна. Во многих случаях (реки, границы городов) возможно использовать максимальную детализацию в виду не такой сложной структуры, как в примере.

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/minkowski-dimension-qgis/MinkowskyDimCalculatorRussia2.png" class="image"><img alt="" src="/images/wiki/minkowski-dimension-qgis/MinkowskyDimCalculatorRussia2.png" decoding="async" width="600" height="343" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/minkowski-dimension-qgis/MinkowskyDimCalculatorRussia2.png" class="internal" title="Увеличить"></a></div>Детализация объекта</div></div></div>

Поэтому необходимо искать компромисс, согласующийся со здравым смыслом. При увеличении числа шагов до 40 и выборе значения минимального размера ячейки равного 50000, в таблице атрибутов обнаруживаем искомое значение.

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/minkowski-dimension-qgis/MinkowskyDimCalculatorRussia5.png" class="image"><img alt="" src="/images/wiki/minkowski-dimension-qgis/MinkowskyDimCalculatorRussia5.png" decoding="async" width="600" height="261" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/minkowski-dimension-qgis/MinkowskyDimCalculatorRussia5.png" class="internal" title="Увеличить"></a></div>Параметры расчёта и значение размерности Минковского</div></div></div>

## <a id="См._также"></a>См. также

[Статья "Вычисление фрактальной размерности Минковского для плоского изображения" на Habrahabr.ru (Павел Нестеров)](http://habrahabr.ru/post/208368/)

## <a id="Литература"></a>Литература

1\. Александров П. С., Пасынков Б. А. Введение в теорию размерности. М.: Наука, 1973. 576 с.

2\. Mandelbrot B.B. The Fractal Geometry of Nature.- N.Y.: Freerman, 1982. 468 p.

3\. Кроновер P. M. Фракталы и хаос в динамических системах. Основы теории. М., 2000. 352 с.

4\. [Nina Siu-Ngan Lam, Lee De Cola. Fractals in Geography, 2002. 308p.](http://www.amazon.com/Fractals-Geography-Nina-Siu-Ngan-Lam/dp/1930665695)

5\. [André Dauphiné. Fractal Geography, 2012. 241p.](http://www.amazon.com/Fractal-Geography-Andr-eacute-Dauphin/dp/184821328X)

6\. [Gizem Erdogan, K. Mert Cubukcu. Explaining fractal dimension in populous cities, EURAU 2014](http://www.eurau.org/resources/files/eurau-files/16_Gizem_Erdogan_and_K_Mert_Cubukcu.pdf)

7\. [Lu, Y. M., & Tang, J. M. Fractal dimension of a transportation network and its relationship with urban growth: A study of the Dallas-Fort Worth area. Environment and Planning. B, Planning & Design, 31, 895–911.](http://epb.sagepub.com/content/31/6/895.abstract)

8\. [Shiguo Jiang, Desheng Liu. Box-Counting Dimension of Fractal Urban Form: Stability Issues and Measurement Design. International Journal of Artificial Life Research, 3(3), 41-63](http://www.albany.edu/spatial/publications/2012.Box-Counting%20Dimension%20of%20Fractal%20Urban%20Form%20-%20Stability%20Issues%20and%20Measurement%20Design.pdf)

9\. [Yrd. Doç. Dr. Michael A. MCADAMS. Fractal analysis and the urban morphology of a city in a developing country: a case study of Istanbul, Marmara coğrafya dergİsİ sayi: 15, ocak – 2007, İstanbul](http://e-dergi.marmara.edu.tr/marucog/article/view/1012000555)

10\. [Balkhanov V. K., Bashkuev Yu. V. Fractal Dimension of the Channel Network Structure of Selenga River Delta, Water Resources, Vol. 31, No. 2, 2004, pp. 148–151](http://link.springer.com/article/10.1023%2FB%3AWARE.0000021575.23690.9d)

11\. Никора В.И. Фрактальные свойства некоторых гидрологических объектов. Кишинев: ИГИГ АН МССР, 1988. 43 с

12\. [Zhou Y., Zhang Q., & Singh V.P. Fractal-based evaluation of the effect of water reservoirs on hydrological processes: The dams in the yangtze river as a case study. Stochastic Environmental Research and Risk Assessment, 28(2), 263-279](http://link.springer.com/article/10.1007%2Fs00477-013-0747-5)

13\. Shi-Xia Z., Zi-Wen W., Shi-Min Z., & Zu-Hong Y. (2014). Research on the relevance between flood disaster and fractal characteristics of river networks-a case study of Hangzhou, China. Disaster Advances, 7(5), 94-100

14\. [Сидорчук А.Ю. Фрактальная геометрия речных сетей. Геоморфология. 2014;(1):3-14](http://www.fluvial-systems.net/papers_rus/142.pdf)

15\. [Burrough P.A. Fractal dimensions of landscapes and other environmental data. Nature, 294(5838), 240-242](http://www.nature.com/nature/journal/v294/n5838/abs/294240a0.html)

16\. [Bruno O.M., de Oliveira Plotze R., Falvo M., & de Castro M. (2008). Fractal dimension applied to plant identification. Information Sciences, 178(12), 2722-2733](http://www.sciencedirect.com/science/article/pii/S0020025508000364)

17\. [Gao J., & Xia Z.-G. Fractals in physical geography. Progress in Physical Geography, 20(2), 178-191](http://ppg.sagepub.com/content/20/2/178)

18\. [Sugihara G., & M. May R. Applications of fractals in ecology. Trends in Ecology and Evolution, 5(3), 79-86](http://www.sciencedirect.com/science/article/pii/0169534790902356)
