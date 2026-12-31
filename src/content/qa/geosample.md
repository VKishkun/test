---
title: 'Geosample: Открытый набор геоданных для различного ПО ГИС'
ann: 'Описание, загрузка, применение.'
created: 2009-07-30
authors:
  - name: 'Максим Дубинин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2'
---

Геосэмпл - адаптированный к российским условиям набор данных. Данный набор может использоваться для обучения, LiveCD, примерах, тестах ПО ГИС и т.п. Предлагаемый набор данных является лицензионно чистым: создан без использования материалов запрещающих копирование и распространение без специфических соглашений и лицензий, в нем не используются материалы созданные на основе данных Роскартографии и коммерческих компаний. Источники данных и другая информация про компоненты набора приведена в разделе описание слоёв. Загрузка целиком, по ПО приведены в таблицах ссылок для загрузки.

Текущая версия геосэмпла: 1.0

Реализации данного набора доступны для:

- десктоп ГИС: QGIS, gvSIG, uDig, Arcview GIS, ArcGIS, OpenJUMP, SAGA, SpatiaLite GIS, MapWindow.
- векторных форматов: Shape, Mapinfo TAB, SQLite/Spatialite, GRASS Vector;
- растровых форматов: GeoTIFF, Arcinfo GRID, GRASS Raster, SAGA Raster;
- картографических веб-серверов и библиотек: GeoServer, OpenLayers.

**В задачи данного набора входит:**

- Предоставление готового к использованию набора растровых и векторных слоёв и проектов для распространённого ПО ГИС;
- Предоставление русифицированных данных. Вся атрибутивная информация на русском языке, в кодировке Win-1251 (поддерживается всем ПО) или UTF-8 (не поддерживается Arcview GIS).

**В задачи данного набора не входит:**

- Предоставление примеров **всех** возможных типов данных;
- Реклама тех или иных источников данных или ПО ГИС. Этот выбор предстоит сделать вам самим.
- Предоставление **точных** данных. Данные не претендуют на абсолютную достоверность и предназначены в первую очередь для обучения и экспериментов.

Пожалуйста, сообщайте, если вы использовали этот набор данных в своей работе и о своих идеях как сделать этот набор лучше.

