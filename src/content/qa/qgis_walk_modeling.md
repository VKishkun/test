---
title: 'Гуляем по пересеченной местности в открытых ГИС: о базовых возможностях моделирования пеших перемещений на основе QGIS, GRASS и SAGA'
ann: 'Расчёт изохрон, оптимальных маршрутов и коридоров наименьших затрат для пеших перемещений на основе цифровых моделей рельефа в QGIS 3 (с использованием модулей GRASS и SAGA)'
created: 2018-05-03
authors:
  - name: 'Эдуард Казаков'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=16669'
forumThread: 24269
---

В статье рассмотрены решения некоторых отдельных, наиболее популярных задач, связанных с моделированием пеших перемещений (людей или животных) по пересечённой местности. Потребность в такого рода моделировании часто возникает при необходимости проложить маршрут в пешем походе, определить области перемещений пределах заданных временных интервалов, а также в задачах археологии, зоологии и других дисциплин.

Рассмотрим решения для трёх базовых проблем:

1. Построение изохрон перемещений по пересеченной местности относительно одной или множества исходных точек
2. Построение оптимального (с точки зрения временных затрат) маршрута по пересеченной местности между двумя точками
3. Построение коридора оптимальных временных затрат между двумя точками

Для подготовки данных и моделирования будем использовать открытый пакет [QGIS](https://qgis.org/ru/site/) 3.0.2 с модулями [GRASS](https://grass.osgeo.org/) и [SAGA](http://www.saga-gis.org/), вызов которых доступен из панели анализа. Тестирование осуществлялось в средах Windows 10 x64 и Linux Mint 18.2 x64

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Подготовка данных](#Подготовка_данных)
- [2 Расчёт поля стоимости перемещений](#Расчёт_поля_стоимости_перемещений)
  - [2.1 С использованием модуля r.walk](#С_использованием_модуля_r.walk)
  - [2.2 С использованием альтернативных функций перемещения и r.cost](#С_использованием_альтернативных_функций_перемещения_и_r.cost)
- [3 Построение изохрон](#Построение_изохрон)
- [4 Построение оптимального маршрута](#Построение_оптимального_маршрута)
- [5 Расчёт коридора наименьших затрат](#Расчёт_коридора_наименьших_затрат)
- [6 Заключение](#Заключение)
- [7 Дополнительные сведения](#Дополнительные_сведения)

## <a id="Подготовка_данных"></a>Подготовка данных

Для демонстрации будет использоваться набор данных для территории Республики Тыва, в горной местности к северо-востоку от Кызыла. У озера Маны-Холь. В качестве источников использовались:

- Данные OpenStreetMap. Способы их загрузки неоднократно [описывались](/qa/isochrone-map-grass-qgis/#.D0.97.D0.B0.D0.B3.D1.80.D1.83.D0.B7.D0.BA.D0.B0_.D0.B4.D0.B0.D0.BD.D0.BD.D1.8B.D1.85_OSM). В статье использовалась [архивная выгрузка с NextGIS](http://data.nextgis.com/osmshp/) на Тыву. От OSM нам понадобятся границы озёр (а также, опционально, дороги, застройка, типы землепользования).
- Данные о рельефе. Чем точнее ваши данные, тем лучше. В статье использовались данные с <http://viewfinderpanoramas.org/dem3.html>, где собраны данные на весь мир с разрешением 3 секунды.
- Данные о типах подстилающей поверхности. В статье использовались данные [MODIS Global Land Cover Climatology](https://landcover.usgs.gov/global_climatology.php). Можно обойтись и без этих данных, в статье они приводятся только в целях демонстрации принципов их учёта.

Архив с данными для примера из статьи можно [загрузить здесь](https://drive.google.com/file/d/1jAjWFJJuXSk7x-AGpDejeQjlLBaanCE8/view?usp=sharing).

Итак, приступаем к подготовке данных. Для начала загрузим всё необходимое в QGIS:

- Векторные слои с препятствиями. Это могут быть любые объекты, по которым нельзя ходить. В нашем случае это только площадная гидрография из OSM (озёра, реки). Потенциально это может быть что угодно - здания, закрытые территории карьеров, военные полигоны и прочее.
- Загруженные данные по рельефу в .hgt
- Данные по типам подстилающей поверхности
- Спутниковая подложка Bing из плагина QuickMapServices для наглядности.

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_1.png" class="image"><img alt="Ogis dem walking 1.png" src="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_1.png" decoding="async" width="600" height="325" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_1.png" class="internal" title="Увеличить"></a></div></div></div></div>

Соберём данные по рельефу в единый растровый набор. Для этого воспользуемся функцией merge из GDAL - Raster miscellaneous.

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_2.png" class="image"><img alt="Ogis dem walking 2.png" src="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_2.png" decoding="async" width="600" height="505" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_2.png" class="internal" title="Увеличить"></a></div></div></div></div>

Получившийся временный слой сохраним в geotiff, с которым продолжим работу (для этого в контекстном меню слоя нужно выбрать "сохранить как". При этом в процессе сохранения произведем некоторые манипуляции. Во-первых, выберем правильную систему координат, например UTM для подходящей зоны. Для тестового участка это зона 47N (EPSG:32647). Во-вторых, для будущих задач нам потребуются данные о рельефе такие, у которых пространственное разрешение по X и Y совпадает (т.е. пиксели должны быть квадратными или почти квадратными, с пренебрежимо малой разницей). Для этого вручную устанавливаем одинаковое разрешение для обоих измерений. Проще всего приравнять большее разрешение к меньшему. Результат запишем в файл DEM.tif

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_3.png" class="image"><img alt="Ogis dem walking 3.png" src="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_3.png" decoding="async" width="600" height="402" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_3.png" class="internal" title="Увеличить"></a></div></div></div></div>

Теперь приведем к нужному виду данные о типах подстилающей поверхности. Через пункт контекстного меню "сохранить как" настраиваем нужное: устанавливаем систему координат UTM 47N и задаем новый охват равный охвату слоя с рельефом, для этого есть специальная кнопка. Всё лишнее будет отсечено. Результат сохраним в файл land_cover_cut.tif

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_4.png" class="image"><img alt="Ogis dem walking 4.png" src="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_4.png" decoding="async" width="600" height="397" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_4.png" class="internal" title="Увеличить"></a></div></div></div></div>

Слой с площадной гидрографией нам интересен во многих смыслах. Сохраним слой water-polygon в систему координат UTM 47N, называем water.geojson

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_5.png" class="image"><img alt="Ogis dem walking 5.png" src="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_5.png" decoding="async" width="600" height="235" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_5.png" class="internal" title="Увеличить"></a></div></div></div></div>

Одной из наших задач будет расчёт зон доступности озера Маны-Холь, поэтому по ходу дела получим точки его берега. Для этого выделяем в слое water это озеро, и с помощью инструмента Extract Verticies получаем слой с точками на береговой линии выделенного объекта. Сохраним его как lake-points.geojson

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_6.png" class="image"><img alt="Ogis dem walking 6.png" src="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_6.png" decoding="async" width="600" height="420" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_6.png" class="internal" title="Увеличить"></a></div></div></div></div>

Теперь поработаем со слоями препятствий на примере той же воды. На самом деле нам нужно в слое с ЦМР (DEM.tif) установить все пиксели с препятствиями в No Data. Сделать это можно множеством способов, посмотрим на один из них. Первый шаг - растеризация векторного слоя. Используем инструмент SAGA - Raster creation tools. Задаём в качестве исходного слоя water, Output Values устанавливаем в data/no-data, указываем охват равный охвату слоя DEM (это можно сделать через контекстное меню справа от поля ввода значений), а также задаём пространственное разрешение (cellsize) равным выбранному разрешению для слоя DEM, можно выбрать значение меньше.

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_7.png" class="image"><img alt="Ogis dem walking 7.png" src="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_7.png" decoding="async" width="600" height="450" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_7.png" class="internal" title="Увеличить"></a></div></div></div></div>

В результате получаем растровый слой, в котором на месте воды пиксели имеют значение 1, а во всех остальных местах - no data.

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_8.png" class="image"><img alt="Ogis dem walking 8.png" src="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_8.png" decoding="async" width="600" height="301" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_8.png" class="internal" title="Увеличить"></a></div></div></div></div>

Теперь обращаем значения data / no-data с помощью простого инструмента SAGA - Raster tools - Invert data/no-data.

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_9.png" class="image"><img alt="Ogis dem walking 9.png" src="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_9.png" decoding="async" width="600" height="195" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_9.png" class="internal" title="Увеличить"></a></div></div></div></div>

Теперь всё наоборот - там, где были объекты, теперь no-data. Во всех остальных местах пиксели имеют значение 1. Сохраним этот набор данных в water_inverted.tif

Это то, что нам нужно. Теперь можно простым способом превратить соответствующие пиксели ЦМР в no data. Для этого открываем калькулятор растров (в меню Raster), и просто перемножаем слой с ЦМР и слой water_inverted. То есть задаём такое выражение, которое расчитаем в границах DEM.tif. Результат сохраним в DEM_masked.tif.

```
"DEM@1"*"water_inverted@1"
```

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_10.png" class="image"><img alt="Ogis dem walking 10.png" src="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_10.png" decoding="async" width="600" height="485" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_10.png" class="internal" title="Увеличить"></a></div></div></div></div>

Результат - желанная ЦМР с "дырками".

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_11.png" class="image"><img alt="Ogis dem walking 11.png" src="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_11.png" decoding="async" width="600" height="355" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_11.png" class="internal" title="Увеличить"></a></div></div></div></div>

Аналогичным образом можно пометить как no-data любые другие векторные полигоны, в зависимости от ваших задач и территории. Чтобы закончить подготовку основных данных, создадим два векторных слоя (через меню Layer - Create Layer), каждый из которых будет содержать по одной точке. Один слой назовём start_point, второй end_point - это точки, между которыми мы будем строить оптимальный маршрут и коридор наименьших затрат. Также у нас уже есть слой с точками по берегу озера - относительно них будут рассчитываться зоны доступности.

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_12.png" class="image"><img alt="Ogis dem walking 12.png" src="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_12.png" decoding="async" width="600" height="359" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_12.png" class="internal" title="Увеличить"></a></div></div></div></div>

## <a id="Расчёт_поля_стоимости_перемещений"></a>Расчёт поля стоимости перемещений

Основная задача, лежащая в основе многих последующих расчётов, это получение поля стоимости перемещений, то есть такого растра, в каждой ячейке которого хранилась бы стоимость (например, в минутах) достижения этой ячейки из одной или множества заданных в пространстве точек. Для расчёта такого поля существует два подхода:

- Интерактивный расчёт стоимостей перемещения из заданных точек. Это более сложный подход, и он востребован в тех случаях, когда невозможно назначить каждой конкретной ячейке пространства определенную стоимость её пересечения (например, если пересечение ячейки в разные стороны стоит разную цену). Одна из вариаций такого подхода доступна в модуле GRASS [r.walk](https://grass.osgeo.org/grass72/manuals/r.walk.html).
- Назначение каждой ячейке базового пространства (например ЦМР) константной стоимости её пересечения, и расчёт поля стоимости от заданных точек по этим константным значениям. Это более простой подход, и его проще реализовать для произвольной функции перемещений в ГИС. В этом поможет модуль GRASS [r.cost](https://grass.osgeo.org/grass72/manuals/r.cost.html).

Попробуем разобраться с обоими подходами.

### <a id="С_использованием_модуля_r.walk"></a>С использованием модуля r.walk

Модуль r.walk предназначен непосредственно для расчёта стоимости перемещений по пересеченной местности с учётом некоторых дополнительных условий. Остановимся на основных моментах. В QGIS запустить r.walk можно через панель анализа в GRASS - raster - r.walk.points

Основные входные данные: ЦМР (elevation raster map) и слой с затратами, связанными с типом подстилающей поверхности (friction cost).

С ЦМР всё ясно, она у нас уже готова. Значения в ячейках растра с friction cost будут учитываться так: это **количество дополнительных секунд**, которые будут затрачиваться на преодоление 1 метра соответствующем пикселе. А вот такого набора данных мы ещё не подготовили! Об этом несколько позже, а пока разберёмся с другими параметрами.

Start points - точки, относительно которых будет производиться расчёт стоимостей. End points - опциональный параметр, если указать какой-то слой, то расчёт стоимостей будет прекращен по достижению алгоритмом поиска точек в этом слое.

Далее следуют настройки корневой формулы, по которой будет производиться расчёт. Процитируем, переведем и прокомментируем документацию:

Главная формула расчёта:

```
T = a*delta_S + b*delta_H_uphill + c*delta_H_moderate_downhill + d*delta_H_steep_downhill
```

где:

T - время движения в секундах,

delta S - преодолеваемое горизонтальное расстояние в метрах (берётся из ЦМР),

delta H - преодолеваемая разница высот в метрах (берётся из ЦМР),

a, b, c, d - коэффициенты, связанные с движением в разных условиях.

a: время в секундах, которое требуется для преодоления 1 метра на ровной поверхности.

b: дополнительное время в секундах, затрачиваемое на метр перемены высоты на подъёмах.

c: дополнительное время в секундах, затрачиваемое на метр перемены высоты на плавных спусках (используются положительные значения для уменьшения цены)

d: дополнительное время в секундах, затрачиваемое на метр перемены высоты на крутых спусках (используются отрицательные значения для увеличения стоимости)

Значения по умолчанию были предложены как стандартные для среднестатистического человека. Вы можете, изменяя их, моделировать перемещения для специальных категорий людей или для определенных видов зверей.

Далее определяется коэффициент Lambda для связи полученной по формуле выше T и поверхности friction cost. Связь осуществляется по формуле:

```
total cost = movement time cost + lambda * friction costs * delta_S
```

где:

movement time cost - время движения в секундах, рассчитанное по формуле выше,

lamda - обсуждаемый коэффициент,

friction costs - значение friction cost в текущем месте,

delta S - преодолеваемое горизонтальное расстояние в метрах (берётся из ЦМР),

Следующий параметр - slope factor. По сути, он участвует в формуле расчёта T как показатель перехода от плавного спуска (когда спуск ускоряет перемещение и приятен) к крутому спуску (когда уклон начинает работать наоборот, замедлять перемещение). Значение по умолчанию (-0.2125) соответствует тангенсу 12 градусов, т.е. угол склона меньше 12 градусов будет восприниматься как плавный, а больше 12 градусов - как крутой.

Параметр Maximum cumulative cost опциональный и определяет цену, по достижению которой расчёты приостанавливаются. Например, вас интересуют только территории в пределах 2 часовой доступности, тогда следует установить этот параметр равным 7200 (в секундах).

Таким образом, с помощью поверхности friction cost, коэффициентов a,b,c,d и фактора угла уклона можно достаточно гибко моделировать перемещения в рамках предлагаемой авторами модели.

Оставим значения коэффициентов по умолчанию, и займемся подготовкой поверхности friction cost. Здесь всё зависит от выбранной вами модели типов подстилающей поверхности и собственных соображений о том, какой тип как влияет на скорость перемещения. Если совсем не охота об этом размышлять, можно не использовать никакой карты типов земель и просто создать в калькуляторе растров набор данных, состоящий из одних нулей. Если дать r.walk такой растр как friction cost, то на основную формулу просто не будет накладываться никаких дополнительных ограничений. Давайте попробуем вместе. В калькуляторе растров в границах слоя DEM создадим новый растр zero_frictions.tif по формуле

```
 0
```

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_13.png" class="image"><img alt="Ogis dem walking 13.png" src="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_13.png" decoding="async" width="600" height="389" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_13.png" class="internal" title="Увеличить"></a></div></div></div></div>

И теперь запустим r.walk с этим растром в качестве friction cost, нашей ЦМР и точками береговой линии озера в качестве Start points. Все остальные параметры оставим по умолчанию, и посмотрим, какие результаты будут получены.

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_14.png" class="image"><img alt="Ogis dem walking 14.png" src="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_14.png" decoding="async" width="600" height="686" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_14.png" class="internal" title="Увеличить"></a></div></div></div></div>

После расчётов мы получаем два новых набора данных: Cumulative cost и Movement Directions.

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_15.png" class="image"><img alt="Ogis dem walking 15.png" src="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_15.png" decoding="async" width="600" height="344" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_15.png" class="internal" title="Увеличить"></a></div></div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_16.png" class="image"><img alt="Ogis dem walking 16.png" src="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_16.png" decoding="async" width="600" height="357" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_16.png" class="internal" title="Увеличить"></a></div></div></div></div>

Они оба полезны и будут использованы в дальнейших расчётах. Растр Cumulative cost в каждой ячейке содержит минимальное время перемещения от озера до этой ячейки в секундах. Растр Movement Directions содержит в каждой ячейке направление, в которые был совершен переход при расчёте Cumulative cost. По растру Cumulative cost хорошо видны неоднородности, особенно в областях с наибольшими перепадами высот. Также очевидно, что при встрече с озером (пикселями no-data) алгоритму пришлось их обходить.

Теперь попробуем учесть наши типы подстилающей поверхности. Согласно [источнику](https://landcover.usgs.gov/global_climatology.php) данных, в растре содержатся номера классов от 0 до 16, означающие следующее:

```
0	Вода (Water)
1	Вечнозелёные хвойные леса (Evergreen Needle leaf Forest)
2	Вечнозелёные широколиственные леса (Evergreen Broadleaf Forest)
3	Опадающие хвойные леса (Deciduous Needle leaf Forest)
4	Опадающие широколиственные леса (Deciduous Broadleaf Forest)
5	Смешанные леса (Mixed Forests)
6	Плотные заросли кустарников (Closed Shrublands)
7	Открытые заросли кустарников (Open Shrublands)
8	Лесистные саванны (Woody Savannas)
9	Саванны (Savannas)
10	Поля (Grasslands)
11	Постоянные болота (Permanent Wetland)
12	Сельскохозяйственные поля (Croplands)
13	Застройка, антропогенные сооружения (Urban and Built-Up)
14	Смешанные земли с лесами, кустарниками, сельскохозяйственными полями и др. (Cropland/Natural Vegetation Mosaic)
15	Снег и лёд (Snow and Ice)
16	Бесплодные земли или мало покрытые растительностью (Barren or Sparsely Vegetated)
```

Некоторые комментарии к этим классам можно найти [здесь](http://studentclimatedata.unh.edu/climate/albedo/MODISLandcoverClass_definitions.pdf) (на английском языке). Понятно, что в общем случае такая классификация достаточно условна, и желательно использовать более надежные источники, непосредственно связанные с территорией исследований, а не глобальные. Для демонстрации, впрочем, вполне подойдёт.

Для того, чтобы учесть эти типы земель в модели r.walk, нужно из растра с ключами создать растр со "штрафами" в секундах на метр (как следует из природы friction cost), соответствующими типам. Для такой задачи воспользуемся старым добрым способом с калькулятором растров (модули типа [r.reclass](https://grass.osgeo.org/grass72/manuals/r.reclass.html) не подходят, так как работают только с целыми числами). Запишем выражение:

```
("land_cover_cut@1" = 0) * 0 +
("land_cover_cut@1" = 1) * 1.5 +
("land_cover_cut@1" = 2) * 1.5 +
("land_cover_cut@1" = 3) * 1.5 +
("land_cover_cut@1" = 4) * 1.5 +
("land_cover_cut@1" = 5) * 1.5 +
("land_cover_cut@1" = 6) * 2.2 +
("land_cover_cut@1" = 7) * 0.7 +
("land_cover_cut@1" = 8) * 0.7 +
("land_cover_cut@1" = 9) * 0.5 +
("land_cover_cut@1" = 10) * 0.2 +
("land_cover_cut@1" = 11) * 3 +
("land_cover_cut@1" = 12) * 1 +
("land_cover_cut@1" = 13) * 0 +
("land_cover_cut@1" = 14) * 0.4 +
("land_cover_cut@1" = 15) * 0 +
("land_cover_cut@1" = 16) * 0
```

Логика такого выражения проста: из всех слагаемых общей суммы только одно окажется не нулевым, в нём выражение вида ("land_cover_cut@1" = N) вернёт единицу, и умножением на коэффициент мы превратим пиксель в желаемое число дополнительных секунд на метр перемещения. Коэффициенты в данном случае выбирались в целом умозрительно (на уровне "по болоту идти тяжелее всего", а заведомо отсутствующие или уже учтённые (вода) на территории классы помечены как 0), не следует использовать их как авторитетные. Подбирайте их с умом и исходя из условий своей задачи (кто перемещается и как).

Результат сохраняем в land_cover_reclassified.tif

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_18.png" class="image"><img alt="Ogis dem walking 18.png" src="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_18.png" decoding="async" width="600" height="638" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_18.png" class="internal" title="Увеличить"></a></div></div></div></div>

В результате, если покрасить результат по красному градиенту, выходит такая картина (насыщеннее цвет - тяжелее идти):

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_19.png" class="image"><img alt="Ogis dem walking 19.png" src="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_19.png" decoding="async" width="600" height="348" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_19.png" class="internal" title="Увеличить"></a></div></div></div></div>

Если запустить r.walk с новой friction cost поверхностью, результат окажется совершенно иным (оставляем все настройки без изменения, только вместо zero_frictions выбираем land_cover_reclassified). Обратите внимание на то, что максимальное время увеличилось более чем в два раза.

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_21.png" class="image"><img alt="Ogis dem walking 21.png" src="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_21.png" decoding="async" width="600" height="358" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_21.png" class="internal" title="Увеличить"></a></div></div></div></div>

Инструмент r.walk очень мощное, классическое средство для моделирования перемещений по пересеченной местности. Однако правильный подбор коэффициентов и настройка поверхности friction cost - зачастую тема для отдельного исследования.

### <a id="С_использованием_альтернативных_функций_перемещения_и_r.cost"></a>С использованием альтернативных функций перемещения и r.cost

Существуют и альтернативные функции для расчёта перемещений по пересеченной местности. Одной из популярных является функция Тоблера для походов (Tobler's hiking function). Она связывает уклон поверхности и скорость перемещения по ней следующей формулой:

<div class="thumb tnone"><div class="thumbinner" style="width:402px;"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_22.png" class="image"><img alt="Ogis dem walking 22.png" src="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_22.png" decoding="async" width="400" height="95" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_22.png" class="internal" title="Увеличить"></a></div></div></div></div>

Где

<div class="thumb tnone"><div class="thumbinner" style="width:402px;"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_23.png" class="image"><img alt="Ogis dem walking 23.png" src="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_23.png" decoding="async" width="400" height="125" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_23.png" class="internal" title="Увеличить"></a></div></div></div></div>

И приняты обозначения:

```
W - скорость движения (км/ч),
dh - разница высот,
dx - расстояние,
S - уклон,
θ - угол уклона.
```

Построим график этой функции, выделив вертикальной линией угол уклона в 0 градусов:

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_24.png" class="image"><img alt="Ogis dem walking 24.png" src="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_24.png" decoding="async" width="600" height="324" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_24.png" class="internal" title="Увеличить"></a></div></div></div></div>

Логика функции ясна. Она ассиметрична относительно плоскости и наибольшая скорость достигается при уклоне вниз на примерно 2.86 градуса. Функция достаточно популярная, можно найти [научные публикации](https://gis.e-education.psu.edu/sites/default/files/capstone/Irtenkauf_596B_20140430.docx), связанные с оценкой её точности по эмпирическим данным.

Однако её ассиметричность для моделирования в ГИС крайне неудобна, если учесть, каким именно образом мы считаем углы уклона по DEM (у каждого пикселя мы определяем интегральный угол уклона, при использовании данной функции же важно, в какую именно сторону мы движемся по этому склону). Для полноценной реализации необходима интерактивная функция, как r.walk. Тем не менее мы можем, совершив некоторые допущения, рассчитать необходимое и по статическим характеристикам. Давайте предположим, что в задаче нашего моделирования каждый пиксель DEM используется для навигации во все стороны, и вниз, и вверх (что справедливо, если мы рассчитываем стоимость передвижения не только от начальной точки, но и обратно к ней). Тогда на каждом значении уклона можно просто осреднять значения функции Тоблера для положительного и отрицательного значений этого уклона. Например, если по DEM в пикселе был расчитан угол уклона равный 11 градусов, искомой скоростью перемещения будет среднее из значений функции Тоблера для уклонов в 11 и -11 градусов. Посмотрим, как функция поведёт себя в таком случае:

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_25.png" class="image"><img alt="Ogis dem walking 25.png" src="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_25.png" decoding="async" width="600" height="324" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_25.png" class="internal" title="Увеличить"></a></div></div></div></div>

Возьмём такую "осредненную" функцию за основу и построим модель перемещений согласно ей. Для этого возвращаемся в QGIS, и для начала расчитаем уклоны по маскированной ЦМР (DEM_masked). Для этого воспользуемся функцией Raster Terrain Analysis - Slope из панели анализа.

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_26.png" class="image"><img alt="Ogis dem walking 26.png" src="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_26.png" decoding="async" width="600" height="378" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_26.png" class="internal" title="Увеличить"></a></div></div></div></div>

Полученный слой в каждой ячейке содержит угол уклона в градусах. С помощью калькулятора растров рассчитаем тангенсы эти углов, предварительно преобразовав их в радианы. Результирующий слой назовём Slope_real.tif

```
tan ("Slope@1" / 180.0 * 3.141592)
```

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_27.png" class="image"><img alt="Ogis dem walking 27.png" src="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_27.png" decoding="async" width="600" height="389" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_27.png" class="internal" title="Увеличить"></a></div></div></div></div>

Посмотрим на результат:

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_28.png" class="image"><img alt="Ogis dem walking 28.png" src="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_28.png" decoding="async" width="600" height="346" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_28.png" class="internal" title="Увеличить"></a></div></div></div></div>

К такому слою уже можно применять усредненную функцию Тоблера. Отдельно рассчитывать тангенсы отрицательных уклонов не нужно благодаря свойству tan(-A) = -tan(A). Запишем наконец в калькуляторе растров полное выражение!

```
(6*(2.718281^(-3.5*abs("Slope_real@1"+0.05))) + 6*(2.718281^(-3.5*abs(-1.0*"Slope_real@1"+0.05)))) / 2.0
```

Здесь было замечено, что растровый калькулятор QGIS иногда генерирует странные значения на таких сложных выражениях, проверьте ваш результат, в нём не должно быть ячеек со значениями больше 5.5. Если они есть, то калькулятор дал сбой, но это не беда, всегда можно воспользоваться калькулятором растров SAGA, который доступен в панели анализа как SAGA - Raster calculus - Raster calculator. Там выражение несколько изменится, вместо Slope_real@1 запишем a, предварительно выбрав его в списке как основной растр для расчётов.

```
(6*(2.718281^(-3.5*abs(a+0.05))) + 6*(2.718281^(-3.5*abs(-1.0*a+0.05)))) / 2.0
```

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_30.png" class="image"><img alt="Ogis dem walking 30.png" src="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_30.png" decoding="async" width="600" height="370" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_30.png" class="internal" title="Увеличить"></a></div></div></div></div>

Примечание: Некоторые версии SAGA отказываются выполнять расчёт, если ничего не выбрано в меню Additional layers. Если вы получаете ошибку keyerror "XGRIDS", просто выберите в это поле любой слой, в формуле же ссылаться на него совершенно не обязательно.

Результат сохраним как Tobler_speed.tif, так как в результирующем растре каждая ячейка будет хранить усредненную скорость перемещения по ней. Выглядит он так. В данном случае, чем насыщеннее цвет, тем быстрее скорость перемещения.

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_31.png" class="image"><img alt="Ogis dem walking 31.png" src="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_31.png" decoding="async" width="600" height="367" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_31.png" class="internal" title="Увеличить"></a></div></div></div></div>

Теперь пересчитаем скорость перемещения во время с учётом пространственного разрешения. Пространственное разрешение смотрим в свойствах слоя, оно равно 59.129х59.129 метров. Для пересчёта в минуты воспользуемся простой формулой (вместо 0.059129 подставляете пространственное разрешение своего набора данных в километрах), в которой учтём увеличение преодолеваемого расстояния с увеличением уклона (для этого поделим разрешение на косинус уклона), и переведем часы в минуты:

```
(0.059129 / cos ("Slope@1"*3.141592/180.0)) / "Tobler_speed@1" * 60.0
```

Результат сохраняем как Tobler_minutes - теперь каждая ячейка содержит время в минутах, которое требуется для её преодоления.

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_32.png" class="image"><img alt="Ogis dem walking 32.png" src="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_32.png" decoding="async" width="600" height="389" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_32.png" class="internal" title="Увеличить"></a></div></div></div></div>

На этом этапе можно добавить коэффициенты, в зависимости от задач, которые вы решаете. Если вы хотите просто изменять скорость перемещений, в калькуляторе растров достаточно умножать растр скоростей или минут на нужный коэффициент. Если необходимо учесть типы ландшафтов, вы готовите растр с коэффициентами замедления путём реклассификации карты типов земель, как это было в случае с r.walk, и умножаете растр скоростей или минут на него. Поскольку ничего нового в этой процедуре уже нет, её осуществление оставим на самостоятельную работу. Помните также о том, что у нас в наличии есть слой с уклонами, который также можно использовать в формулах с коэффициентами.

Основная задача - в конце концов получить растр, содержащий в каждой ячейке затраты на её преодоление в минутах. В базовом виде это набор данных Tobler_minutes, который мы только что рассчитали.

Последний шаг - расчёт собственно ценовой поверхности перемещений относительно нашего озера. В этом поможет модуль [r.cost](https://grass.osgeo.org/grass72/manuals/r.cost.html), доступный в GRASS - Raster - r.cost в панели анализа. Он устроен гораздо проще, чем r.walk, но требует на вход поверхность со стоимостями преодоления каждой ячейки (которая у нас уже есть). В качестве Unit cost layer выбираем Tobler_minutes, из многообразия способов задать начальные точки выбираем слой lake_points в поле Start points, также активируем флаг "Use the Knight's move" - он позволит получить более точные результаты. Запускаем!

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_33.png" class="image"><img alt="Ogis dem walking 33.png" src="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_33.png" decoding="async" width="600" height="529" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_33.png" class="internal" title="Увеличить"></a></div></div></div></div>

В результате получаем уже знакомые наборы данных - Cumulative cost относительно исходных точек, и Movement Directions. Но теперь мы использовали собственную функцию!

Отметим ещё раз, что при использовании r.walk вы получите **время в секундах**, а при использовании второго подхода с r.cost - в тех единицах, к которым приведёте скорости сами.

## <a id="Построение_изохрон"></a>Построение изохрон

При наличии растра Cumulative cost построение изохрон - тривиальная задача. Для этого можно воспользоваться любым штатным инструментом построения изолиний по поверхностям, например SAGA - Vector \<-\> Raster - Contour lines в панели анализа. Зададим расстояние между изолиниями в 120 минут, и построим их для поверхности Cumulative cost, полученной по функции Тоблера. С тем же успехом мы могли использовать результат, полученный в r.walk.

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_34.png" class="image"><img alt="Ogis dem walking 34.png" src="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_34.png" decoding="async" width="600" height="367" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_34.png" class="internal" title="Увеличить"></a></div></div></div></div>

Настроив отображение, получаем такую картину (участвуют слои Bing Satellite, озёра, Cumulative cost по Тоблеру и изолинии по нему же).

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_35.png" class="image"><img alt="Ogis dem walking 35.png" src="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_35.png" decoding="async" width="600" height="408" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_35.png" class="internal" title="Увеличить"></a></div></div></div></div>

## <a id="Построение_оптимального_маршрута"></a>Построение оптимального маршрута

Для построения оптимального маршрута из точки в точку понадобится дополнительный модуль r.drain, доступный в GRASS - Raster - [r.drain](https://grass.osgeo.org/grass72/manuals/r.drain.html) в панели анализа. Для начала необходимо с использованием любого из описанных выше подходов (r.walk или r.cost) построить Cumulative cost поверхность для одной из точек. Используем для этого слой start_points и функцию Тоблера. Благо, у нас уже есть готовая ценовая поверхность Tobler_minutes, и остаётся лишь посчитать r.cost по ней из слоя start_points.

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_36.png" class="image"><img alt="Ogis dem walking 36.png" src="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_36.png" decoding="async" width="600" height="535" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_36.png" class="internal" title="Увеличить"></a></div></div></div></div>

По полученной поверхности Cumulative cost можно сразу посмотреть время, которое потребуется, чтобы добраться до точки в end_point - просто используем инструмент идентификации при активном слое Cumulative cost в расположении конечной точки. 862 минуты!

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_37.png" class="image"><img alt="Ogis dem walking 37.png" src="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_37.png" decoding="async" width="600" height="380" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_37.png" class="internal" title="Увеличить"></a></div></div></div></div>

Теперь запускаем модуль r.drain. В качестве слоя Elevation выбираем полученный для начальной точки Cumulative cost, затем выбираем соответствующий ей Movement Directions (оба эти слоя были получены на предыдущем шаге), затем в vector layer containing staring points выбираем векторный слой end_point, до которого будет считаться маршрут, и обязательно ставим флаг "The input raster map is a cost surface". Часто интерфейс r.drain в QGIS немного глючит, и не запускается с выбранным векторным слоем - требует явно указать координаты точки/точек в поле Map coordinates of starting point(s). Если вы наблюдаете такое поведение, то просто с помощью кнопки справа от этого поля перейдите к интерактивному целеуказанию по карте и укажите конечную точку вручную.

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_38.png" class="image"><img alt="Ogis dem walking 38.png" src="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_38.png" decoding="async" width="600" height="387" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_38.png" class="internal" title="Увеличить"></a></div></div></div></div>

В результате будут сгенерированы два слоя: Least cost path - растр, в котором ячейками со значением 1 показаны места, по которым нужно идти (все остальные ячейки no data), и Drain - векторная линия, соответствующая этому пути. Просто нарисуем Drain поверх подложки, вот и оптимальный маршрут с учётом всех условий расчёта Cumulative cost поверхности.

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_39.png" class="image"><img alt="Ogis dem walking 39.png" src="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_39.png" decoding="async" width="600" height="409" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_39.png" class="internal" title="Увеличить"></a></div></div></div></div>

## <a id="Расчёт_коридора_наименьших_затрат"></a>Расчёт коридора наименьших затрат

Трудно рассчитывать, что перемещение будет осуществляться чётко по оптимальной линии - скорее всего это будет некоторая совокупность оптимальных маршрутов, или, вернее сказать, область их содержащая. Она называется коридором наименьших затрат (Least cost corridor). Особенно часто такие коридоры строят те, кто изучает животных, рассчитывает области, где их можно вероятнее всего встретить, просчитывает пути миграции. На основе достигнутых нами ранее результатов построить такой коридор очень просто. Построим его между точками в start_point и end_point. Строим одним из описанных выше способов Cumulative cost поверхность для обеих точек (для start_point мы уже построили в предыдущем разделе), назовём их для различия Cumulative cost SP (start point) и Cumulative cost EP (end point). А теперь их просто складываем в калькуляторе растров:

```
"Cumulative cost SP@1" + "Cumulative cost EP@1"
```

Записываем результат в Cumulative_cost_both

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_40.png" class="image"><img alt="Ogis dem walking 40.png" src="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_40.png" decoding="async" width="600" height="389" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_40.png" class="internal" title="Увеличить"></a></div></div></div></div>

Получается вот такая объединенная поверхность.

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_41.png" class="image"><img alt="Ogis dem walking 41.png" src="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_41.png" decoding="async" width="600" height="352" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_41.png" class="internal" title="Увеличить"></a></div></div></div></div>

Теперь вспомним, сколько времени занимал оптимальный маршрут - порядка 860 минут. Допустим, мы готовы дать свободу в 40 дополнительных минут и посмотреть, в каких точках тогда можно будет наблюдать перемещение. То есть устанавливаем предельную цену в 900 (860+40) минут. В калькуляторе растров превратим Cumulative_cost_both в бинарный растр по порогу 900:

```
"Cumulative_cost_both@1" >= 900
```

Сохраним результат в corridor_900. Получился вот такой растр, у него в области коридора значения 0, а во всех остальных 1.

<div class="thumb tnone"><div class="thumbinner" style="width:491px;"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_42.png" class="image"><img alt="Ogis dem walking 42.png" src="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_42.png" decoding="async" width="489" height="381" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_42.png" class="internal" title="Увеличить"></a></div></div></div></div>

Теперь либо через стилизацию растра, либо через преобразование растра в вектор можно без труда получить карту и статистику по коридору. Давайте создадим вектор. Для это воспользуемся модулем Polygonize, который доступен в GDAL - Raster conversion - Polygonize в панели анализа

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_43.png" class="image"><img alt="Ogis dem walking 43.png" src="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_43.png" decoding="async" width="600" height="389" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_43.png" class="internal" title="Увеличить"></a></div></div></div></div>

Из результирующего векторного слоя удаляем все объекты, у которых значение атрибута DN = 1

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_44.png" class="image"><img alt="Ogis dem walking 44.png" src="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_44.png" decoding="async" width="600" height="469" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_44.png" class="internal" title="Увеличить"></a></div></div></div></div>

С оставшимися объектами получаем такую картину:

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_45.png" class="image"><img alt="Ogis dem walking 45.png" src="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_45.png" decoding="async" width="600" height="338" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis_walk_modeling/Ogis_dem_walking_45.png" class="internal" title="Увеличить"></a></div></div></div></div>

Заодно можем оценить площадь коридора: 1182 квадратных километра.

## <a id="Заключение"></a>Заключение

Благодаря модулям GRASS в открытых ГИС доступны мощные инструменты для моделирования перемещений по пересеченной местности, которые можно гибко настраивать, использовать большое количество дополнительных данных и адаптировать под свои задачи. Все наиболее популярные задачи - построение изохрон, расчёт оптимальных маршрутов и коридоров наименьших затрат успешно решаются и могут быть, при необходимости, автоматизированы.

## <a id="Дополнительные_сведения"></a>Дополнительные сведения

Для QGIS 2.\* существует [плагин Walking Time](https://sigsemgrilhetas.wordpress.com/plugins-qgis/walking-time/), использующий функцию Тоблера для построения маршрута.

Иногда при установке QGIS 3 под Windows из панели анализа недоступны инструменты SAGA. Для того, чтобы это исправить, можно установить QGIS через OSGeo4W Installer, выбрав в разделе desktop saga-ltr вместо saga по умолчанию.

Существует попытка переписать r.walk для моделирования по функции Тоблера, чтобы это работало честно в интерактивном режиме, а не с допущениями, принятыми нами. Познакомиться с кодом, чтобы попробовать собрать решение у себя на компьютере, вы можете здесь: <https://github.com/fxi/AccessMod_r.walk>
