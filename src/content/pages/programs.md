---
title: 'Программное обеспечение'
crumbs:
  - title: 'Программы'
    href: '/programs/'
---

## Содержание

- [Самостоятельные программы](#standalone)
- [Расширения для QGIS](#qgis)
- [Расширения для Arcview GIS](#av)
- [Скрипты для Arcview GIS](#avscr)
- [Arcinfo Workstation AML](#aml)
- [Подключаемые модули для ENVI](#envi)
- [Другое](#other)

## <a id="standalone"></a>Самостоятельные программы

**<a id="libraries"></a>Библиотеки для программ**

Программы в основном написаны на Visual Basic и часто требуют наличия некоторых внешних библиотек, которые не входят в стандартный комплект операционной системы. Набор необходимых библиотек можно [загрузить здесь](/other/libraries.zip). Один раз загрузив библиотеки, обновлять их больше не нужно. В Windows XP некоторые из этих библиотек уже присутствуют, перезаписывать их не нужно. Библиотеки необходимо распаковать и скопировать в каталог Windows\\System32 (WinXP), Windows\\System (Win98).

Скачать ПО можно либо по ссылке на названии, либо, если существует описание, то со страницы описания.

| Название | Описание | Версия |
| --- | --- | --- |
| [Tic2Tic](/programs/vb/tic2tic.zip) | Конвертация файлов с реперными точками и информацией о привязке из одного формата в другой. Поддерживаются следующие форматы:<br> TIC, RSF, GGT, POLY, LND, ESRI world file, TAB, MET, L1G, HDR | **0.1.38** |
| [GT](/programs/vb/gt.zip) | Пакетная перепроектировка превью Landsat, Aster и любых других растров с использованием траформационного движка Geographic Transformer.<br> Поддерживаемые проекции: Albers Equal-area Conic (Europe, Siberia, FarEast), Lat\\Long, Lambert Conformal Conic, Gauss-Krueger ([подробнее](/qa/gt/)) | **0.01.28** |
| [SpaceLoad](/programs/vb/spaceload.zip) | Автоматизация процесса закачки превью Aster c серверов EDC ([подробнее](/qa/spaceload/)) | **0.1.60** |
| [AsterRename](/programs/vb/asterrename.zip) | Пакетное переименовывание Aster полученных через EDC в формат ddmmyy_hhmmss ([подробнее](/qa/aster_rename/)) | **0.1.1** |
| [Process-srtm](/programs/vb/process-srtm.zip) | Генератор sml-файлов для обработки данных рельефа (SRTM) ([подробнее](/qa/process-srtm/), [more](/qa/process-srtm-eng/)) | **1.1.0.3** |
| [Extract-Class](/programs/vb/extract-class.zip) | Генератор sml файлов для выделение класса(ов) из одинаково индексированных растров ([подробнее](/qa/extractclass/)) | **0.1.0** |
| [ImgImporter](/programs/imgimporter/imgimporter0.1.6c.zip) | Импорт данных Ast-07 ([подробнее](/programs/imgimporter/index-rus.html), [more](/programs/imgimporter)) | **0.1.6c** |
| [MODIS-Import-tool](/programs/vb/modis-import-tool.zip) | Импорт данных MODIS ([подробнее](/qa/modisimport-tool/)) | **1.0.0** |
| [MODIS-Swath-Import-tool](/programs/vb/modis-import-tool.zip) | Импорт данных MODIS Swath ([подробнее](/qa/modis-l1-import-tool/)) | **1.0.0** |
| [Layerstack](/programs/vb/layerstack.zip) | Генерация пакетного файла для ERDAS IMAGINE для пакетного создания композитных изображений. | **0.0.0.17** |
| [Mergeshapes-gdal](/programs/vb/mergeshapes-gdal.zip) | Генерация пакетного файла для GDAL/OGR для массовой склейки shape-файлов с одинаковой структурой атрибутики ([подробнее](/qa/merge-shapes/)). | **0.0.0.4** |
| <a href="/programs/vb/layerstack.zip"></a>[OSGeo4w-rus](/programs/osgeo4w/osgeo4w-setup-ru.zip)<br><a href="/programs/vb/layerstack.zip"></a>[OSGeo4w-ua](/programs/osgeo4w/osgeo4w-setup-ua.zip) | Русская версия установщика [OSGeo4W](http://trac.osgeo.org/osgeo4w/) ([ресурсный файл для переводчиков](/programs/osgeo4w/osgeo4w-setup-ru-res_ru.zip)) ([подробнее](/qa/qgis-osgeo4w/))<br>Украинская версия установщика [OSGeo4W](http://trac.osgeo.org/osgeo4w/) ([ресурсный файл для переводчиков](/programs/osgeo4w/osgeo4w-setup-ua-res_ua.zip)) |  |

## <a id="qgis"></a>Расширения для QGIS

Все расширения доступны через репозиторий GIS-Lab, необходимо, чтобы был включен показ экспериментальных расширений. Georeferencer - включен в QGIS (версии 1.5 и выше) и устанавливается вместе с ним.

| Название | Описание |
| --- | --- |
| [![updated](/images/new.gif)](/programs/vb/mergeshapes-gdal.zip)DPSimplify | Упрощение линий по методу Дугласа-Пойкера.<br> ([подробнее](/qa/dpsimplify/), обсудить) |
| [![updated](/images/new.gif)](/programs/vb/mergeshapes-gdal.zip)Photo2shape | Создание точечного shape-файла по серии фотографий, имеющих информацию о привязке в EXIF.<br> ([подробнее](/qa/photo2shape/), [обсудить](https://gis-lab.info/forum/viewtopic.php?f=27&t=4735)) |
| [![updated](/images/new.gif)](/programs/vb/mergeshapes-gdal.zip)Statist | Расчет базовой статистики (мин./макс., среднее, стандартное отклонение и др.) по атрибутивным полям и построение графиков.<br> ([подробнее](/qa/statist/), [обсудить](https://gis-lab.info/forum/viewtopic.php?f=27&t=3554)) |
| [![updated](/images/new.gif)](/programs/vb/mergeshapes-gdal.zip)JoinLines | Физическое объединение линейных объектов.<br> (подробнее, обсудить) |
| [![updated](/images/new.gif)](/programs/vb/mergeshapes-gdal.zip)Georeferencer-GDAL | Привязка растровых данных с помощью полиномиальных преобразований.<br> ([подробнее](/qa/georef-qgis/), обсудить) |
| [![updated](/images/new.gif)](/programs/vb/mergeshapes-gdal.zip)RasterCalc | Арифметика растров с совпадающими экстентами<br> ([подробнее](/qa/rastercalc/), обсудить) |

## <a id="av"></a>Расширения для Arcview GIS

| Название | Описание | Версия |
| --- | --- | --- |
| [SimTools](/programs/avenue/simtools.zip) | Набор инструментов:<br> -выделить все темы<br> -переместить темы в начало TOC<br> -переместить темы в конец TOC<br> -создать shp-каталог для растровых данных <br> -начать\\остановить редактирование в одно нажатие <br> -создание резервная копия темы<br> -добавление директории для горячей связи к таблице<br> и другие функции... | **0.12** |
| [ImportPoly](/programs/avenue/importpoly.zip) | Импорт в файл SHP файлов Poly получаемого с помощью Tic2Tic, используется для пакетной регистрации снимков | **0.3** |
| Transparent Legend | Управление легендой растровых карт ([подробнее](/qa/trlegend/)) | **0.3** |
| [Sim-Freehand](/programs/avenue/freehand.zip) | Отрисовка в свободном режиме в shp-файл | **0.3** |
| [OneTic](/programs/avenue/onetic.zip) | Расстановка тиков в Arcview c эскпортом файла тиков | **0.2** |
| [ZoomToScale](/programs/avenue/zoomtoscale.zip) | Быстрая смена масштаба | **0.1** |
| CopyFiles | Копирование и удаление тем из TOC и одновременно с диска, удаление работает для векторных и растровых тем (кроме тем Image Analisys) ([подробнее](/qa/copy-delete/)) | **0.4** |
| [Auto-Tile](/programs/avenue/auto_til.zip) | Модифицированное расширение для нарезания вида с последующим созданием макетов страниц, для печати больших карт на маленьких принтерах. В этой версии можно работать и со спроектированными видами и с метровыми планами. | **0.1** |
| Create-Query | Создание файлов запроса (query) для поиска через EDC данных ASTER L1A, L1B, MODIS. ([подробнее](/qa/createquery/)) | **0.6** |
| ARGOS-Tools | Набор инструментов для импорта и обработки данных ARGOS. ([подробнее](/programs/argos/index-rus.html), [more](/programs/argos/)) | **0.30** |
| [ClipAll](/programs/avenue/clipper-wedmc.zip) | Разрезание векторных тем шаблоном | **0.2** |
| Get Point | Получение координат точки в разных форматах для вставки в БД, Google Maps и отчеты ([подробнее](/qa/point/)). | **0.2** |
| ZonalStats | Зональная статистика ([подробнее](/qa/zonalstats/)) | **0.2** |
| Extract data | Получение значений по точкам из неограниченного количество GRID ([подробнее](/qa/extract-values-grids/)) | **0.2** |
| ![updated](/images/updated.gif)KML2Shape | Пакетный импорт данных KML в Shape ([подробнее](/qa/kml2shp/)) | **0.3** |
| ![updated](/images/new.gif)OSM2Shape | Импорт данных OSM XML в Shape, получение poly-файлов и анализ тэгов ([подробнее](/qa/osm2shape/)). | **0.4** |

## <a id="avscr"></a>Скрипты для Arcview GIS

Инструкцию по подключению скриптов к Arcview можно прочитать [здесь](/qa/addscript/).\
Инструкцию по назначению подключенным скриптам кнопок - [здесь](/qa/butscript/).

| Название | Описание | Версия |
| --- | --- | --- |
| [iahotlink](/programs/scripts/iahotlink.ave) | Добавление в TOC тем Image Analisis'a. С shift'ом можно выбирать темы из списка. | **1.2** |
| [hotlink](/programs/scripts/hotlink.ave) | Добавление в TOC обычных Image тем. С shift'ом можно выбирать темы из списка. | **1.2** |
| [area](/programs/scripts/area.ave) | Расчет площади для спроектированных и не спроектированных тем | **1.1** |
| [dms2dd](/programs/scripts/dmstodd2.ave) | Перевод таблицы DBF содержащей значения широты долготы в формате DDMMSS в формат DD.DDDDD | **1.1** |
| [hotlink2region](/qa/hotlink2reg/) | Горячая связь с областью с возможности интерактивно задавать эту область | **1.2** |
| SetWorkingDirectory | Автоматическая установка рабочей папки ([подробнее](/qa/av-workdir/)) | **1** |
| Subtract-Polygons | Прорезание пустых мест с превращением их в полигон ([подробнее](/qa/substract-poly/)) | **1** |
| ![updated](/images/new.gif)Remove-duplicates-attr | Поиск атрибутивных дубликатов ([подробнее](/qa/remove-duplicates-attr/)) | **1** |

## <a id="aml"></a>Arcinfo Workstation AML

| Название | Описание | Версия |
| --- | --- | --- |
| process-grids | Пакетный импорт/экспорт и обработка данных GRID:<br> установка NODATA<br> коррекция неправильных значений<br> переименование<br> обрезка и другое ([подробнее](/qa/importraster-ai/)) | **1.0** |

## <a id="envi"></a>Подключаемые модули для ENVI

[**Инструкция по созданию и подключению дополнительных модулей к ENVI**](/qa/envi-plugin/)

| Название | Описание | Версия |
| --- | --- | --- |
| [L1A2TIFF](/programs/idl/l1a2tiff.zip) | Пакетный (batch) импорт данных ASTER уровня обработки L1A в TIFF. Данные должны иметь расширение **\*.hdf.** Импортируются только VNIR каналы. | **1.0** |
| [L1A2TIFF-r](/programs/idl/import-radiocorr-l1a.zip) | Импорт данных ASTER уровня обработки L1A в формат TIFF, с проведением радиометрической коррекции. Данные должны иметь расширение **\*.hdf.** Импортируются и корректируются только VNIR каналы. Обработка по-файловая, не пакетная ([Описание](/qa/aster_radiocorr/)) | **1.3** |

## <a id="other"></a>Другое

- Файл описаний проекций Albers(3) и Гаусса-Крюгера(1-32 зоны) для установки этих проекций в Arcview - [default.prj](/other/default.zip)
- Файл описаний проекций Albers(3), GK (все зоны), Google и Geographic для установки этих проекций в ERDAS - [projections-erdas.zip](/other/projections-erdas.zip). Формат некоторых проекций для ERDAS 9.0 несколько отличается - [projections-erdas9.zip](/other/projections-erdas9.zip). Описание установки содержится внутри файла.
- Файл описаний проекций Albers для установки этих проекций в Geographic Transformer - [geocalc.dat](/other/geocalc.zip)
- Файлы описаний проекций Albers для ArcGIS - [прочитать про установку проекций и скачать набор проекций](/qa/addprjag/).
- Файл описаний проекций Albers(3) для ENVI, необходимо добавить к C:\\Gis\\ITT\\IDL71\\products\\envi47\\map_proj\\map_proj.txt ([скачать](/other/map_proj_addition.txt)).