[![Geosample-01.gif](/images/wiki/_shared/Geosample-01.gif)](/images/wiki/_shared/Geosample-01.gif)

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Описание](#Описание)
- [2 Получение](#Получение)
- [3 Слои](#Слои)
  - [3.1 Административные границы](#Административные_границы)
  - [3.2 Точечные объекты (POI)](<#Точечные_объекты_(POI)>)
  - [3.3 Дорожная сеть](#Дорожная_сеть)
  - [3.4 Железные дороги](#Железные_дороги)
  - [3.5 Гидросеть](#Гидросеть)
  - [3.6 Населенные пункты](#Населенные_пункты)
  - [3.7 Рельеф](#Рельеф)
  - [3.8 Снимки MODIS](#Снимки_MODIS)
  - [3.9 Тематические слои: охраняемые территории](#Тематические_слои:_охраняемые_территории)
  - [3.10 Тематические слои: почвы](#Тематические_слои:_почвы)
  - [3.11 Тематические слои: растительность](#Тематические_слои:_растительность)
  - [3.12 Тематические слои: экорегионы](#Тематические_слои:_экорегионы)
  - [3.13 Файлы включенные в набор](#Файлы_включенные_в_набор)
- [4 Особенности использования в ПО ГИС](#Особенности_использования_в_ПО_ГИС)
  - [4.1 ArcGIS](#ArcGIS)
  - [4.2 Arcview](#Arcview)
  - [4.3 GeoServer](#GeoServer)
  - [4.4 PostGIS](#PostGIS)
  - [4.5 GRASS](#GRASS)
  - [4.6 gvSIG](#gvSIG)
  - [4.7 MapWindow](#MapWindow)
  - [4.8 OpenJUMP](#OpenJUMP)
  - [4.9 OpenLayers](#OpenLayers)
  - [4.10 QGIS](#QGIS)
  - [4.11 SAGA](#SAGA)
  - [4.12 SpatiaLite GIS](#SpatiaLite_GIS)
  - [4.13 uDIG](#uDIG)
- [5 Участники создания](#Участники_создания)
- [6 Ссылки по теме](#Ссылки_по_теме)

## <a id="Описание"></a>Описание

Замечания по данным независимо от программного обеспечения.

Данные представлены четырьмя субъектами Российской Федерации: Кемеровской, Новосибирской областями, Алтайским краем и Республикой Алтай.

- Данные в открытом наборе геоданных представлены послойно, в растровом или векторном формате.
- Данные находятся в географической системе координат WGS84, проекция отсутствует.
- Названия файлов данных и слоёв в проектах англоязычные: населенные пункты - settlements, речная сеть - hydro и т.д.
- Для тех ГИС, где это возможно, в проектах используются относительные ссылки, т.е. загружать и открыть проекты можно из любой папки. Рекомендуются пути без пробелов и кириллицы в названии. Для остальных ГИС следуется ознакомиться с комментариями ниже.
- Кодировка атрибутивных данных Win1251. Для других форматов - возможно использование UTF-8.

Описание данных в формате HTML для распечатки и ознакомления также присутствует в файле комплекта данных.

Для того, чтобы начать пользоваться этим набором, вам понадобится установить одну из ГИС, присутствующих в списке.

## <a id="Получение"></a>Получение

Геосэмпл можно загрузить целиком, для конкретного ПО или послойно, его также можно посмотреть в работе картсервера или PostGIS.

Внимание: проекты будут полностью функциональны только в случае загрузки комплекта целиком или набора целиком для конкретного ПО.

| Название | Название файла | Размер, Mb | Ссылка |
| --- | --- | --- | --- |
| Набор целиком | geosample | 41.8 | [скачать](/data/geosample/geosample.7z) |

Набор целиком по ПО (включает данные, проектные файлы, файлы легенд, если они есть). Ссылка на имени ГИС ведет на официальную страницу. Ссылка на названии файла - на снимок экрана этой ГИС:

| Название | Название файла | Версия ПО | Размер, Mb | Ссылка | Демо |
| --- | --- | --- | --- | --- | --- |
| [ArcGIS](http://www.esri.com/software/arcgis/) | [geosample-arcgis](/images/geosample-arcgis.png) | 9.2 | 6.7 | [скачать](/data/geosample/geosample-arcgis.7z) |  |
| [Arcview 3](http://en.wikipedia.org/wiki/ArcView_3.x) | [geosample-arcview](/images/geosample-arcview.png) | 3.2 | 6.8 | [скачать](/data/geosample/geosample-arcview.7z) |  |
| [GRASS](http://grass.gis-lab.info/index.php) | [geosample-grass-tcltk](/images/geosample-grass-tcltk.png)<br>[geosample-grass-wxpython](/images/geosample-grass-wxpython.png) | 6.3 | 20.4 | [скачать](/data/geosample/geosample-grass.7z) |  |
| [GeoServer](http://geoserver.org/display/GEOS/Welcome) | geosample-geoserver | 1.7.6 | 6.7 | [скачать](/data/geosample/geosample-geoserver.7z) | [посмотреть](http://gis-lab.info:8180/geoserver/wms) |
| [gvSIG](http://www.gvsig.gva.es/) | [geosample-gvsig](/images/geosample-gvsig.png) | 1.1.2 | 6.7 | [скачать](/data/geosample/geosample-gvsig.7z) |  |
| [Mapinfo](http://en.wikipedia.org/wiki/MapInfo) | geosample-mapinfo (снимок недоступен) | 7.5 | 6.3 | [скачать](/data/geosample/geosample-mapinfo.7z) |  |
| [MapWindow](http://www.mapwindow.org/) | geosample-mapwindow (снимок недоступен) | 4.7 | 7.4 | [скачать](/data/geosample/geosample-mapwindow.7z) |  |
| [OpenJUMP](http://www.openjump.org/wiki/show/HomePage) | [geosample-openjump](/images/geosample-openjump.png) | 1.3 | 6.7 | [скачать](/data/geosample/geosample-openjump.7z) |  |
| [OpenLayers](http://openlayers.org/) | [geosample-openlayers](/images/geosample-ol.png) | 2.8 | 1.5 | [скачать](/data/geosample/geosample-openlayers.7z) | [посмотреть](/qa/geosample-ol/) |
| [PostGIS](http://postgis.org) |  | 1.5 |  |  | [посмотреть](/qa/openbase/) |
| [QGIS](http://www.qgis.org/) | [geosample-qgis](/images/geosample-qgis.png) | 1.4 | 6.8 | [скачать](/data/geosample/geosample-qgis.7z) |  |
| [Saga](http://www.saga-gis.org/en/index.html) | [geosample-saga](/images/geosample-saga.png) | 2.0.3 | 15.2 | [скачать](/data/geosample/geosample-saga.7z) |  |
| [SQLite/SpatiaLite](http://www.gaia-gis.it/spatialite/) | [geosample-sqlite](/images/geosample-qgis.png) | 2.3 | 6.5 | [скачать](/data/geosample/geosample-sqlite.7z) |  |
| [SpatiaLite GIS](http://www.gaia-gis.it/spatialite/) | [geosample-spatialite-gis](/images/geosample-spatialite-gis.png) | 1.0 | 3.6 | [скачать](/data/geosample/geosample-spatialite-gis.7z) |  |
| [uDIG](http://udig.refractions.net/) | [geosample-udig](/images/geosample-udig.png) | 1.1.1 | 6.8 | [скачать](/data/geosample/geosample-udig.7z) |  |

Данные послойно (в различных форматах):

| Название | Название файла | Размер, Mb | Ссылка |
| --- | --- | --- | --- |
| Административные границы | admin | 0.1 | [скачать](/data/geosample/admin.7z) |
| Населенные пункты | settlements | 0.1 | [скачать](/data/geosample/settlements.7z) |
| Гидросеть линейная | hydro-l | 0.5 | [скачать](/data/geosample/hydro-l.7z) |
| Гидросеть полигональная | hydro-a | 0.3 | [скачать](/data/geosample/hydro-a.7z) |
| Объекты (POI) | poi-osm | 0.2 | [скачать](/data/geosample/poi-osm.7z) |
| Дорожная сеть | road-l-osm | 1.4 | [скачать](/data/geosample/road-l-osm.7z) |
| Железные дороги | railroad-l | 0.1 | [скачать](/data/geosample/railroad-l.7z) |
| Охраняемые природные территории | oopt | 0.1 | [скачать](/data/geosample/oopt.7z) |
| Растительность | veg | 1.0 | [скачать](/data/geosample/veg.7z) |
| Почвы | soil | 0.2 | [скачать](/data/geosample/soils.7z) |
| Экорегионы | ecoregions | 0.1 | [скачать](/data/geosample/ecoregions.7z) |
| Рельеф | relief | 7.6 | [скачать](/data/geosample/relief.7z) |
| MODIS | modis | 8.5 | [скачать](/data/geosample/modis.7z) |

## <a id="Слои"></a>Слои

### <a id="Административные_границы"></a>Административные границы

Название слоя: admin

Поля: NAME - название субъекта

Тип слоя: полигональный. [Условные обозначения](/images/geosample-02.gif)

Источник: [Vmap0](/qa/vmap0/)

### <a id="Точечные_объекты_(POI)"></a>Точечные объекты (POI)

Рестораны, автозаправки и т.п.

Название слоя: poi-osm

Поля: CATEGORY - категория, NAME - полное название, TYPE - тип (часть имени) (источник классов).

Тип слоя: векторный, точечный. [Условные обозначения](/images/geosample-03.gif)

Источник: [OpenStreetMap](http://osm.org)[Vmap0](/qa/vmap0/)

### <a id="Дорожная_сеть"></a>Дорожная сеть

Название слоя: road-l-osm

Поля: NAME - название (если имеется), TYPE - тип (англ), TYPERUS - тип (рус) (источник классов)

Тип слоя: векторный, линейный. [Условные обозначения](/images/geosample-04.gif)

Источник: [OpenStreetMap](http://osm.org)

### <a id="Железные_дороги"></a>Железные дороги

Название слоёв: railroad-l

Поля: STATUS - статус, LANES - количество путей.

Тип слоя: векторный, линейный. [Условные обозначения](/images/geosample-05.gif)

Источник: [Vmap0](/qa/vmap0/)

### <a id="Гидросеть"></a>Гидросеть

Название слоёв: hydro-poly, hydro-line

Поля: NAME - название (если имеется), TYPE - тип (источник классов).

Тип слоёв: векторный, полигональный и линейный. [Условные обозначения](/images/geosample-06.gif)

Источник: [Vmap0](/qa/vmap0/)

### <a id="Населенные_пункты"></a>Населенные пункты

Название слоя: settlements

Поля: Type - тип наспункта, Subject - название субъекта, Rayon - название района, Name - название наспункта (используется для подписей начиная с масштаба: 1:500'000), Code - код КЛАДР, Index - почтовый индекс, Ocatd - код ОКАТО, Lat - широта центра, Long - долгота центра.

Тип слоя: векторный, полигональный. [Условные обозначения](/images/geosample-07.gif)

Источники: [Vmap0](/qa/vmap0/), [GIS-Lab.info](/qa/vmap0-settl-rus/)

### <a id="Рельеф"></a>Рельеф

Данные о высоте местности в виде собственно данных разбитых по диапазонам и теневой отмывки рельефа. Разрешение 1 км.

Название слоёв: relief-color, relief-hillshade

Тип слоёв: растровый. [Условные обозначения](/images/geosample-08.gif)

Источник: [SRTM30](/qa/srtm/)

### <a id="Снимки_MODIS"></a>Снимки MODIS

Фрагмент мозаики на месяц май. Разрешение 500 метров.

Тип слоя: растровый. [Условные обозначения](/images/geosample-09.gif)

Источники: [Blue Marble](http://earthobservatory.nasa.gov/Features/BlueMarble/bmng.pdf)

### <a id=".D0.A2.D0.B5.D0.BC.D0.B0.D1.82.D0.B8.D1.87.D0.B5.D1.81.D0.BA.D0.B8.D0.B5_.D1.81.D0.BB.D0.BE.D0.B8:_.D0.BE.D1.85.D1.80.D0.B0.D0.BD.D1.8F.D0.B5.D0.BC.D1.8B.D0.B5_.D1.82.D0.B5.D1.80.D1.80.D0.B8.D1.82.D0.BE.D1.80.D0.B8.D0.B8"></a><a id="Тематические_слои:_охраняемые_территории"></a>Тематические слои: охраняемые территории

Заповедники, национальные парки, заказники федерального значения.

Название слоя: oopt

Поля: NAME_R - название, TYPE - тип, NAME_PRT_R - название участка если их несколько.

Тип слоя: векторный. [Условные обозначения](/images/geosample-10.gif)

Источники: [ЦОДП/МСоЭС/WRI](http://oopt.info/index.php?page=15)

### <a id=".D0.A2.D0.B5.D0.BC.D0.B0.D1.82.D0.B8.D1.87.D0.B5.D1.81.D0.BA.D0.B8.D0.B5_.D1.81.D0.BB.D0.BE.D0.B8:_.D0.BF.D0.BE.D1.87.D0.B2.D1.8B"></a><a id="Тематические_слои:_почвы"></a>Тематические слои: почвы

Название слоя: soils

Поля: FAOSOIL - код типов почв ([расшифровка](http://lib.berkeley.edu/EART/UCONLY/fao/South-Asia-Near-East/NOTES.DOS)), UNIT - класс, TYPE - тип, NAME - название (источник классов).

Тип слоя: векторный. [Условные обозначения](/images/geosample-11.gif)

Источники: [FAO-UNESCO Soil Map of the World, 1974](/qa/world-soil-maps/)

### <a id=".D0.A2.D0.B5.D0.BC.D0.B0.D1.82.D0.B8.D1.87.D0.B5.D1.81.D0.BA.D0.B8.D0.B5_.D1.81.D0.BB.D0.BE.D0.B8:_.D1.80.D0.B0.D1.81.D1.82.D0.B8.D1.82.D0.B5.D0.BB.D1.8C.D0.BD.D0.BE.D1.81.D1.82.D1.8C"></a><a id="Тематические_слои:_растительность"></a>Тематические слои: растительность

Название слоя: veg

Поля: TYPE - тип, SUBTYPE - подтип

Тип слоя: векторный. [Условные обозначения](/images/geosample-12.gif)

Источник: Карта растительности СССР (для высших учебных заведений) 1:4 000 000; 1990; М.

### <a id=".D0.A2.D0.B5.D0.BC.D0.B0.D1.82.D0.B8.D1.87.D0.B5.D1.81.D0.BA.D0.B8.D0.B5_.D1.81.D0.BB.D0.BE.D0.B8:_.D1.8D.D0.BA.D0.BE.D1.80.D0.B5.D0.B3.D0.B8.D0.BE.D0.BD.D1.8B"></a><a id="Тематические_слои:_экорегионы"></a>Тематические слои: экорегионы

Границы экорегионов

Название слоя: ecoregions

Поля: Weblink - ссылка на описание (англ.), Name - название субъекта, Eco_name_r - название экорегиона.

Тип слоя: векторный. [Условные обозначения](/images/geosample-13.gif)

Источник: Olson, D. M, E. Dinerstein, E.D. Wikramanayake, N.D. Burgess, G.V.N. Powell, E.C. Underwood, J.A. D'amico, I. Itoua, H.E. Strand, J.C. Morrison, C.J. Loucks, T.F. Allnutt, T.H. Ricketts, Y. Kura, J.F. Lamoreux, W.W.Wettengel, P. Hedao, & K.R. Kassem. 2001. Terrestrial Ecoregions of the World: A New Map of Life on Earth. BioScience 51:933-938 ([ссылка](http://www.worldwildlife.org/science/data/item1875.html))

### <a id="Файлы_включенные_в_набор"></a>Файлы включенные в набор

shape - векторные слои в shape-формате, используются QGIS, gvSIG, Arcview GIS, ArcGIS

tab - векторные слои в формате TAB, используются Mapinfo

sql - данные в формате SQLite/SpatiaLite

grass - данные в формате GRASS

lyr/mxd - файлы условных обозначений и проект для ArcGIS;

avl/apr - файлы условных обозначений и проект для Arcview GIS;

qml/qgs - файлы условных обозначений и проект для QGIS;

gvl/qvp - файлы условных обозначений и проект для gvSIG;

geosample-udig.umap - проект для uDig;

wor - проект для Mapinfo;

readme - описание набора данных (копия этой страницы).

## <a id="Особенности_использования_в_ПО_ГИС"></a>Особенности использования в ПО ГИС

### <a id="ArcGIS"></a>ArcGIS

Запуск проекта: geosample-arcgis.mxd. Только Windows

### <a id="Arcview"></a>Arcview

Запуск проекта: geosample-arcview.apr. Только Windows.

Не поддерживает группы слоёв, прозрачность, классификацию растров GeoTIFF. Использует растры рельефа в формате Arcinfo GRID. Для отображения данных о рельефе необходим установленный модуль Spatial Analyst.

### <a id="GeoServer"></a>GeoServer

Помимо собственного набора для скачивания, данный набор данных доступен по:

- WMS: <http://gis-lab.info:8180/geoserver/wms>
- WFS: <http://gis-lab.info:8180/geoserver/wfs>
- WCS: <http://gis-lab.info:8180/geoserver/wcs> Реализована ранняя версия WCS 1.0.0, которую не поддерживают некоторые клиенты. Известно что успешно подключиться можно из [Cadcorp SIS Map Browser](http://www.cadcorp.com/products_geographical_information_systems/map_viewer.htm) при отключенной проверке "Validate XML from server".
- [OpenLayers](/qa/geosample-ol/)

### <a id="PostGIS"></a>PostGIS

Хост: gis-lab.info\
База данных: geosample\
Логин/пароль: guest/guest

[Подробнее](/qa/openbase/)

### <a id="GRASS"></a>GRASS

Кодировка атрибутивных данных UTF-8.

При использование самих данных: распаковать в любую папку, при запуске GRASS указать:

### <a id="gvSIG"></a>gvSIG

Запуск проекта: geosample-gvsig-linux.gvp или geosample-gvsig-win.gvp.

Не поддерживает относительные ссылки, классифицированные растры, прозрачность векторных слоёв. Для правильного отображения слоёв необходим установленный русификатор. Данные архива для Windows версии должны быть распакованы в c:\\geosample, для Linux - /usr/share/geosample. Необходимо установить права на папку geosample: chmod 755 \*.

### <a id="MapWindow"></a>MapWindow

Запуск проекта: geosample-mapwindow.mwprj. Только Windows

### <a id="OpenJUMP"></a>OpenJUMP

Запуск проекта: c:\\geosample\\geosample-openjump.jmp или /usr/share/geosample/geosample-openjump-linux.jmp

Не поддерживает относительные ссылки, классифицированные растры.

### <a id="OpenLayers"></a>OpenLayers

Запуск проекта: openlayers\\geosample-ol.html. Требуется подключение к интернету.

### <a id="QGIS"></a>QGIS

Варианты запуска:

- geosample-qgis.qgs, независимо от ОС. Проект с использованием shape-файлов и растров GeoTIFF.
- geosample-grass-qgis.qgs, независимо от ОС. Проект с использованием базы данных GRASS.
- geosample-sqlite-qgis.qgs, независимо от ОС. Проект с использованием SQLite/SpatiaLite базы векторных данных и растров GeoTIFF. Для работы с относительными путями необходим QGIS 1.4.0, а лучше \[qgis-osgeo4w.html ночная сборка\]. В более ранних версиях не работает сохранение относительных путей к БД, возможна потеря слоев.

В версиях QGIS 1.3 и ниже возможна потеря слоёв из-за непонимания относительных ссылок.

### <a id="SAGA"></a>SAGA

Запуск проекта: geosample-saga.sprj. Только Windows.

### <a id="SpatiaLite_GIS"></a>SpatiaLite GIS

Работа только с векторными данными, отсутствуют группы слоёв. Для использования: распаковать в любую папку, запустить SpatiaLite GIS и открыть ранее распакованную базу (подключиться к ней).

### <a id="uDIG"></a>uDIG

Запуск проекта: указываем каталог udig-project.udig (linux), папку geosample (windows).

Не поддерживает относительные ссылки, группы слоёв, прозрачность. В версии под linux не удалось раскрасить слои, так как udig не определил поля шейп файлов. Данные архива для Windows версии должны быть распакованы в c:/geosample, для Linux - /usr/share/geosample.

## <a id="Участники_создания"></a>Участники создания

Эта страница - результат коллективного проекта, над которым работало много людей. Результат был бы невозможен без:

- [Boris](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=538) - версия данных и проекта для Mapinfo;
- [\_DR\_](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=6901) - пример данных MODIS из Blue Marble (май) и вырезка соответствующего фрагмента, проект для uDig.
- [Ace](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=6906) - проект и легенды для gvSIG;
- [vveco](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=7975) - проект и легенды для ArcGIS;
- [voltron](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=5325) - перевод векторных данных в SQLite/SpatiaLite, проект и легенды для Arcview GIS, SpatiaLite GIS;
- [anna](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=31) - перевод атрибутики слоя hydro-a;
- [Mavka](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=6850) - демо для GeoServer, WMS/WFS/OpenLayers, SAGA;
- [KolesovDmitry](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=6597) - набор для GRASS, формирование описания;
- [SS_Rebelious](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=7619) - MapWindow;
- [Geobotanic](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=8280) - перевод атрибутики слоя [почв](https://gis-lab.info/forum/viewtopic.php?f=5&t=3840);
- amuriy - tcl/tk и wxpython проекты для GRASS;
- [sim](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2) - проект для QGIS, QGIS-GRASS, OpenJUMP, общая координация, упаковка, документация.

## <a id="Ссылки_по_теме"></a>Ссылки по теме

- [GRASS sample data](http://grass.gis-lab.info/download/data.php)
