---
title: 'Базовая оценка транспортной доступности средствами GRASS GIS и QGIS'
ann: 'Построение карт транспортной доступности на основе данных OpenStreetMap средствами открытых геоинформационных систем GRASS GIS и QGIS'
created: 2017-05-29
authors:
  - name: 'Эдуард Казаков'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=16669'
forumThread: 22712
---

Картографирование транспортной доступности на основе данных о дорожной сети - одна из классических задач ГИС. Наиболее распространенным способом моделирования транспортной доступности является построение изохрон - линий равных затрат времени на преодоление пространства относительно заданных точек. В представленной статье обсуждается алгоритм построения изохрон по данным [OpenStreetMap](http://www.openstreetmap.org/) с использованием открытых ГИС [GRASS GIS](https://grass.osgeo.org/) и [QGIS](http://qgis.org/ru/site/). В QGIS будет осуществляться подготовка данных и картографическое представление результатов, а в GRASS собственно моделирование. Всю работу можно выполнить целиком в GRASS, но, по мнению автора, общие манипуляции геоданными и представление картографических материалов удачнее и удобнее реализованы в QGIS.

Описываемые в статье действия выполнялись в средах Ubuntu 14.04 LTS и Windows 8.1 (x64), GRASS GIS 7.2, QGIS 2.14.

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Получение и подготовка данных](#Получение_и_подготовка_данных)
  - [1.1 Загрузка данных OSM](#Загрузка_данных_OSM)
  - [1.2 Первичная подготовка данных в QGIS](#Первичная_подготовка_данных_в_QGIS)
  - [1.3 Определение транспортных характеристик данных о дорожной сети в QGIS](#Определение_транспортных_характеристик_данных_о_дорожной_сети_в_QGIS)
  - [1.4 Подготовка данных через командную строку и утилиты GDAL/OGR](#Подготовка_данных_через_командную_строку_и_утилиты_GDAL/OGR)
- [2 Моделирование транспортной доступности](#Моделирование_транспортной_доступности)
  - [2.1 Подготовка проекта и данных в GRASS](#Подготовка_проекта_и_данных_в_GRASS)
  - [2.2 Создание изохрон](#Создание_изохрон)
- [3 Представление результатов в QGIS](#Представление_результатов_в_QGIS)

## <a id="Получение_и_подготовка_данных"></a>Получение и подготовка данных

Для осуществления расчётов нам потребуется набор векторных линейных геоданных, содержащий информацию о дорожно-транспортной сети исследуемой территории. Заполучить подобную информацию можно различными способами: приобрести у специализированных поставщиков, найти в одном из источников открытых данных, оцифровать атлас автомобильных дорог, нарисовать по космическому снимку, и так далее (не забывайте про лицензии данных!). В данном случае мы воспользуемся данными OSM как достаточно качественными и подробными, и, что важно, доступными бесплатно и легально. Начать знакомство с OSM вы можете с [этой страницы](http://wiki.openstreetmap.org/wiki/RU:%D0%9E_%D0%BF%D1%80%D0%BE%D0%B5%D0%BA%D1%82%D0%B5). Этап подготовки данных являются ключевым: помимо технических этапов, здесь нам предстоит определить транспортные характеристики, которые будут использованы для моделирования.

Для демонстрации принципов базового транспортного моделирования рассмотрим Тосненский район Ленинградской области. Транспорт: автомобиль.

### <a id="Загрузка_данных_OSM"></a>Загрузка данных OSM

Для загрузки данных OSM существует множество возможностей. Одним из наиболее простых способов является загрузка уже подготовленных наборов данных по слоям в формате ESRI Shapefile. Популярные сервисы в сети: [Geofabrik](http://download.geofabrik.de/), где вы можете найти комплекты данных на весь мир, и [NextGIS](http://data.nextgis.com/osmshp/), где вы найдёте вместе с данными оформленные QGIS-проекты по субъектам РФ и странам СНГ. Также удобный способ быстро получить данные OSM - воспользоваться одним из соответствующих плагинов для QGIS, например, [OSMDownloader](http://plugins.qgis.org/plugins/OSMDownloader/). При его установке в интерфейс QGIS добавится кнопка выделения прямоугольной области, для которой и будут загружены данные в указанное вами расположение. Для демонстрации в этой статье используется набор данных OSM от NextGIS на территорию Ленинградской области от 13 ноября 2016 года, доступный бесплатно ([загрузить](https://drive.google.com/file/d/0BztNh0nXzyjbTUpNWVl4bk15Sjg/view?usp=sharing)).

Для нашей задачи понадобятся только данные о дорожной сети (в случае работы с выгрузками NextGIS - слой *highway-line* из директории *data*; в случае работы с OSMDownloader - все загруженные объекты линейного типа, у которых в атрибуте "Highway" содержится какое-либо значение). Для оформительских задач также может быть использован набор геоданных с границами административно-территориального деления (например, для обрезки изохрон по границам района).

### <a id="Первичная_подготовка_данных_в_QGIS"></a>Первичная подготовка данных в QGIS

Для начала подготовим данные по дорожной сети: обрежем их по границам района интереса, спроецируем куда нужно, отфильтруем лишнее. Распаковываем архив *RU-LEN.7z* в удобное расположение, лучше без кириллицы и пробелов в путях. Затем запускаем QGIS и добавляем два векторных слоя из папки .../RU-LEN/data/:

- highway-line
- boundary-polygon

Нужно проявить осторожность с кодировками, и добавлять слои с кодировкой UTF-8 (кодировку можно выбрать в меню выбора векторного слоя при его добавлении). Выглядит это как-то так (цвета могут быть произвольными):

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_map_raw.png" class="image"><img alt="Grass qgis isochrones map raw.png" src="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_map_raw.png" decoding="async" width="600" height="275" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_map_raw.png" class="internal" title="Увеличить"></a></div></div></div></div>

В первую очередь, избавимся от всего лишнего. Найдём полигон Тосненского района и сохраним его в отдельный слой. Для этого в таблице атрибутов слоя *boundary-polygon* (доступно через контекстное меню слоя) найдём объект с соответствующим содержанием поля NAME. Для этого можно воспользоваться поиском по запросу, либо просто отсортировать колонку и выделить нужную строку. Затем через контекстное меню слоя выбираем "Сохранить как", определяя новое расположение для файла с границами Тосненского района (в моём случае Tosnensky_boundary.shp), и не забываем активировать флаг "Сохранить только выделенные объекты".

<div class="thumb tnone"><div class="thumbinner" style="width:402px;"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_table_selection.png" class="image"><img alt="Grass qgis isochrones table selection.png" src="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_table_selection.png" decoding="async" width="400" height="498" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_table_selection.png" class="internal" title="Увеличить"></a></div></div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:402px;"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_save_as.png" class="image"><img alt="Grass qgis isochrones save as.png" src="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_save_as.png" decoding="async" width="400" height="445" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_save_as.png" class="internal" title="Увеличить"></a></div></div></div></div>

Затем необходимо обрезать набор геоданных по дорожной сети по этим границам. Для этого воспользуемся инструментом обрезки (Вектор - Инструменты геообработки - Обрезка). В качестве исходного слоя выбираем *highway-line*, в качестве слоя обрезки *Tosnensky_bondary*, результат сохраняем в удобное новое расположение (в моём случае Tosnensky_roads.shp).

<div class="thumb tnone"><div class="thumbinner" style="width:402px;"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_clip.png" class="image"><img alt="Grass qgis isochrones clip.png" src="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_clip.png" decoding="async" width="400" height="260" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_clip.png" class="internal" title="Увеличить"></a></div></div></div></div>

Теперь, чтобы избежать возможных проблем с расчётом длин участков дорог (и некоторых других) в будущем, перепроецируем результирующий слой *Tosnensky_roads* в подходящую систему координат. Для расчётных задач рекомендуется использовать поперечную цилиндрическую проекцию (UTM или Гаусса-Крюгера) для вашей зоны. В данном случае используем WGS 84 / UTM zone 36N (EPSG:32636), для этого через меню "Сохранить как" создаем копию слоя *Tosnensky_roads*, в выпадающем списке "Система координат", выбрав UTM zone 36N и задав удобное расположение для нового файла (Tosnensku_roads_utm).

<div class="thumb tnone"><div class="thumbinner" style="width:402px;"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_reproject_roads.png" class="image"><img alt="Grass qgis isochrones reproject roads.png" src="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_reproject_roads.png" decoding="async" width="400" height="448" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_reproject_roads.png" class="internal" title="Увеличить"></a></div></div></div></div>

Аналогичным образом перепроецируем слой с границами Тосненского района, на всякий случай (получаем дополнительно Tosnensky_boundary_utm). Данные почти готовы! Теперь нужно отфильтровать геоданные по дорогам с учётом требований к моделированию. Это первый тематический шаг подготовки: **отбор только тех объектов дорожной сети, которые могут быть использованы для перемещения предполагаемыми транспортными средствами**. Здесь вы должны решить, по объектам каких типов будет разрешено перемещаться, например, для моделирования пешеходного движения можно оставить все типы дорог; для легковых автомобилей исключить пешеходные дорожки, тропы, просеки; для грузовых автомобилей исключить дороги с соответствующими ограничениями на массу, и так далее. Шаг этот очень ответственный. При этом подход к фильтрации сильно зависит от качества исходных данных и их детализации. Вспоминаем, что имеем дело с OSM, где различия между объектами существуют на уровне тегов, которые записаны в таблице атрибутов в поле HIGHWAY. Посмотрим на список уникальных значений для нашего набора данных:

```
path steps footway residential primary service unclassified secondary road track construction tertiary raceway tertiary_link trunk secondary_link proposed pedestrian bridleway primary_link living_street trunk_link
```

Все эти теги [описаны на ресурсах OSM](http://wiki.openstreetmap.org/wiki/Key:highway), даже с картинками. Нам ещё предстоит вернуться к этим описаниям, а сейчас важно определить, по объектам каких типов может нормально передвигаться легковой автомобиль, а по каким нет. Очевидно, что нужно исключить объекты следующих типов (пригодны только для пешеходов, проектируются, строятся и т.д.):

```
path, steps, footway, construction, proposed, pedestrian, bridleway
```

Также много объектов с типом *unclassified*. При осуществлении серьезной работы, конечно, стоит прояснить природу каждого из таких объектов по вспомогательным данным (и внести информацию в OSM, конечно же). В данном случае оставим их как подходящие для работы. Объекты всех отобранных типов нужно удалить. Для этого переходим в таблицу атрибутов слоя Tosnensky_roads_utm, выбираем инструмент "Выбрать по выражению" и формируем запрос вида:

```
"HIGHWAY" IN (  'path' ,  'steps' ,  'footway' ,  'construction' ,  'proposed' ,  'pedestrian' ,  'bridleway' )
```

отмечая в списке, соответственно, выбранные вами типы дорог, которые должны быть проигнорированы. Нажимаем кнопку "выбрать" и видим на карте лишние дороги.

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_for_deleting.png" class="image"><img alt="Grass qgis isochrones for deleting.png" src="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_for_deleting.png" decoding="async" width="600" height="382" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_for_deleting.png" class="internal" title="Увеличить"></a></div></div></div></div>

Переходим в режим редактирования и удаляем выбранные объекты, сохраняем изменения. Если что, все исходные данные остаются в других слоях. Общая подготовка закончена.

### <a id="Определение_транспортных_характеристик_данных_о_дорожной_сети_в_QGIS"></a>Определение транспортных характеристик данных о дорожной сети в QGIS

Второй этап подготовки является самым важным и трудоёмким в реальных условиях: необходимо каждому участку дороги назначить некоторую среднюю скорость перемещения по нему. Для примера мы используем простую логику: каждому семейству объектов (по тегу) назначим общую ожидаемую скорость, не вникая в каждый отдельный объект. При серьезном исследовании, опять же, стоит более внимательно отнестись к этому этапу, по возможности используя дополнительные материалы. Итак, рассмотрим те категории, которые у нас остались после фильтрации:

- trunk - важнейшие и крупнейшие дороги, например, для нашей территории, Московское шоссе. Ожидаемая скорость 90 км/ч
- primary - крупные шоссе, следующий уровень после trunk. Ожидаемая скорость 90 км/ч
- secondary - относительно крупные дороги, следующий уровень после primary. Ожидаемая скорость 60 км/ч
- tertiary - обычные автомобильные дороги между небольшими населенными пунктами. Ожидаемая скорость 60 км/ч
- living_street - жилые зоны, где у пешеходов явное преимущество в праве передвижения. Ожидаемая скорость 15 км/ч
- residential - автомобильные дороги в жилых кварталах. Ожидаемая скорость около 40 км/ч
- service - сервисные подъезды, въезды и проч. Ожидаемая скорость 30 км/ч
- road - автомобильная дорога неизвестного типа. Примем скорость 60 км/ч
- track - грунтовые дороги, обычно для сельхоз-техники. Примем скорость 30 км/ч
- raceway - дороги для автомобильных видов спорта. Примем скорость 90 км/ч
- tertiary_link - участки, соединяющие tertiary с другими tertiary или дорогами других типов. Примем скорость 40 км/ч
- secondary_link - участки, соединяющие secondary с другими secondary или дорогами других типов. Примем скорость 40 км/ч
- primary_link - участки, соединяющие primary с другими primary или дорогами других типов. Примем скорость 40 км/ч
- trunk_link - участки, соединяющие trunk с другими trunk или дорогами других типов. Примем скорость 40 км/ч
- unclassified - дороги без тега. Примем скорость 40 км/ч

Принятые значения достаточно условны, но позволят продемонстрировать принципы дальнейшей работы. Назначаемые скорости довольно существенно зависят от конкретной территории, местного законодательства и так далее. Важно заметить, что у некоторых участков (обычно их немного) в свойствах заполнено значение MAXSPEED, оно может быть как численным (в км/ч), так и вида RU:urban. Расшифровку этих обозначений можно найти, к примеру, [здесь](http://wiki.openstreetmap.org/wiki/RU:Key:source:maxspeed) и использовать при определении скоростей. **В целом этот этап является ключевым, и в боевых условиях здесь важно внимательно и тщательно определить характеристики дорожной сети**.

Для того, чтобы применить принятые характеристики, воспользуемся калькулятором полей, запустив его из таблицы атрибутов слоя *Tosnensky_roads_utm*. Создадим новый атрибут SPEED как целочисленный и заполним его следующим выражением:

```
CASE
WHEN  "HIGHWAY" = 'trunk' THEN 90
WHEN  "HIGHWAY" = 'primary' THEN 90
WHEN  "HIGHWAY" = 'secondary' THEN 60
WHEN  "HIGHWAY" = 'tertiary' THEN 60
WHEN  "HIGHWAY" = 'living_street' THEN 15
WHEN  "HIGHWAY" = 'residential' THEN 40
WHEN  "HIGHWAY" = 'service' THEN 30
WHEN  "HIGHWAY" = 'road' THEN 60
WHEN  "HIGHWAY" = 'track' THEN 30
WHEN  "HIGHWAY" = 'raceway' THEN 90
WHEN  "HIGHWAY" = 'tertiary_link' THEN 40
WHEN  "HIGHWAY" = 'secondary_link' THEN 40
WHEN  "HIGHWAY" = 'primary_link' THEN 40
WHEN  "HIGHWAY" = 'trunk_link' THEN 40
WHEN  "HIGHWAY" = 'unclassified' THEN 40
END
```

Здесь мы проверяем принадлежность каждого объекта слоя к одной из категорий и назначаем скорость в соответствии с определенным ранее значениями. Очень удобно использовать условный оператор CASE.

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_speed_calc.png" class="image"><img alt="Grass qgis isochrones speed calc.png" src="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_speed_calc.png" decoding="async" width="600" height="382" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_speed_calc.png" class="internal" title="Увеличить"></a></div></div></div></div>

После этой операции у каждого объекта слоя есть характеристика скорости. Теперь, при необходимости, можно поправить её для отдельных объектов в таблице атрибутов с учётом изучения реальных характеристик территории. Мы этот шаг пропустим и приступим к следующему - расчёту времени, - которое потребуется для преодоления каждого отдельного участка дорожной сети. Для этого нужно сначала рассчитать длины всех объектов слоя. В калькуляторе атрибутов создаем новое поле LENGTH как десятичное число по формуле

```
$length/1000
```

<div class="thumb tnone"><div class="thumbinner" style="width:402px;"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_length_calc.png" class="image"><img alt="Grass qgis isochrones length calc.png" src="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_length_calc.png" decoding="async" width="400" height="332" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_length_calc.png" class="internal" title="Увеличить"></a></div></div></div></div>

По умолчанию расчёт длин и площадей производится в единицах проекции, т.е. в нашем случае в метрах (квадратных метрах для площади). Делением на 1000 мы приводим расстояния к километрам. Следующий шаг - расчёт времени (предпочтительно в минутах), которое потребуется для преодоления каждого отдельного участка дороги с учётом его длины и ожидаемой скорости. В калькуляторе атрибутов создаем новое поле TIME как десятичное число по формуле

```
"LENGTH"/"SPEED" * 60
```

<div class="thumb tnone"><div class="thumbinner" style="width:402px;"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_time_calc.png" class="image"><img alt="Grass qgis isochrones time calc.png" src="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_time_calc.png" decoding="async" width="400" height="306" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_time_calc.png" class="internal" title="Увеличить"></a></div></div></div></div>

### <a id="Подготовка_данных_через_командную_строку_и_утилиты_GDAL/OGR"></a>Подготовка данных через командную строку и утилиты GDAL/OGR

Альтернативным подходом при подготовке данных является использование утилит командной строки. Такой способ удобно использовать, к примеру, для автоматизации пакетной обработки большого количества наборов данных. Для осуществления вышеописанных операций понадобятся две утилиты: [ogr2ogr](http://www.gdal.org/ogr2ogr.html) и [ogrinfo](http://www.gdal.org/ogrinfo.html). Если вы работаете в среде Linux, при установленных QGIS и/или GRASS GIS, эти утилиты доступны вам из штатной системной командной строки (терминала). При работе в Windows наиболее простой способ доступа к ним - использование терминала OSGeo4W Shell, который автоматически устанавливается вместе с QGIS. Итак, после запуска терминала в Linux или OSGeo4W Shell в Windows выполняем следующие команды:

1\. Переходим в директорию, содержащую данные OSM, с помощью команды [cd](<https://en.wikipedia.org/wiki/Cd_(command)>):

```
cd <путь до папки с распакованным архивом>/RU-LEN/data
```

2\. С помощью утилиты *ogr2ogr* обрезаем слой дорог по границам Тосненского района, одновременно отфильтровывая ненужные объекты дорожной сети и проецируем результат в UTM 36N:

```
ogr2ogr -skipfailures -t_srs "EPSG:32636" Tosnensky_roads_utm.shp  highway-line.shp -clipsrc boundary-polygon.shp -clipsrcwhere "NAME = 'Тосненский район'" -nlt "LINESTRING" -sql "SELECT * FROM \"highway-line\" WHERE OGR_GEOMETRY='LINESTRING'" -sql "SELECT * FROM \"highway-line\" WHERE HIGHWAY NOT IN ('path','steps','footway','construction','proposed','pedestrian','bridleway')" -lco ENCODING=UTF-8
```

3\. Конвертируем набор данных из ESRI Shapefile в SQLite для оптимизации дальнейшей работы:

```
ogr2ogr -explodecollections -f "SQLite" -dsco SPATIALITE=YES Tosnensky_roads_utm.sqlite Tosnensky_roads_utm.shp
```

4\. Добавляем в атрибуты колонки SPEED, LENGTH, TIME:

```
ogrinfo  Tosnensky_roads_utm.sqlite -sql "ALTER TABLE tosnensky_roads_utm ADD COLUMN SPEED integer"
ogrinfo  Tosnensky_roads_utm.sqlite -sql "ALTER TABLE tosnensky_roads_utm ADD COLUMN LENGTH real"
ogrinfo  Tosnensky_roads_utm.sqlite -sql "ALTER TABLE tosnensky_roads_utm ADD COLUMN TIME real"
```

5\. Рассчитываем значения скоростей для объектов исходя из атрибута "highway":

```
ogrinfo  Tosnensky_roads_utm.sqlite -sql "UPDATE tosnensky_roads_utm SET SPEED = CASE WHEN  "highway" = 'trunk' THEN 90 WHEN  "highway" = 'primary' THEN 90 WHEN  "highway" = 'secondary' THEN 60 WHEN  "highway" = 'tertiary' THEN 60 WHEN  "highway" = 'living_street' THEN 15 WHEN  "highway" = 'residential' THEN 40 WHEN  "highway" = 'service' THEN 30 WHEN  "highway" = 'road' THEN 60 WHEN  "highway" = 'track' THEN 30 WHEN  "highway" = 'raceway' THEN 90 WHEN  "highway" = 'tertiary_link' THEN 40 WHEN  "highway" = 'secondary_link' THEN 40 WHEN  "highway" = 'primary_link' THEN 40 WHEN  "highway" = 'trunk_link' THEN 40 WHEN  "highway" = 'unclassified' THEN 40 END"
```

6\. Рассчитываем длины объектов дорожной сети

```
ogrinfo  Tosnensky_roads_utm.sqlite -sql "UPDATE tosnensky_roads_utm SET LENGTH = ST_length(GEOMETRY)/1000"
```

7\. Рассчитываем, исходя из скоростей и длин, затраты времени на преодоление объектов дорожной сети:

```
ogrinfo  Tosnensky_roads_utm.sqlite -sql "UPDATE tosnensky_roads_utm SET TIME = LENGTH/SPEED*60"
```

Теперь у нас есть для каждого участка дорожной сети оценка времени, требуемая для его преодоления. На этом подготовка данных завершена, можно приступать к моделированию и переходить в GRASS. Если вы готовили данные в QGIS, не забудьте сохранить изменения в слое и выйти из режима редактирования.

## <a id="Моделирование_транспортной_доступности"></a>Моделирование транспортной доступности

### <a id="Подготовка_проекта_и_данных_в_GRASS"></a>Подготовка проекта и данных в GRASS

Запускаем графический интерфейс GRASS GIS. В первую очередь, необходимо создать так называемую "локацию" или "область". Если вы запускаете GRASS впервые, укажите папку для хранения данных (database directory). На скриншоте ниже вы видите, что в качестве такой папки выбрана E:\\transport_article

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_project1.png" class="image"><img alt="Grass qgis isochrones project1.png" src="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_project1.png" decoding="async" width="600" height="577" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_project1.png" class="internal" title="Увеличить"></a></div></div></div></div>

Теперь нужно создать новую локацию (location). Для этого используем единственную активную кнопку *New* и попадаем в меню, где указываем название директории для хранения данных области внутри *database directory*, и заголовок для неё. Для простоты в примере использованы те же названия: "transport_article". Таким образом, в папке E:\\transport_article будет создана папка "transport_article", доступная для выбора по такому же заголовку.

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_project2.png" class="image"><img alt="Grass qgis isochrones project2.png" src="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_project2.png" decoding="async" width="600" height="368" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_project2.png" class="internal" title="Увеличить"></a></div></div></div></div>

Далее необходимо выбрать систему координат (мы уже знаем, что нам нужна UTM 36N, которую можно найти по номеру или по названию

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_project3.png" class="image"><img alt="Grass qgis isochrones project3.png" src="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_project3.png" decoding="async" width="600" height="370" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_project3.png" class="internal" title="Увеличить"></a></div></div></div></div>

Трансформацию датума на следующем шаге, при использовании UTM, можно выбрать произвольно, т.к. эффект будет одинаков (обратите внимание, что в опции с преобразованием все смещения нулевые).

<div class="thumb tnone"><div class="thumbinner" style="width:402px;"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_project4.png" class="image"><img alt="Grass qgis isochrones project4.png" src="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_project4.png" decoding="async" width="400" height="198" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_project4.png" class="internal" title="Увеличить"></a></div></div></div></div>

Далее проверяем, что все параметры правильные, и завершаем создание области.

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_project5.png" class="image"><img alt="Grass qgis isochrones project5.png" src="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_project5.png" decoding="async" width="600" height="367" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_project5.png" class="internal" title="Увеличить"></a></div></div></div></div>

По завершению создания области будет предложено установить охват и разрешение региона. Это мы сделаем позднее, а сейчас откажемся.

<div class="thumb tnone"><div class="thumbinner" style="width:402px;"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_project6.png" class="image"><img alt="Grass qgis isochrones project6.png" src="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_project6.png" decoding="async" width="400" height="165" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_project6.png" class="internal" title="Увеличить"></a></div></div></div></div>

На предложение же создать новый набор ("mapset") ответим утвердительно, и создадим его с именем *tosno*, что будет отсылкой к конкретному району исследования.

<div class="thumb tnone"><div class="thumbinner" style="width:338px;"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_project7.png" class="image"><img alt="Grass qgis isochrones project7.png" src="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_project7.png" decoding="async" width="336" height="148" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_project7.png" class="internal" title="Увеличить"></a></div></div></div></div>

В итоге в стартовом меню появляются созданные локация (tranport_article) и набор (tosno), выбрав которые можно запускать собственно GRASS (кнопка *Start GRASS session*)

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_project8.png" class="image"><img alt="Grass qgis isochrones project8.png" src="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_project8.png" decoding="async" width="600" height="577" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_project8.png" class="internal" title="Увеличить"></a></div></div></div></div>

Наконец-то, начинается что-то интересное! Для начала нужно установить плагин, который и будет ответственным за построение изохрон: [v.isochrones](https://grass.osgeo.org/grass72/manuals/addons/v.isochrones.html). Для этого обратимся к меню *Settings - Addons extensions - Install extensions from addons*.

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_extensions1.png" class="image"><img alt="Grass qgis isochrones extensions1.png" src="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_extensions1.png" decoding="async" width="600" height="184" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_extensions1.png" class="internal" title="Увеличить"></a></div></div></div></div>

В открывшемся меню в подгруппе *vector* находим модуль *v.isochrones* и устанавливаем его.

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_extensions2.png" class="image"><img alt="Grass qgis isochrones extensions2.png" src="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_extensions2.png" decoding="async" width="600" height="496" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_extensions2.png" class="internal" title="Увеличить"></a></div></div></div></div>

В консоли эта операция тоже выполняется просто:

```
g.extension extension=v.isochrones operation=add
```

Если у вас возникают какие-либо проблемы с доступом к репозиторию с модулями GRASS (плагины не доступны для загрузки через меню "extensions"), это не критично: можно загрузить исходный Python-скрипт по [ссылке](https://trac.osgeo.org/grass/browser/grass-addons/grass7/vector/v.isochrones/v.isochrones.py), и запускать модуль, обращаясь напрямую к скрипту через *File - Launch script*. При таком сценарии у вас откроется тот же графический интерфейс, который будет рассмотрен в дальнейшем.

Теперь давайте добавим в GRASS те данные, которые мы подготовили в QGIS или с помощью утилит GDAL/OGR. Для этого используем функцию импорта векторных данных ([v.in.ogr](https://grass.osgeo.org/grass72/manuals/v.in.ogr.html)) или [v.import](https://grass.osgeo.org/grass72/manuals/v.import.html). В графическом интерфейсе искомое меню открывается через *File - Import vector data - common import formats*. Выбираем наш набор геоданных "Tosnensky_roads_utm.shp" или "Tosnensky_roads_utm.sqlite":

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_import1.png" class="image"><img alt="Grass qgis isochrones import1.png" src="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_import1.png" decoding="async" width="600" height="624" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_import1.png" class="internal" title="Увеличить"></a></div></div></div></div>

```
v.import input=E:\qgis_grass_transport\data\Tosnensky_roads_utm.shp layer=Tosnensky_roads_utm output=Tosnensky_roads_utm
```

В консоли мы видим результат импорта и базовые сведения о данных, а в окне карты видим простую визуализацию.

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_map1.png" class="image"><img alt="Grass qgis isochrones map1.png" src="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_map1.png" decoding="async" width="600" height="234" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_map1.png" class="internal" title="Увеличить"></a></div></div></div></div>

Теперь создадим точечный слой, в котором будут содержаться местоположения, относительно которых требуется рассчитать изохроны. Это удобнее делать в интерактивном режиме в окне карты. Перейдем из режима 2D карты в режим оцифровки:

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_digit.png" class="image"><img alt="Grass qgis isochrones digit.png" src="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_digit.png" decoding="async" width="600" height="436" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_digit.png" class="internal" title="Увеличить"></a></div></div></div></div>

Затем в крайнем слева выпадающем списке выберем опцию создания нового векторного слоя и зададим для него какое-нибудь подходящее название, например, *start_points*. При этом атрибуты нам не нужны? и соответствующий флаг в меню создания слоя можно снять.

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_digit2.png" class="image"><img alt="Grass qgis isochrones digit2.png" src="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_digit2.png" decoding="async" width="600" height="184" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_digit2.png" class="internal" title="Увеличить"></a></div></div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:402px;"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_digit3.png" class="image"><img alt="Grass qgis isochrones digit3.png" src="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_digit3.png" decoding="async" width="400" height="166" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_digit3.png" class="internal" title="Увеличить"></a></div></div></div></div>

Теперь выбираем инструмент "Создать новую точку" и добавляем интересующие нас локации. Для демонстрации поставим точки отсчёта в центры населенных пунктов г. Тосно и г. Любань. После этого выходим из режима оцифровки, соглашаясь на сохранение изменений.

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_digit4.png" class="image"><img alt="Grass qgis isochrones digit4.png" src="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_digit4.png" decoding="async" width="600" height="419" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_digit4.png" class="internal" title="Увеличить"></a></div></div></div></div>

Обратим внимание, что теперь на вкладке Слои (Layers) имеем два набора: импортированную дорожную сеть и созданные начальные точки.

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_layers1.png" class="image"><img alt="Grass qgis isochrones layers1.png" src="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_layers1.png" decoding="async" width="600" height="226" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_layers1.png" class="internal" title="Увеличить"></a></div></div></div></div>

Продолжаем подготовку данных. Поскольку в планах у нас занятия сетевым анализом, нужно набор линейных данных преобразовать в набор сетевых данных с помощью инструмента [v.net](https://grass.osgeo.org/grass72/manuals/v.net.html), который доступен в меню Vector - Network analysis - Network preparation. Всё, что нам нужно, это применить операцию *nodes* к нашему слою "Tosnensky_roads_utm". На вкладке "Необходимо" выбираем метод *nodes*, на вкладке *Arcs* выбираем слой "Tosnensky_roads_utm@tosno", на вкладке *Опционный* задаем имя для результирующего набора. Например, "Tosnensky_roads_utm_net".

<div class="thumb tnone"><div class="thumbinner" style="width:508px;"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_vnet1.png" class="image"><img alt="Grass qgis isochrones vnet1.png" src="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_vnet1.png" decoding="async" width="506" height="451" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_vnet1.png" class="internal" title="Увеличить"></a></div></div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:509px;"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_vnet2.png" class="image"><img alt="Grass qgis isochrones vnet2.png" src="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_vnet2.png" decoding="async" width="507" height="450" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_vnet2.png" class="internal" title="Увеличить"></a></div></div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:507px;"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_vnet3.png" class="image"><img alt="Grass qgis isochrones vnet3.png" src="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_vnet3.png" decoding="async" width="505" height="450" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_vnet3.png" class="internal" title="Увеличить"></a></div></div></div></div>

```
v.net -c input=Tosnensky_roads_utm operation=nodes output=Tosnensky_roads_utm_net
```

Следующий (и последний) шаг подготовки данных - это задание региона и разрешения для моделирования с помощью модуля [g.region](https://grass.osgeo.org/grass72/manuals/g.region.html), который доступен в меню "Settings - Регион - Установить регион". На первой вкладке в выпадающем списке *Set region to match vector maps* выбираем слой "Tosnensky_roads_utm_net", созданный на предыдущем шаге, на вкладке "Границы" устанавливаем флаг "Подогнать регион под разрешение" и на вкладке "Разрешение" назначаем для "2D grid resolution" подходящее значение. Этот последний параметр очень важен - это размер ячеек сетки, до которых и будет производиться расчёт времени перемещения. Он должен быть достаточно небольшим, чтобы изохроны были плавными, но и не совсем маленьким, потому что чем подробнее сетка, тем более ресурсоёмкими получаются вычисления. Для территории подобной демонстрационной подходит размер 20 метров. Другие параметры не изменяются.

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_gregion1.png" class="image"><img alt="Grass qgis isochrones gregion1.png" src="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_gregion1.png" decoding="async" width="600" height="450" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_gregion1.png" class="internal" title="Увеличить"></a></div></div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_gregion2.png" class="image"><img alt="Grass qgis isochrones gregion2.png" src="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_gregion2.png" decoding="async" width="600" height="447" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_gregion2.png" class="internal" title="Увеличить"></a></div></div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_gregion3.png" class="image"><img alt="Grass qgis isochrones gregion3.png" src="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_gregion3.png" decoding="async" width="600" height="450" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_gregion3.png" class="internal" title="Увеличить"></a></div></div></div></div>

```
g.region vector=Tosnensky_roads_utm_net res=20 -a
```

Теперь всё готово для создания самих изохрон и некоторых других выходных данных.

### <a id="Создание_изохрон"></a>Создание изохрон

Модуль [v.isochrones](https://grass.osgeo.org/grass72/manuals/addons/v.isochrones.html) позволяет работать в двух режимах: создавать непрерывные изохроны, то есть поля затрат на перемещение (с использованием модуля *r.cost*), и просто откладывать преодолеваемое расстояние вдоль дорог (что хорошо подходит для случая, когда перемещение за пределами транспортной сети невозможно совсем - с использованиям модуля *v.net.iso*). Нас интересуют непрерывные изохроны. Запускаем модуль v.isochrones, набрав такую команду в консоли:

```
v.isochrones
```

Можно также запустить загруженный скрипт через *File - Launch script*. На первой вкладке в качестве дорожной сети выбираем сетевой набор данных "Tosnensky_roads_utm_net@tosno", название атрибута с ценой - SPEED, стартовые точки - "start_points@tosno", выбираем удобное название для слоя с изохронами (например, "isochrones_rcost"), выбираем метод *r.cost* и (важное!) собственно значения изохрон в минутах через запятую. Здесь значения могут быть любыми в зависимости от ваших задач. Зададим следующие отсечки по времени: 15, 30, 60, 90, 120 и 150 минут. Далее, на вкладке *r.cost* задаются очень важные параметры: название для поверхности времени перемещений (опциональный продукт, но очень интересный, сохраним результат в слой timemap_rcost и посмотрим, что в нем будет), скорость для преодоления пространства вне дорожной сети (вышли на обочине и пошли пешком через поле, установим 5 км/ч) и доступная для расчётов память. Обычно хватает 1000 МБ.

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_rcost1.png" class="image"><img alt="Grass qgis isochrones rcost1.png" src="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_rcost1.png" decoding="async" width="600" height="491" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_rcost1.png" class="internal" title="Увеличить"></a></div></div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_rcost2.png" class="image"><img alt="Grass qgis isochrones rcost2.png" src="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_rcost2.png" decoding="async" width="600" height="490" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_rcost2.png" class="internal" title="Увеличить"></a></div></div></div></div>

```
v.isochrones map=Tosnensky_roads_utm_net@tosno roads_layer=1 cost_column=SPEED start_points=start_points@tosno isochrones=isochrones_rcost time_steps=15,30,60,90,120,150 timemap=timemap_rcost memory=1000 method=r.cost
```

После выполнения обработки в дереве слоёв появляются два новых: изохроны и поверхность затрат времени. Это и есть искомый результат. Оформим его несколько позднее, пока просто взглянем:

<div class="thumb tnone"><div class="thumbinner" style="width:498px;"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_rcost3.png" class="image"><img alt="Grass qgis isochrones rcost3.png" src="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_rcost3.png" decoding="async" width="496" height="647" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_rcost3.png" class="internal" title="Увеличить"></a></div></div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:494px;"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_rcost4.png" class="image"><img alt="Grass qgis isochrones rcost4.png" src="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_rcost4.png" decoding="async" width="492" height="649" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_rcost4.png" class="internal" title="Увеличить"></a></div></div></div></div>

Выглядит неплохо! Изучим данные немного детальнее в QGIS, для этого экспортируем данные в стандартные ГИС-форматы с помощью команд [v.out.ogr](https://grass.osgeo.org/grass72/manuals/v.out.ogr.html) и [r.out.gdal](https://grass.osgeo.org/grass72/manuals/r.out.gdal.html), они доступы в меню File - экспорт векторного слоя и File - экспорт растрового слоя соответственно.

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_export1.png" class="image"><img alt="Grass qgis isochrones export1.png" src="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_export1.png" decoding="async" width="600" height="474" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_export1.png" class="internal" title="Увеличить"></a></div></div></div></div>

```
v.out.ogr input=isochrones_rcost@tosno output=E:\qgis_grass_transport\data\isochrones.shp format=ESRI_Shapefile
```

<div class="thumb tnone"><div class="thumbinner" style="width:526px;"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_export2.png" class="image"><img alt="Grass qgis isochrones export2.png" src="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_export2.png" decoding="async" width="524" height="460" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_export2.png" class="internal" title="Увеличить"></a></div></div></div></div>

```
r.out.gdal input=timemap_rcost@tosno output=E:\qgis_grass_transport\data\timemap.tif format=GTiff
```

Теперь можно использовать данные в других ГИС и делиться ими!

## <a id="Представление_результатов_в_QGIS"></a>Представление результатов в QGIS

Посмотрим на данные в QGIS, и оформим простую карту. Сначала добавим растровый слой *timemap.tif*, что он из себя представляет? Оказывается, это очень интересный набор данных, как бы предшествующий изохронам - растр с тем самым разрешением 20х20 метров, указанным на этапе задания области, в каждой ячейке которого хранится время в минутах, сколько туда добираться из указанных точек. Такой набор данных может быть очень полезен при разнообразном растровом анализе как один из входных слоёв.

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_rcost_result1.png" class="image"><img alt="Grass qgis isochrones rcost result1.png" src="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_rcost_result1.png" decoding="async" width="600" height="302" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_rcost_result1.png" class="internal" title="Увеличить"></a></div></div></div></div>

Слой же с изохронами содержит полигоны, охватывающие территории, соответствующие диапазонам времени перемещения: от 0 до 15, от 15 до 30, и так далее. Диапазоны мы ранее задавали самостоятельно. Важно, что в атрибутах хранятся данные о временном диапазоне, а внешние полигоны (более дальние) не содержат внутренних (ближних), такие данные открывают широкие возможности для разнообразного анализа.

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_rcost_result2.png" class="image"><img alt="Grass qgis isochrones rcost result2.png" src="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_rcost_result2.png" decoding="async" width="600" height="385" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_rcost_result2.png" class="internal" title="Увеличить"></a></div></div></div></div>

Применив простую заливку по уникальным значениям поля *traveltime* и подложив какую-нибудь базовую карту, можно быстро получить достаточно симпатичную визуализацию изохрон.

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_rcost_result3.png" class="image"><img alt="Grass qgis isochrones rcost result3.png" src="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_rcost_result3.png" decoding="async" width="600" height="454" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/isochrone-map-grass-qgis/Grass_qgis_isochrones_rcost_result3.png" class="internal" title="Увеличить"></a></div></div></div></div>

Хотя ценнее в данном случае, конечно, сами данные.

Итак, рассмотрен простой подход к транспортному моделированию способом построения изохрон в GRASS GIS. Возможности такого подхода весьма ограничены, особенно в аспектах, касающихся учёта разнородных препятствий, и так далее. Тем не менее, при внимательной подготовке исходных данных о дорожной сети, можно получать интересные результаты, которые применимы при различных сценариях анализа транспортной доступности.
