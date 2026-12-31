---
duplicateOf: '/projects/osm_shp/'
title: 'Данные OpenStreetMap в формате shape-файлов'
ann: 'Здесь можно скачать данные OpenStreetMap на регионы РФ.'
created: 2011-11-19
authors:
  - name: 'Александр Дежин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=8983'
forumThread: 8692
---

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Общая информация](#Общая_информация)
- [2 Преимущества](#Преимущества)
- [3 Условия распространения](#Условия_распространения)
- [4 Замечания по форматам выгрузки](#Замечания_по_форматам_выгрузки)
- [5 Проекты для QGIS](#Проекты_для_QGIS)
  - [5.1 qgis_mapnik](#qgis_mapnik)
  - [5.2 qgis_mapnik_lowcontrast](#qgis_mapnik_lowcontrast)
- [6 Ссылки](#Ссылки)

## <a id="Общая_информация"></a>Общая информация

В рамках данного проекта, из данных OpenStreetMap и других открытых источников создаются обновляемые наборы слоев по любой точке мира, включая страны бывшего СССР и все регионы РФ. Данные наборы слоев доступны в форматах ESRI Shapefile, Mapinfo TAB, GeoJSON, что позволяет использовать их практически в любой ГИС.

<table bgcolor="Lightblue">
<tbody><tr>
<td>Создано в
</td>
<td><a href="http://nextgis.ru" rel="nofollow"><img alt="Nextgis.png" src="/images/wiki/_shared/Nextgis.png" decoding="async" width="100" height="33"></a>
</td>
<td>Веб ГИС для вашей организации по доступной цене
</td></tr></tbody></table>

После 12 сентября 2012 года, данные публикуются под лицензией [ODBL](http://www.opendatacommons.org/licenses/odbl). Подробнее о ваших правах и обязанностях можно почитать в [Legal FAQ](http://wiki.openstreetmap.org/wiki/Legal_FAQ).

Данные для загрузки: <http://data.nextgis.com/ru/>\
Cписок слоев: <http://data.nextgis.com/ru/layer/>

Система координат данных: WGS84\
Проекция: широта/долгота

## <a id="Преимущества"></a>Преимущества

Эти данные обладают рядом особенностей и преимуществ относительно исходных данных в формате OSM XML:

- Данные представлены в распространенных ГИС форматах
- Добавлены готовые проекты для ГИС, благодаря которым данные можно немедленно начинать использовать в ГИС
- Данные разбиты по слоям, у каждого слоя своя четкая структура атрибутов ([посмотреть](https://docs.google.com/spreadsheets/d/1F83dtRH8c7O83E55ox3Kfh8Ibbh2TFL70nF5Iw_33d0/edit?usp=sharing))
- Объекты слоёв административно-территориального деления и населенных пунктов имеют коды ОКТМО (источник - Росстат)
- Добавлены стили, условные обозначения

Дополнительные слои, отсутствующие в таком виде в исходных данных:

- Административно-территориальное деление в форме обрезанной по границе суши (исходный вариант так же сохранён)
- Береговые линии, границы суши и водной поверхности

## <a id="Условия_распространения"></a>Условия распространения

Сервис платный.

Можно заказать:

- разовую платную выгрузку, стоимость от 150р.
- регулярную выгрузку с периодичностью раз в день, каждую неделю или месяц (до полугода).
- выгрузку по произвольному контуру, стоимость от 300р.

Актуальность исходной базы данных - текущий день.

Оплата осуществляется банковской картой или Яндекс.Деньги.

Выгрузка данных выполняется сразу после заказа. Готовность данных - в среднем 30 минут.

## <a id="Замечания_по_форматам_выгрузки"></a>Замечания по форматам выгрузки

- ESRI Shape ([пример](https://nextgis.com/data/examples/shapefile-example.7z))
  - Кодировка атрибутивной информации - UTF-8
  - В комплект включен проект для QGIS (файл \*.qgs) или проект для ArcGIS (файл \*.mxd)
- GeoJSON ([пример](https://nextgis.com/data/examples/geojson-example.7z))
  - Кодировка атрибутивной информации - UTF-8
  - В комплект включен проект для QGIS (файл \*.qgs)
- ESRI Geodatabase ([пример](https://nextgis.com/data/examples/geodatabase-arcgis-example.7z)))
  - Кодировка атрибутивной информации - UTF-8
  - В комплект включен проект для ArcGIS (файл \*.mxd)
- Mapinfo TAB ([пример](https://nextgis.com/data/examples/mapinfo-example.7z))
  - Кодировка атрибутивной информации - Windows 1251 (CP1251)
  - В комплект включены проект для Mapinfо (файл \*.wor)
- CSV ([пример](https://nextgis.com/data/examples/csv-example.7z))
  - Кодировка атрибутивной информации - UTF-8
- PDF ([пример](https://nextgis.com/data/examples/pdf-example.pdf))
  - Максимальный размер листа - 3 на 3 метра.
  - Для большей детализации рекомендуется заказывать не целый регион, а конкретную область с помощью инструмента [указания области](http://data.nextgis.com/osmshp/custom_region).

Возможна выгрузка и в другие форматы по запросу.

## <a id="Проекты_для_QGIS"></a>Проекты для QGIS

В архивы с данными в формате ESRI Shape и GeoJSON включаются несколько вариантов проектов для QGIS.

<table class="wikitable" width="100%">
<tbody><tr>
<td width="0%"><a href="/images/wiki/_shared/OSM_shp_qgis_mapnik.png" class="image"><img alt="OSM shp qgis mapnik.png" src="/images/wiki/_shared/OSM_shp_qgis_mapnik.png" decoding="async" width="300" height="210"></a>
</td>
<td width="100%" style="vertical-align:top">
<h4><span class="mw-headline" id="qgis_mapnik">qgis_mapnik</span></h4>
<p>Этот вариант проектов был разработан <a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8933">old_Bibigon</a> в рамках <a rel="nofollow" class="external text" href="/qa/osm-qgis-projects/">отдельного проекта</a>.
</p>
</td></tr>
<tr>
<td><a href="/images/wiki/_shared/OSM_shp_qgis_mapnik_lc.png" class="image"><img alt="OSM shp qgis mapnik lc.png" src="/images/wiki/_shared/OSM_shp_qgis_mapnik_lc.png" decoding="async" width="300" height="210"></a>
</td>
<td width="100%" style="vertical-align:top">
<h4><span class="mw-headline" id="qgis_mapnik_lowcontrast">qgis_mapnik_lowcontrast</span></h4>
<p>Вариант оформления предоставленный пользователем <a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8650">sanyasi</a> и дополненный пользователем <a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=11960">gisuser</a> на форуме. Аналогично предыдущему варианту оформления - тоже вариации на тему слоя Mapnik в OpenStreetMap, но с пониженной контрастностью, что может быть удобно в случае использования в качестве базовой карты.
</p>
</td></tr></tbody></table>

## <a id="Ссылки"></a>Ссылки

- [Обратная связь](http://nextgis.ru/contact)
