---
title: 'Глобальная цифровая модель рельефа ETOPO1'
ann: 'Описание набора данных ETOPO1. Источники данных. Общие характеристики.'
created: 2014-10-01
authors:
  - name: 'gala-kt'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=9776'
forumThread: 17426
---

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Общие параметры ETOPO1](#Общие_параметры_ETOPO1)
- [2 Область покрытия.](#Область_покрытия.)
- [3 Методика.](#Методика.)
- [4 Источники данных и обработка.](#Источники_данных_и_обработка.)
- [5 Приведение к единой системе координат.](#Приведение_к_единой_системе_координат.)
- [6 Разработка цифровой модели рельефа.](#Разработка_цифровой_модели_рельефа.)
- [7 Форматы данных.](#Форматы_данных.)

## <a id="Общие_параметры_ETOPO1"></a>Общие параметры ETOPO1

**[ETOPO1](http://ngdc.noaa.gov/mgg/global/relief/)** - глобальная цифровая модель рельефа, включающая как наземный, так и подводный рельеф, с разрешением в 1 угловую минуту на пиксел. Данные распространяются в 2ух вариантах:

- Снежный покров (*[Ice Surface](http://ngdc.noaa.gov/mgg/global/relief/ETOPO1/data/ice_surface/)*) - отображает поверхность ледникового покрова Антарктики и Гренландии.
- Материковый рельеф (*[Bedrock](http://ngdc.noaa.gov/mgg/global/relief/ETOPO1/data/bedrock/)*) - отображает рельеф материковой породы под толщей льда.

Обе версии сформированы на основе различных наборов данных, приведенных к единому датуму, как горизонтальному, так и вертикальному.

<table align="center">
<caption><b>Цветовое представление рельефа с теневой отмывкой на основе данных ETOPO1</b>
</caption>
<tbody><tr>
<td><a href="/images/wiki/etopo1-overview/IceSurf.jpeg" class="image"><img alt="IceSurf.jpeg" src="/images/wiki/etopo1-overview/IceSurf.jpeg" decoding="async" width="500" height="250"></a>
<p><small><i>версия Ice Surface</i></small>
</p>
</td></tr>
<tr>
<td><a href="/images/wiki/etopo1-overview/Bedrock.jpeg" class="image"><img alt="Bedrock.jpeg" src="/images/wiki/etopo1-overview/Bedrock.jpeg" decoding="async" width="500" height="250"></a>
</td></tr>
<tr>
<td><small><i>версия Bedrock</i></small>
</td></tr></tbody></table>

## <a id="Область_покрытия."></a>Область покрытия.

**ETOPO1** обеспечивает покрытие данными топографических и батиметрических измерений поверхности Земного шара от -90° до 90° по широте и от -180° до 180° по долготе.

## <a id="Методика."></a>Методика.

Разработка **ETOPO1** осуществлялась в направлении повышения разрешения и точности данных [**ETOPO2v2**](/qa/etopo2/ "Глобальная цифровая модель рельефа ETOPO2") с целью получения модели циркуляции Мирового океана и визуализации поверхности Земного шара.

При разработке NGDC (National Geografic Data Center) были получены и приведены к единым горизонтальной и вертикальной системам координат наборы данных как на поверхность всего мира, так и на отдельные области.

<table class="wikitable">
<tbody><tr>
<th colspan="2">Общая характеристика данных ETOPO1
</th></tr>
<tr>
<td><b>Существующие версии</b>
</td>
<td>Ice Surface, Bedrock
</td></tr>
<tr>
<td><b>Территориальный охват</b>
</td>
<td>На весь мир: -90° до 90° по широте
<p>и от -180° до 180° по долготе
</p>
</td></tr>
<tr>
<td><b>Система координат</b>
</td>
<td>Географическая: широта, долгота
</td></tr>
<tr>
<td><b>Горизонтальный датум</b>
</td>
<td>World Geodetic System of 1984 (WGS 84)
</td></tr>
<tr>
<td><b>Вертикальный датум</b>
</td>
<td>Уровень моря
</td></tr>
<tr>
<td><b>Единицы вертикальных измерений</b>
</td>
<td>Метр
</td></tr>
<tr>
<td><b>Размер матрицы</b>
</td>
<td>21601(21600)х10801(10800)
</td></tr>
<tr>
<td><b>Размер пиксела</b>
</td>
<td>1 угл. минута: 1/60 градуса
</td></tr>
<tr>
<td><b>Доступные форматы</b>
</td>
<td>netCDF, g98, binary float, tiff, xyz
</td></tr></tbody></table>

## <a id="Источники_данных_и_обработка."></a>Источники данных и обработка.

Данные топографических, батиметрических, интегрированных топо-батиметрических измерений, данные измерений рельефа береговой линии и цифровые данные материкового рельефа были получены от нескольких государсвенных организаций США, интернациональных организаций и академических институтов.

Для преобразования данных в WGS84 и приведения единой вертикальной системе координат было использован программный продукт ‘Feature Manipulation Engine’ (FME) разработчика [Safe Software’s](http://www.safe.com/), после чего данные были преобразованы в формат shape и в растровые форматы [ArcGIS ESRI](http://www.esri.com/). Далее средствами ArcGIS были произведены аналитическая оценка и ручная обработка(корректировка) данных. Для последующей привязки данных и построения глобальной цифровой модели рельефа были использованы программные продукты Wessel and Smith’s \[1991, 1995\] [‘Generic Mapping Tools’ (GMT) version 4.3](http://gmt.soest.hawaii.edu/) и Caress and Chayes’ \[1995\] [‘MB-System’ version 5.1.0.](http://www.ldeo.columbia.edu/res/pi/MB-System/)

<table align="center">
<caption><b>Источники и покрытия данными, использованными при построении ETOPO1</b>
</caption>
<tbody><tr>
<td><a href="/images/wiki/etopo1-overview/IceSurfDS.jpeg" class="image"><img alt="IceSurfDS.jpeg" src="/images/wiki/etopo1-overview/IceSurfDS.jpeg" decoding="async" width="800" height="275"></a>
<p><small><i>версия Ice Surface</i></small>
</p>
</td></tr>
<tr>
<td><a href="/images/wiki/etopo1-overview/BedrockDS.jpeg" class="image"><img alt="BedrockDS.jpeg" src="/images/wiki/etopo1-overview/BedrockDS.jpeg" decoding="async" width="800" height="285"></a>
<p><small><i>версия Bedrock</i></small>
</p>
</td></tr></tbody></table>

**Береговая линия.** Данные по береговой линии были получены из NGDC (National Geografic Data Center) и ADD (Antarctica Digital Database). Оба источника были использованы для проверки данных и вычисления аномальных значений.

<table class="wikitable" style="text-align:center; background:#fff5ee;">
<tbody><tr>
<th colspan="8" style="background:#cdc5bf;">Данные по береговой линии, используемые для вычисления значений ETOPO1
</th></tr>
<tr>
<td style="background:#eee5de;">Источник</td>
<td style="background:#eee5de;">Наименование</td>
<td style="background:#eee5de;">Год</td>
<td style="background:#eee5de;">Тип данных</td>
<td style="background:#eee5de;">Пространственное разрешение</td>
<td style="background:#eee5de;">Исходный горизонтальный датум\ система координат</td>
<td style="background:#eee5de;">Исходный вертикальный датум</td>
<td style="background:#eee5de;">URL
</td></tr>
<tr>
<td>NGDC</td>
<td>GSHHS</td>
<td>2003</td>
<td>Иерархически выстроенные замкнутые полигоны</td>
<td>~100 м</td>
<td>WGS 84 geographic</td>
<td>MSL</td>
<td><a rel="nofollow" class="external free" href="http://www.ngdc.noaa.gov/mgg/shorelines/gshhs.html">http://www.ngdc.noaa.gov/mgg/shorelines/gshhs.html</a>
</td></tr>
<tr>
<td>ADD</td>
<td>Побережье Антарктики</td>
<td>с 1993 до 2006</td>
<td>Данные карты</td>
<td>В диапазоне от 5 м до 5 км</td>
<td>WGS 84 geographic</td>
<td>MSL</td>
<td><a rel="nofollow" class="external free" href="http://www.add.scar.org:8080/add/">http://www.add.scar.org:8080/add/</a>
</td></tr></tbody></table>

**Батиметрия.** Для формирования и дополнения **ETOPO1** батиметрическими измерениями были использованы материалы JODC (JapanOceanographic Data Center), NGDC (National Geografic Data Center), CEP (Caspian Environment Programme) и CIESM (Mediterranean Science Commission).

<table class="wikitable" style="text-align:center; background:#fff5ee;">
<tbody><tr>
<th colspan="8" style="background:#cdc5bf;">Батиметрические данные, используемые для вычисления значений ETOPO1
</th></tr>
<tr>
<td style="background:#eee5de;">Источник</td>
<td style="background:#eee5de;">Наименование</td>
<td style="background:#eee5de;">Год</td>
<td style="background:#eee5de;">Тип данных</td>
<td style="background:#eee5de;">Пространственное разрешение</td>
<td style="background:#eee5de;">Исходный горизонтальный датум\ система координат</td>
<td style="background:#eee5de;">URL
</td></tr>
<tr>
<td>JODC</td>
<td>JODC батиметрия</td>
<td></td>
<td>Данные промеров глубин</td>
<td>0.5 км</td>
<td>WGS 84 geographic</td>
<td><a rel="nofollow" class="external free" href="http://www.jodc.go.jp/data_set/jodc/jegg_intro.html">http://www.jodc.go.jp/data_set/jodc/jegg_intro.html</a>
</td></tr>
<tr>
<td>NGDC</td>
<td>Батиметрия Калифорнийского залива</td>
<td>2006</td>
<td>Данные ряда многолучевых гидролокационных батиметрических промеров</td>
<td>7 угл. секунд</td>
<td>WGS 84 geographic</td>
<td><a rel="nofollow" class="external free" href="http://www.add.scar.org:8080/add/">http://www.add.scar.org:8080/add/</a>
</td></tr>
<tr>
<td>CEP</td>
<td>Батиметрия Каспийского моря</td>
<td>1999</td>
<td>Оцифровка контуров глубин</td>
<td>1 угл. минута</td>
<td>WGS 84 geographic</td>
<td><a rel="nofollow" class="external free" href="http://www.caspianenvironment.org/dim/menu5.htm">http://www.caspianenvironment.org/dim/menu5.htm</a>
</td></tr>
<tr>
<td>CIESM</td>
<td>Батиметрия Средиземного моря</td>
<td>2005</td>
<td>Данные ряда многолучевых гидролокационных батиметрических промеров</td>
<td>0.5 км</td>
<td>WGS 84 geographic</td>
<td><a rel="nofollow" class="external free" href="http://www.ifremer.fr/drogm_uk/Realisation/carto/Mediterranee/index.html">http://www.ifremer.fr/drogm_uk/Realisation/carto/Mediterranee/index.html</a>
</td></tr></tbody></table>

**Топография.** Для формирования и дополнения **ETOPO1** топографическими измерениями были использованы материалы NGDC (National Geografic Data Center), NASA (National Aeronautics and Space Administration ), и NSIDC (National Snow and Ice Data Center).

<table class="wikitable" style="text-align:center; background:#fff5ee;">
<tbody><tr>
<th colspan="8" style="background:#cdc5bf;">Топографические данные, используемые для вычисления значений ETOPO1
</th></tr>
<tr>
<td style="background:#eee5de;">Источник</td>
<td style="background:#eee5de;">Наименование</td>
<td style="background:#eee5de;">Год</td>
<td style="background:#eee5de;">Тип данных</td>
<td style="background:#eee5de;">Пространственное разрешение</td>
<td style="background:#eee5de;">Исходный горизонтальный датум\ система координат</td>
<td style="background:#eee5de;">URL
</td></tr>
<tr>
<td>NASA</td>
<td>SRTM30</td>
<td>2000</td>
<td>Данные радарной съемки SRTM</td>
<td>30 угл. секунд</td>
<td>WGS 84 geographic</td>
<td><a rel="nofollow" class="external free" href="http://www2.jpl.nasa.gov/srtm/">http://www2.jpl.nasa.gov/srtm/</a>
</td></tr>
<tr>
<td>NGDC</td>
<td>GLOBE</td>
<td>1999</td>
<td>Данные из различных источников</td>
<td>30 угл. секунд</td>
<td>WGS 84 geographic</td>
<td><a rel="nofollow" class="external free" href="http://www.ngdc.noaa.gov/mgg/topo/globe.html">http://www.ngdc.noaa.gov/mgg/topo/globe.html</a>
</td></tr>
<tr>
<td>NSIDC</td>
<td>Antarctica RAMP</td>
<td>2001</td>
<td>Данные спутниковой радарной съемки, воздушных радарных замеров высот, топографических карт</td>
<td>400 м</td>
<td>WGS 84 geographic</td>
<td><a rel="nofollow" class="external free" href="http://nsidc.org/data/nsidc-0082.html">http://nsidc.org/data/nsidc-0082.html</a>
</td></tr></tbody></table>

**Интегрированные батиметрические и топографические данные.** Интегрированные батиметрические и топографические данные предоставлены SIO (Scripps Institute of Oceanography), LIBSR (Leibniz Institute for Baltic Sea Research) и NGDC (National Geografic Data Center).

<table class="wikitable" style="text-align:center; background:#fff5ee;">
<tbody><tr>
<th colspan="8" style="background:#cdc5bf;">Интегрированные батиметрические и топографические данные, используемые для вычисления значений ETOPO1
</th></tr>
<tr>
<td style="background:#eee5de;">Источник</td>
<td style="background:#eee5de;">Наименование</td>
<td style="background:#eee5de;">Год</td>
<td style="background:#eee5de;">Тип данных</td>
<td style="background:#eee5de;">Пространственное разрешение</td>
<td style="background:#eee5de;">Исходный горизонтальный датум\ система координат</td>
<td style="background:#eee5de;">URL
</td></tr>
<tr>
<td>SIO</td>
<td>Измерения и вычисления топографии морского дна</td>
<td>2008</td>
<td>Данные спутникового измерения высот и гидрографических промеров</td>
<td>2 угл. минуты</td>
<td>WGS 84 geographic</td>
<td><a rel="nofollow" class="external free" href="http://topex.ucsd.edu/marine_topo/">http://topex.ucsd.edu/marine_topo/</a>
</td></tr>
<tr>
<td>LIBSR</td>
<td>Батиметрия Балтийского моря</td>
<td>2001</td>
<td>Данные гидрографических промеров</td>
<td>от 0.5 до 2 угл. минут</td>
<td>WGS 84 geographic</td>
<td><a rel="nofollow" class="external free" href="http://www.io-warnemuende.de/research/en_iowtopo.html">http://www.io-warnemuende.de/research/en_iowtopo.html</a>
</td></tr>
<tr>
<td>NGDC</td>
<td>IBCAO</td>
<td>2008</td>
<td>Данные гидрографических промеров, оцифровки контуров, точечных объектов и координатной сетки</td>
<td>2 км</td>
<td>WGS 84 geographic</td>
<td><a rel="nofollow" class="external free" href="http://www.ibcao.org/">http://www.ibcao.org/</a>
</td></tr>
<tr>
<td>NGDC</td>
<td>Модель рельефа побережья США</td>
<td>с 1999 до 2005</td>
<td>Данные NOS гидрографических промеров и наземной топографии</td>
<td>3 угл. секунды</td>
<td>WGS 84 geographic</td>
<td><a rel="nofollow" class="external free" href="http://www.ngdc.noaa.gov/mgg/coastal/coastal.html">http://www.ngdc.noaa.gov/mgg/coastal/coastal.html</a>
</td></tr>
<tr>
<td>NGDC</td>
<td>Батиметрия Великих озер</td>
<td>с 1996 до 2005</td>
<td>Данные гидрографических промеров, батиметрических контуров и наземной топографии</td>
<td>3 угл. секунды</td>
<td>WGS 84 geographic</td>
<td><a rel="nofollow" class="external free" href="http://www.ngdc.noaa.gov/mgg/greatlakes/greatlakes.html">http://www.ngdc.noaa.gov/mgg/greatlakes/greatlakes.html</a>
</td></tr></tbody></table>

**Материковая порода.**  Данные по метериковым породам, дающие представление о рельефе Антарктиды и Гренландии под толщей льда, предоставлены NSIDC (National Snow and Ice Data Center), EISMINT (European Ice Sheet Modeling Initiative) и SCAR (Scientific Committee on Antarctic Research).

<table class="wikitable" style="text-align:center; background:#fff5ee;">
<tbody><tr>
<th colspan="8" style="background:#cdc5bf;">Данные, используемые для вычисления значений ETOPO1
</th></tr>
<tr>
<td style="background:#eee5de;">Источник</td>
<td style="background:#eee5de;">Наименование</td>
<td style="background:#eee5de;">Год</td>
<td style="background:#eee5de;">Тип данных</td>
<td style="background:#eee5de;">Пространственное разрешение</td>
<td style="background:#eee5de;">Исходный горизонтальный датум\ система координат</td>
<td style="background:#eee5de;">URL
</td></tr>
<tr>
<td>NSIDC</td>
<td>Greenland Bedrock</td>
<td>2001</td>
<td>Данные спутникового измерения высот, воздушного топографического картирования (ATM), фотограмметрической оцифровки высот, радарной съемки и воздушных замеров эхолота</td>
<td>5 км</td>
<td>WGS 84 geographic</td>
<td><a rel="nofollow" class="external free" href="http://nsidc.org/data/nsidc-0092.html">http://nsidc.org/data/nsidc-0092.html</a>
</td></tr>
<tr>
<td>EISMINT/SCAR</td>
<td>Antarctica BEDMAP</td>
<td>2000</td>
<td>Данные спутниковой съемки, прежде всего радарного и сейсмического зондирования</td>
<td>5 км</td>
<td>WGS 84 geographic</td>
<td><a rel="nofollow" class="external free" href="http://www.antarctica.ac.uk//bas_research/data/access/bedmap/">http://www.antarctica.ac.uk//bas_research/data/access/bedmap/</a>
</td></tr></tbody></table>

## <a id="Приведение_к_единой_системе_координат."></a>Приведение к единой системе координат.

**1. Вертикальная система координат.**  Все данные, составляющие цифровую глобальную модель рельефа **ETOPO1** изначально были привязаны к уровню моря, за исключением данных по Каспийскому морю. Горизонтали в данных Каспийского моря были привязаны к местному уровню моря. Сетка была смещена на 28 метров по вертикали для совмещения измерений с общим набором данных **ETOPO1**.

**2. Горизонтальная система координат.** Все данные, составляющие цифровую глобальную модель рельефа **ETOPO1** изначально были зарегистрированы в системе координат WGS84 и полярной стереографической WGS84. Были установлены зависимости и уравнения трансформации между горизонтальными системами координат. Все данные были приведены к WGS84 посредством использования программного обеспечения FME.

## <a id="Разработка_цифровой_модели_рельефа."></a>Разработка цифровой модели рельефа.

**1. Проверка соответствия данных различных источников.**

После приведения к единым вертикальной и горизонтальной системам координат трансформированные shape-файлы и растры были проверены средствами ArcMap на соответсвие между наборами данные. Проверенные и откорректированные shape-файлы были преобразованы в xyz-файлы.

В процессе подготвки были выявлены и решены следующие проблемы:

- несоотвтествие данных IBCAO и измеренных и вычисленных значений поверхности моря топографических данных в прибережных районах.
- ряд ошибок в данных SRTM30. Минимизация подобных ошибок была достигнута путем ручной обработки данных.
- данные SRTM30 в оригинале содержат значение 0 в открытом океане. Нулевые значения были удалены посредством FME.

**2. Регистрация данных.** Обе версии данных **ETOPO1** Ice Surface и Bedrock доступны в вариантах привязки по вершинам пиксела (*cell-registred*) и по центру пиксела (*grid-registred*). Разница между двумя вариантами в том, как определены ряды сетки.

[<img alt="Registration.jpeg" src="/images/wiki/etopo1-overview/Registration.jpeg" decoding="async" width="300" height="195">](/images/wiki/etopo1-overview/Registration.jpeg)

**A.** В случае *grid-registred* привязка осуществляется к центру пиксела, границы которого образуют ячейку сетки. Наиболее часто применим в случае представления дискретные (в том числе и усредненные) точечные данные.

**B.** В случае *cell-registred* прявязка осуществляется к внешним границам сетки. Как правило, используется для картогрфических изображений.

Таким образом, матрица grid-registred будет включать на один столбец и один ряд пикселей больше, нежели вариант cell-registred. В grid-registred крайние ряды сетки посажены на вершины Северного и Южного полюсов. В варианте cell-registred крайние ряды лишь касаются вершин полюсов.\
Изначально данные были построены как grid-registred, с шагом в 1 угловую минуту, в диапазоне от полюса до полюса и от -180°до 180° по долготе; представлены единой матрицей размером 21601х10801 с множественным дублированием данных в ячейках, привязанных к вершинам полюсов и по -180°/180° линиям долгот. Данные cell-registred были образованы из данных grid-registred путем ресемплинга с помощью GMT-инструментов. Значение пиксела cell-registred получено путем усреднения значений четырех соседних пикселов исходных данных grid-registred.

**3. Оценка качества ЦМР.**

Горизонтальная и вертикальная точность по большей мере топографических и батиметрических характеристик зависит от данных, на основе которых были вычислены значения определенных пикселей цифровой модели.

## <a id="Форматы_данных."></a>Форматы данных.

Данные доступны для скачивания в следующих форматах:

- **netCDF** (file Compression: GZIP)\
  Version: 4.3.1
- **GRD98** (file Compression: GZIP)
- **binary** (file Compression: GZIP)\
  Поддерживает два формата данных:
  - 2-байтный/16-битный целочисленный (i2)
  - 4-байтный/32-битный с плавающей точкой (f4)
- **xyz** (file Compression: GZIP)
- **georeferenced tiff** (file Compression: GZIP)

Более подробное описание набора данных **ETOPO1** можно найти в [официальной документации](http://ngdc.noaa.gov/mgg/global/relief/ETOPO1/docs/ETOPO1.pdf), легшей в основу статьи.
