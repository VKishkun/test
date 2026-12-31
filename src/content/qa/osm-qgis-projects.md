---
title: 'Готовые проекты QGIS на базе данных OSM по странам и регионам'
ann: 'Описание автоматически генерируемых проектов.'
created: 2010-05-31
authors:
  - name: 'Максим Дубинин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2'
forumThread: 5121
---

На сервере [data.nextgis.com](http://data.nextgis.com) ежедневно производится обновление и экспорт данных [OpenStreetMap](http://osm.org) в формате shape и многие другие форматы ([подробнее](/qa/osmshp/)).

На основе этих данных также ежедневно генерируются готовые к работе проекты для открытой ГИС QGIS. Минимальная версия QGIS 1.5, рекомендуется использовать [свежую ночную сборку](/qa/qgis-osgeo4w/) (для версии 1.4 и ниже характерна ошибка визуализации карты в черно-белых цветах. Проекты организованы по субъектам федерации (областям, краям, республикам).

Для начала работы, нужно просто скачать **полный набор** и открыть файл с расширением QGS. Сами данные, стили условных обозначений и набор специализированных символов входят в набор.

Для лучшего качества отрисовки рекомендуется установить опцию сглаживания. *Установки\\Параметры\\Отрисовка\\Рисовать сглаженные линии.*

Первичный вид представляет полный охват субъекта. Для отображения слоёв используются масштабные уровни, так что некоторые слои могут быть не видны на мелких масштабах.

Для отображения используется проекция Меркатора, сами данные находятся в географической проекции (широта/долгота, WGS 84). Подробнее перечень слоёв и их описание можно найти на [странице проекта](http://data.nextgis.com). Не все экспортируемые слои используются в готовых проектах.

## <a id="Примеры"></a>Примеры

Слева - полный вид региона (Кировская область), справа - увеличенный фрагмент.

[<img alt="Osm-qgis-projects-01.gif" src="/images/wiki/osm-qgis-projects/Osm-qgis-projects-01.gif" decoding="async" width="350" height="426">](/images/wiki/osm-qgis-projects/Osm-qgis-projects-01.gif)[![Osm-qgis-projects-02.gif](/images/wiki/osm-qgis-projects/Osm-qgis-projects-02.gif)](/images/wiki/osm-qgis-projects/Osm-qgis-projects-02.gif)

Дальнейшее увеличение, вид с домами и полезной информацией (продолжите увеличивать чтобы появились номера домов).

[![Osm-qgis-projects-03.gif](/images/wiki/osm-qgis-projects/Osm-qgis-projects-03.gif)](/images/wiki/osm-qgis-projects/Osm-qgis-projects-03.gif)

## <a id="Иконки"></a>Иконки

Библиотека иконок для точечных символов скомпилирована из различных открытых источников:

1. [иконки OpenStreetMap](http://svn.openstreetmap.org/applications/share/map-icons/svg)
2. [osmarender](http://svn.openstreetmap.org/applications/rendering/osmarender/stylesheets/symbols)
3. [SJJB Management](http://www.sjjb.co.uk/mapicons/)
4. [openclipart](http://openclipart.org)
5. [U.S. Park Service](http://www.nps.gov/hfc/carto/map-symbols.htm)

## <a id="Ссылки_по_теме"></a>Ссылки по теме

- [Данные OpenStreetMap в формате shape-файлов](http://data.nextgis.com)
- [Карты для приборов Garmin](/data/mp/)
