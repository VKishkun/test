---
title: 'Каталог данных OrbView-3'
ann: 'Описание индексного каталога данных Orbview-3 свободно доступных через EarthExplorer USGS'
created: 2011-01-11
authors:
  - name: 'Максим Дубинин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2'
forumThread: 9391
---

9 января USGS [объявило](http://www.usgs.gov/newsroom/article.asp?ID=3070) о том, что стали общедоступны данные OrbView-3 за 2003-2007 гг. Доступ к самим данным дистанционного зондирования осуществляется через инструмент [EarthExplorer](http://earthexplorer.usgs.gov/).

Данные OrbView-3 полученные USGS от компании GeoEye ограничены периодом Сентрябрь 2003 - Март 2007. Платформа OrbView-3 была выведена GeoEye из рабочего состояния 23 апреля 2007 из-за технических проблем на борту. Орбита OrbView-3 постепенно снижалась пока аппарат не сгорел над Тихим Океаном 13 марта 2011. USGS предложило спасти данные OrbView-3 после того, как GeoEye объявила, что она перестанет поддерживать доступ к этим данным в 2011 году. Исследование проведенное USGS показало ценность данных и то, что данные дополняли другие наборы поддерживаемые EROS. В настоящий момент, данные проходят процедуру улучшения, это займет время, но через некоторое время появятся улучшенные продукты на базе данных доступных в текущий момент.

Данные не орторектифицированы. На текущий момент, орторектификация выполняется только для отдельных сцен по запросу (on-demand). Одно из препятствий - отсутствие системных данных по наземной привязке. Единственные данные, которые доступны на данный момент - точки привязки Landsat с точностью +/- 30 метров.

Про орторектификацию по имеющимся данным можно найти в статьях [Ортокоррекция данных OrbView-3 с помощью GDAL](/qa/orbview3-ortho-gdal/ "Ортокоррекция данных OrbView-3 с помощью GDAL") и [Ортокоррекция космических снимков в wxGIS](/qa/ortho-wxgis/ "Ортокоррекция космических снимков в wxGIS").

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Лицензия](#Лицензия)
- [2 Количество данных](#Количество_данных)
- [3 Каталог данных](#Каталог_данных)
- [4 Метаданные](#Метаданные)
- [5 Разграфка блоков](#Разграфка_блоков)

### <a id="Лицензия"></a>Лицензия

По видимому из-за организационной ошибки на данный момент (13.01.2011) к данным прилагается лицензия очень сильно ограничивающая свободу использования данных. Ознакомиться с [лицензией](/data/orbview-meta/unrestricted_license.txt) прилагаемой на данный момент. Текущая лицензия является более запретительной чем даже коммерческая лицензия GeoEye ([пример](/data/orbview-meta/geoeye_license_commercial_2007.txt) коммерческой лицензии).

Согласно заявлениям по крайней мере двух сотрудников USGS лицензия данных - Public Domain, что означает что данные можно свободно копировать, распространять, использовать для создания производных продуктов и продавать ([ссылка](http://lists.openstreetmap.org/pipermail/talk/2012-January/061546.html)).

```
-------- Original Message --------
Subject:     Re: Fw: OrbView-3 free images?
Date:     Wed, 11 Jan 2012 15:18:50 -0600
From:     GS-N-EDC Customer Services <custserv at usgs.gov>
CC:     Karen A Peterson <kapeterson at usgs.gov>

...
USGS EROS received approximately 180,000 OrbView-3 image "segments'. The data that was delivered by GeoEye was a L1B "Basic Enhanced" radiometrically corrected format.

It is now available to the general public for download at no charge from the EarthExplorer site. http://earthexplorer.usgs.gov

Yes, it is public domain. There is no legal requirement for users to acknowledge or credit USGS as the source for public domain information, but they may wish to do so as a courtesy. If you wish to acknowledge or credit USGS as an information source of data or products, use a line of text as show below. _http://eros.usgs.gov/#/About_Us/Customer_Service/Data_Citation_

"*Data available from the U.S. Geological Survey*"

Please see this page for further information and details: _http://www.usgs.gov/visual-id/credit_usgs.html_
...
```

### <a id="Количество_данных"></a>Количество данных

На данный момент в каталоге OrbView-3 насчитывается 181366 сцен.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/orbview3/Orbview3-coverage-counts.gif" class="image"><img alt="" src="/images/wiki/orbview3/Orbview3-coverage-counts.gif" decoding="async" width="700" height="352" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/orbview3/Orbview3-coverage-counts.gif" class="internal" title="Увеличить"></a></div>Покрытие данными (красным) и количество сцен в блоке (градации зеленого)</div></div></div>

### <a id="Каталог_данных"></a>Каталог данных

Здесь можно получить слой, который можно использовать в ГИС, чтобы получить быстрый ответ на вопрос, покрыта ли моя территория свободнодоступными снимками OrbView. Слой показывает данные на весь мир. Каталог данных можно скачать как:

- слой в формате Shape [http://gis-lab.info/data/orbview-meta/orbview3-catalog-shp.7z](/data/orbview-meta/orbview3-catalog-shp.7z) (~17 Mb)

Загрузить скрипт, использовавшийся для создания каталога в формате Shape можно [здесь](/programs/python/orbview3_catalog_maker.7z)

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/orbview3/Orbview3-coverage.gif" class="image"><img alt="" src="/images/wiki/orbview3/Orbview3-coverage.gif" decoding="async" width="700" height="352" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/orbview3/Orbview3-coverage.gif" class="internal" title="Увеличить"></a></div>Покрытие данными (красным) и номера блоков</div></div></div>

### <a id="Метаданные"></a>Метаданные

Все метаданные по блокам 20х20 градусов можно скачать здесь: [http://gis-lab.info/data/orbview-meta](/data/orbview-meta)

Все метаданные одним архивом: [http://gis-lab.info/data/orbview-meta/orbview3-meta.7z](/data/orbview-meta/orbview3-meta.7z)

### <a id="Разграфка_блоков"></a>Разграфка блоков

Слой каталога был получен посредством импорта метаданных полученных через сервис EarthExplorer. Получение данных осуществлялось блоками 20 на 20 градусов, чтобы избежать ограничения на 10 тыс. сцен на запрос.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/orbview3/Grid20deg.gif" class="image"><img alt="Grid20deg.gif" src="/images/wiki/orbview3/Grid20deg.gif" decoding="async" width="700" height="353" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/orbview3/Grid20deg.gif" class="internal" title="Увеличить"></a></div></div></div></div>
