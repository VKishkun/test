---
title: 'Данные по тепловым аномалиям MOD14: получение'
ann: 'Получение данных'
created: 2011-07-21
authors:
  - name: 'Максим Дубинин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2'
forumThread: 7892
---

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Общая информация](#Общая_информация)
- [2 Получение архивных данных](#Получение_архивных_данных)
- [3 Получение актуальных данных](#Получение_актуальных_данных)
- [4 База данных](#База_данных)
- [5 Атрибутивные поля векторных данных](#Атрибутивные_поля_векторных_данных)
- [6 Ссылки по теме](#Ссылки_по_теме)

## <a id="Общая_информация"></a>Общая информация

Продукты MODIS группы Тепловые аномалии/Пожары (Thermal Anomalies/Fire) - [MOD14](https://lpdaac.usgs.gov/products/modis_products_table/mod14) (Terra) и [MYD14](https://lpdaac.usgs.gov/products/modis_products_table/myd14) (Aqua) дают информацию об очагах пожаров, т.е. о локациях горящих в данный конкретный момент (Рис. 1). Принцип детектирования пожаров использует тот факт, что они сильно излучают в среднем инфракрасном диапазоне.

Общую информацию о MOD14 и других продуктах этой серии можно найти в статье "[Данные по тепловым аномалиям MOD14A1: описание и получение](/qa/mod14a1/)".

Эта статья предоставляет доступ к зеркалу данных по территории Российской Федерации и сопредельным территориям.

Исходно часть данных получена в результате [коллективного проекта](https://gis-lab.info/forum/viewtopic.php?f=46&t=7892) в котором участвовали: bolotoved: 2003, 2006, 2007, 2009, 2011, amuriy: 2004, aesapronov: 2005, \_DR\_: 2010, Максим Дубинин: 2000, 2001, 2008, Voltron: 2002.

В дальнейшем этот процесс был превращен в сервис автоматически получающий данные и извлекающий необходимую информацию ([описание сервиса](/qa/mod14sync/)).

<div class="thumb tnone"><div class="thumbinner" style="width:352px;"><a href="/images/wiki/mod14-data/Mod14-process-03.jpg" class="image"><img alt="" src="/images/wiki/mod14-data/Mod14-process-03.jpg" decoding="async" width="350" height="354" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/mod14-data/Mod14-process-03.jpg" class="internal" title="Увеличить"></a></div><center>Рис. 1. Пример сгоревшей территории (черная область) и очаги MOD14A1 (красные точки)</center></div></div></div>

## <a id="Получение_архивных_данных"></a>Получение архивных данных

Данные доступны бесплатно. Формат исходных данных - HDF. Получить оригинальные данные можно через систему Reverb|ECHO. Следует иметь в виду, что данные поступают несколько раз в день и поэтому здесь может сказываться ограничение Reverb в 2 тысячи гранул на один заказ. Таким образом, на всю территорию России, например, можно заказать данные только за один месяц с одного спутника.

Данные без прохождение процедуры регистрации, заказа и ожидания также можно на GIS-Lab. Покрытие доступных данных доступных через наш сервер приведено на Рисунке 2 (также можно [скачать](/data/mod14-myd14/mod14-query-gislab.7z) полигон запроса в формате shape).

<div class="thumb tnone"><div class="thumbinner" style="width:752px;"><a href="/images/wiki/mod14-data/Mod14-data-01.gif" class="image"><img alt="" src="/images/wiki/mod14-data/Mod14-data-01.gif" decoding="async" width="750" height="377" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/mod14-data/Mod14-data-01.gif" class="internal" title="Увеличить"></a></div><center>Рис. 2. Зеркало данных MOD14/MYD14 на сервере GIS-Lab</center></div></div></div>

По ссылкам в таблице можно перейти к папкам с данными по конкретному году (HDF) или скачать непосредственно локации очагов пожаров (вектор) в shape-формате объединенные по обоим спутникам в единые покрытия.

Данные за 2012 см. в разделе "Получение актуальных данных".

|  | Растры |  | Вектор | CSV |
| --- | --- | --- | --- | --- |
| Год | MOD | MYD | MOD/MYD | MOD/MYD |
| 2000-2011 | [hdf](/data/mod14/) | [hdf](/data/myd14/) | [shp](/data/mod14-myd14/fire14-shape.7z) | [csv](/data/mod14-myd14/fire14-2000_2011_csv.7z) |
| 2000 | [hdf](/data/mod14/2000) |  | [shp](/data/mod14-myd14/fire14-2000.7z) | [csv](/data/mod14-myd14/fire14-2000_csv.7z) |
| 2001 | [hdf](/data/mod14/2001) |  | [shp](/data/mod14-myd14/fire14-2001.7z) | [csv](/data/mod14-myd14/fire14-2001_csv.7z) |
| 2002 | [hdf](/data/mod14/2002) | [hdf](/data/myd14/2002) | [shp](/data/mod14-myd14/fire14-2002.7z) | [csv](/data/mod14-myd14/fire14-2002_csv.7z) |
| 2003 | [hdf](/data/mod14/2003) | [hdf](/data/myd14/2003) | [shp](/data/mod14-myd14/fire14-2003.7z) | [csv](/data/mod14-myd14/fire14-2003_csv.7z) |
| 2004 | [hdf](/data/mod14/2004) | [hdf](/data/myd14/2004) | [shp](/data/mod14-myd14/fire14-2004.7z) | [csv](/data/mod14-myd14/fire14-2004_csv.7z) |
| 2005 | [hdf](/data/mod14/2005) | [hdf](/data/myd14/2005) | [shp](/data/mod14-myd14/fire14-2005.7z) | [csv](/data/mod14-myd14/fire14-2005_csv.7z) |
| 2006 | [hdf](/data/mod14/2006) | [hdf](/data/myd14/2006) | [shp](/data/mod14-myd14/fire14-2006.7z) | [csv](/data/mod14-myd14/fire14-2006_csv.7z) |
| 2007 | [hdf](/data/mod14/2007) | [hdf](/data/myd14/2007) | [shp](/data/mod14-myd14/fire14-2007.7z) | [csv](/data/mod14-myd14/fire14-2007_csv.7z) |
| 2008 | [hdf](/data/mod14/2008) | [hdf](/data/myd14/2008) | [shp](/data/mod14-myd14/fire14-2008.7z) | [csv](/data/mod14-myd14/fire14-2008_csv.7z) |
| 2009 | [hdf](/data/mod14/2009) | [hdf](/data/myd14/2009) | [shp](/data/mod14-myd14/fire14-2009.7z) | [csv](/data/mod14-myd14/fire14-2009_csv.7z) |
| 2010 | [hdf](/data/mod14/2010) | [hdf](/data/myd14/2010) | [shp](/data/mod14-myd14/fire14-2010.7z) | [csv](/data/mod14-myd14/fire14-2010_csv.7z) |
| 2011 | [hdf](/data/mod14/2011) | [hdf](/data/myd14/2011) | [shp](/data/mod14-myd14/fire14-2011.7z) | [csv](/data/mod14-myd14/fire14-2011_csv.7z) |

## <a id="Получение_актуальных_данных"></a>Получение актуальных данных

Данные за текущий год обновляются автоматически каждые 15 минут с помощи [специального сервиса](/qa/mod14sync/ "Обновляемая база данных дистанционного мониторинга возгораний"). HDF-файлы не разделены по годам. Shape-файлы разделены.

Все HDF-файлы с Terra: [http://gis-lab.info/data/mod14sync/terra/list.html](/data/mod14sync/terra/list.html)

Все HDF-файлы с Aqua: [http://gis-lab.info/data/mod14sync/aqua/list.html](/data/mod14sync/aqua/list.html)

2012 ESRI-Shape

- Terra: [http://gis-lab.info/data/mod14sync/annual/terra/shp/2012_terra_shp.7z](/data/mod14sync/annual/terra/shp/2012_terra_shp.7z)
- Aqua: [http://gis-lab.info/data/mod14sync/annual/aqua/shp/2012_aqua_shp.7z](/data/mod14sync/annual/aqua/shp/2012_aqua_shp.7z)

2012 CSV:

- Terra: [http://gis-lab.info/data/mod14sync/annual/terra/csv/2012_terra_csv.7z](/data/mod14sync/annual/terra/csv/2012_terra_csv.7z)
- Aqua: [http://gis-lab.info/data/mod14sync/annual/aqua/csv/2012_aqua_csv.7z](/data/mod14sync/annual/aqua/csv/2012_aqua_csv.7z)

## <a id="База_данных"></a>База данных

Данные также доступны через БД PostGIS. БД можно подключать в QGIS и любом другом ПО понимающем такие базы данных.

Настройки:

- Сервер: gis-lab.info
- Имя: guest
- Пароль: guest
- Имя базы: mod14
- Имя таблицы: spots

## <a id="Атрибутивные_поля_векторных_данных"></a>Атрибутивные поля векторных данных

Поля, извлеченные из исходных данных:

- line
- sample
- latitude
- longitude
- R2
- T21
- T31
- MeanT21
- MeanT31
- MeanDT
- MAD_T21
- MAD_T31
- MAD_DT
- power
- AdjCloud
- AdjWater
- WinSize
- NumValid
- confidence

Поля, добавленные в процессе извлечения:

- sat
- granule
- year
- month
- day
- daynumber
- date
- time
- version

## <a id="Ссылки_по_теме"></a>Ссылки по теме

- [Импорт данных MOD14A1 в shape-формат](/qa/mod14a1-import/)
- [Мониторинг пожаров на природных территориях с помощью сервиса FIRMS](/qa/firms/)
- [Данные о сгоревших площадях MCD45: описание и получение](/qa/mcd45/)
