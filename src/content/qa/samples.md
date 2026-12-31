---
title: 'Тестовые наборы геоданных'
created: 2013-06-11
authors:
  - name: 'Максим Дубинин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2'
forumThread: 16392
---

Примеры данных в различных форматах, формах, для тестов и экспериментов.

## <a id="Как_использовать_таблицу"></a>Как использовать таблицу

Проще всего искать нужные вам сэмплы - поиском (Ctrl+F) в браузере. В [вики-представлении](/qa/samples/) таблицы можно пользоваться сортировкой по столбцам).

## <a id="Поля"></a>Поля

Поля таблицы:

- Описание - текстовое описание набора данных
- Тип - вектор, растр или то и другое или что-то еще
- Формат - название формата (ESRI Shape, GeoJSON, ERDAS IMAGINE)
- Ссылка - ссылка для скачивания (только локальные ссылки на gis-lab, внешние не принимаются, т.к. протухают)
- Источник - оригинальный источник данных (USGS, Glovis), можно с гиперссылкой.
- Расширения - расширения находящихся в комплектах файлов.
- Кто добавил - кого спросить за конкретный набор данных

## <a id="Тестовые_наборы_данных"></a>Тестовые наборы данных

| Описание | Тип | Формат | Ссылка | Источник | Расширения | Кто добавил |
| --- | --- | --- | --- | --- | --- | --- |
| Привязанные фотографии с координатами в EXIF + shape-файл с соответствующими точками | растр,вектор | JPEG, ESRI Shape | [скачать](/data/samples/photos-georef-exif-jpg.7z) |  | jpg, shp, shx, dbf | Максим Дубинин |
| Данные CellPlaner, elevation1.mrr (рельеф), landuse1.mrr (кластерный слой), obstacle1.mrr (здания с высотами), vector1.mrv (векторный слой). Казахстан + скриншоты. | растр, вектор | CellPlaner | [скачать](/data/samples/cellplaner_mrr_mrv_ni.zip) |  | mrr,mrv | Максим Дубинин |
| Кировская область, обрезка Osmosis, fullcut - полная обрезка, completeways - обрезка с продолжением линий, пересекаемых границей обрезки. | вектор | OSM XML | [скачать](/data/samples/kirov-osmosis-2vars.7z) |  | osm,poly,txt | Максим Дубинин |
| города Украины | вектор | SQLite/SpatiaLite | [скачать](/data/samples/sqlite-spatialite.zip) | Voltron |  | Максим Дубинин |
| POINTZ, LINEZ, POLYGONZ | вектор | ESRI Shape | [скачать](/data/samples/shapefile-z.7z) |  |  | Максим Дубинин |
| Точки (100 шт.), поле ELEV - высота, сгенерированы случайно, можно использовать для тестирования алгоритмов интерполяции | вектор | ESRI Shape | [скачать](/data/samples/shapefile-z.7z) | SRMT30 |  | Максим Дубинин |
| Пример полигонов с неправильной топологией | вектор | ESRI Shape | [скачать](/data/samples/adjacent-unclean-polygons.7z) |  |  | Максим Дубинин |
| Пример полигонов с неправильной топологией после DISSOLVE в Arcview | вектор | ESRI Shape | [скачать](/data/samples/adjacent-unclean-polygons-dissolve-arcview.7z) |  |  | Максим Дубинин |
| Пример полигонов с неправильной топологией после DISSOLVE в QGIS | вектор | ESRI Shape | [скачать](/data/samples/adjacent-unclean-polygons-dissolve-qgis.7z) |  |  | Максим Дубинин |
| Метаданные Glovis, список ссылок для загрузки файлов содержания - TOC для L7 | текст | TEXT | [скачать](/data/samples/glovis-tocs-l7-download-links.7z) | <http://glovis.usgs.gov> | txt | Максим Дубинин |
| Метаданные Glovis, файлы содержания - TOC (1000 файлов) для L7 | текст | TEXT | [скачать](/data/samples/glovis-tocs.7z) | <http://glovis.usgs.gov> | txt | Максим Дубинин |
| Метаданные Glovis, список ссылок для загрузки метаданных Glovis | текст | TEXT | [скачать](/data/samples/glovis-tocs-l7.7z) | <http://glovis.usgs.gov> | txt | Максим Дубинин |
| Метаданные Glovis, метаданные Landsat 7 SLC-OFF (1000 файлов) | текст | TEXT | [скачать](/data/samples/glovis-meta-l7.7z) | <http://glovis.usgs.gov> | txt | Максим Дубинин |
| Метаданные Glovis, метаданные Landsat 5, старые (5 файлов) | текст | TEXT | [скачать](/data/samples/glovis-meta-l5-old.7z) | <http://glovis.usgs.gov> | txt | Максим Дубинин |
| Метаданные Glovis, метаданные Landsat 5, текущие (1000 файлов) | текст | TEXT | [скачать](/data/samples/glovis-meta-l5.7z) | <http://glovis.usgs.gov> | txt | Максим Дубинин |
| Сырой поток данных HRPT/AVHRR принятый любительским радио | растр | HRPT/AVHRR | [скачать](/data/samples/hrpt01.7z) | meteosputnik.ru |  | Максим Дубинин |
| Границы субъекта РФ Росреестр, Лист О93-1 (M-38-127) | растр | JPEG | [скачать](/data/samples/hrpt01.7z) | [Росреестр](http://www.rosreestr.ru/cadastre/ground_cadastre/border/) |  | Максим Дубинин |
| город в Бразилии | вектор | DXF/DWG | [скачать](/data/samples/dxf-dwg-bad-brazil.7z) |  |  | Максим Дубинин |
| Лист карты | растр | TIF | [скачать](/data/samples/georef-test-topomap.tif) |  |  | Максим Дубинин |
| Лист карты | растр | ASCII | [скачать](/data/samples/ascii-raster-ndvi-a2005129.7z) |  |  | Максим Дубинин |
| Овцебык | вектор | KML | [скачать](/data/samples/gbif-ovibos-kml.7z) | GBIF |  | Максим Дубинин |
| Классификация Landsat WRS2: 170028, 4 класса, Integer | растр | ESRI GRID | [скачать](/data/samples/classification-170028-4class-grid.zip) |  |  | Максим Дубинин |
| Вероятности расчитанные Maxent, floating, значения от 0 до 1 | растр | ESRI GRID | [скачать](/data/samples/float-grid.7z) |  |  | Максим Дубинин |
| Рубки, снимок после, 174016_20101018 | растр | GeoTIFF | [скачать](/data/samples/clearcuts_174016_20101018_clip.7z) |  |  | Максим Дубинин |
| Рубки, снимок после, 174016_20101018, тренировочные данные | растр | GeoTIFF | [скачать](/data/samples/clearcuts_174016_20101018_clip_train.7z) |  |  | Максим Дубинин |
| Рубки, снимки до и после, Двинско-Пинежский массив | растр | GeoTIFF | [скачать](/data/samples/clearcuts_changedetection_dvina.7z) |  |  | Максим Дубинин |
| Точечные данные о пожарах, продукт MODIS, MOD14. Одна сцена 20.07.2007 на Каспийский регион, 0.5 Mb. Таблицы lat/long не пустые, есть примеры пожаров | растр | HDF | [скачать](/data/samples/mod14-1scene.7z) |  |  | Максим Дубинин |
| Точечные данные о пожарах, продукт MODIS, MOD14. глобальное покрытие за 1 день, 19.07.2007, 48 Mb | растр | HDF | [скачать](/data/samples/mod14-global-1day.7z) |  |  | Максим Дубинин |
| AVHRR, Калмыкия, 2000г, сцена до, сцена после, разности, итого 15 каналов | растр |  | [скачать](/data/samples/avhrr-15bands-georef.7z) |  |  | Максим Дубинин |
| AVHRR, AVHRR L1B оригинал из архива CLASS (NSS.LHRR.NL.D02142.S1033.E1044.B0857676) | растр |  | [скачать](/data/samples/avhrr-l1b-class-NSS.LHRR.NL.D02142.S1033.E1044.B0857676.7z) | CLASS |  | Максим Дубинин |
| ASTER L1A/TERRA, Московская область | растр | HDF | [скачать](/data/samples/aster-l1a-moscow-hdf.zip) | USGS |  | Максим Дубинин |
| ALI, атолл, поканально | растр | GeoTIFF | [скачать](/data/samples/ali-source-glcf.7z) | GLCF |  | Максим Дубинин |
| CORONA, оригинал купленный в USGS, aft-камера | растр |  | [скачать](/data/samples/corona-sample-aft.7z) | USGS |  | Максим Дубинин |
| CORONA, оригинал купленный в USGS, cartographic-камера | растр |  | [скачать](/data/samples/corona-sample-cartographic.7z) | USGS |  | Максим Дубинин |
| Landsat 7, фрагмент сцены 170/28, поканально, для тестирование layer stack | растр |  | [скачать](/data/samples/landsat-layer-stack-test.7z) |  |  | Максим Дубинин |
| Landsat 7, фрагмент сцены 170/28, 4 канал, два соседних перекрывающихся участка, для тестирования мозаицирования | растр |  | [скачать](/data/samples/landsat-mosaic-test.7z) |  |  | Максим Дубинин |
| Landsat 7, фрагмент сцены 170/28, 4 и 5 канал, два соседних перекрывающихся участка с разными охватами, для тестирования мозаицирования и layer stack. | растр |  | [скачать](/data/samples/landsat-mosaic-test-overlap.7z) |  |  | Максим Дубинин |
| Landsat 7, фрагмент сцены, 4 канал, 1 участок, очищена информация о проекции в тэгах GeoTIFF | растр |  | [скачать](/data/samples/landsat-noprj-test.7z) |  |  | Максим Дубинин |
| Landsat 7, фрагмент сцены 170/28, 6 канальный композит | растр | ERDAS IMAGINE | [скачать](/data/samples/landsat-6bands-subset.7z) |  | img,rrd | Максим Дубинин |
| Landsat 7, полная сцена 142/21, 6 канальный композит, странные блоки (GDAL): Block=8841x1 | растр | ERDAS IMAGINE | [скачать](/data/samples/l7_142-021_1999-187.7z) |  | img,rrd | Максим Дубинин |
| Landsat 7, полная сцена 170/28, 6 канальный композит, Albers, Калмыкия | растр | GeoTIFF | [скачать](/data/samples/170028-2007-05-21.7z) |  | tif | Максим Дубинин |
| Landsat 7, полная сцена 170/28, 7 каналов по отдельности, UTM zone 38, Калмыкия, оригинал | растр | GeoTIFF | [скачать](/data/samples/lt51700282007141mor00.7z) | Glovis | tif | Максим Дубинин |
| SRTM30, фрагмент данных (Республика Алтай), для тестирования создания изолиний | растр |  | [скачать](/data/samples/srtm30-relief.7z) |  |  | Максим Дубинин |
| Монитор-Э, Данные PSA и RDSA, Краснодар, Невинномыск | растр | GeoTIFF | [скачать](/data/samples/monitor-e_krasnodar-nevin.7z) |  |  | Максим Дубинин |
| Монитор-Э, Данные PSA и RDSA, Иран | растр | GeoTIFF | [скачать](/data/samples/monitor-e_1a_iran_rdsa_k1.7z) |  |  | Максим Дубинин |
