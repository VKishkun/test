---
title: 'Данные по тепловым аномалиям MOD14A1: описание и получение'
ann: 'Описание продукта и получение данных'
created: 2011-03-11
authors:
  - name: 'Максим Дубинин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2'
forumThread: 7443
related:
  - title: 'Импорт данных MOD14A1 в shape-формат'
    href: '/qa/mod14a1-import/'
  - title: 'Мониторинг пожаров на природных территориях с помощью сервиса FIRMS'
    href: '/qa/firms/'
  - title: 'Данные о сгоревших площадях MCD45: описание и получение'
    href: '/qa/mcd45/'
---

## Общая информация

Продукты MODIS группы Тепловые аномалии/Пожары (Thermal Anomalies/Fire) - MOD14 дают информацию об очагах пожаров, т.е. о локациях горящих в данный конкретный момент (Рис. 1). Принцип детектирования пожаров основан на их сильном излучении в среднем инфракрасном диапазоне.

<img src="/images/blog/2010-08-16-fire-01.gif" alt="Пример сгоревшей территории " width="355" height="266"> Рис. 1. Пример сгоревшей территории (черная область) и очагов MOD14A1 (красные залитые полигоны)

Эта серия продуктов производятся на основе данных получаемых в диапазонах 4 микрометра ([каналы MODIS](/projects/ss/sensor/modis/) номер 21 и 22) и 11 микрометров (канал MODIS номер 31) с разрешением 1 км. Для отделения облачности используется вспомогательный диапазон. Стратегия определения пожара основана на абсолютном детектировании пожара (если его сила достаточна для детектирования) и на детектировании относительно фоновых значений (для учета изменчивости температуры поверхности и отражения солнечного света). Для определения ложных срабатываний, таких как солнечные блики или незамаскированные участки береговой линии, а также для маскирования облаков применяются дополнительные каналы 1 и 2 (250 метровые огрубленные до 1 км разрешения, диапазоны 0.65 и 0.68 микрометров), также 500 метровый 7 канал (диапазон 2.1 микрометра) и канал MODIS номер 32 (разрешение 1 км, диапазон 12 микрометров). Подробнее с алгоритмом детектирования и описанием порогов можно ознакомиться в статье Justice et al., 2002 (см. ниже).

Terra MODIS получает данные дважды в день (10:30 и 22:30), также как и Aqua MODIS (14:30 PM и 2:30). Эти четыре ежедневных наблюдения камерой MODIS помогают осуществлять глобальный мониторинг процессов горения и помогают изучать влияние пожаров на экосистемы, атмосферу и климат.

Эти продукты MODIS имеют опосредованное отношение к территории пройденной огнем и, хотя число и площадь пожаров часто коррелируют, определить пройденные огнем территории только по MOD14 невозможно.

Эта статья дает краткое описание продуктов MOD14 и предоставляет прямой доступ к данным на территорию РФ в форматах HDF, GeoTIFF и shape, произведенных по методике описанной в [отдельной статье](/qa/mod14a1-import/).

## Продукты пожарной группы

Учитывая, что спутника два, доступны следующие продукты (пожарные продукты для климатического моделирования имеющие значительно меньшее разрешение здесь не рассматриваются):

MOD14: MODIS/Terra Thermal Anomalies/Fire 5-Min L2 Swath 1km V005\
MOD14A2: MODIS/Terra Thermal Anomalies/Fire Daily L3 Global 1km SIN Grid V005\
MOD14A1: MODIS/Terra Thermal Anomalies/Fire 8-Day L3 Global 1km SIN Grid V005

MYD14: MODIS/Aqua Thermal Anomalies/Fire 5-Min L2 Swath 1km V005\
MYD14A2: MODIS/Aqua Thermal Anomalies/Fire Daily L3 Global 1km SIN Grid V005\
MYD14A1: MODIS/Aqua Thermal Anomalies/Fire 8-Day L3 Global 1km SIN Grid V005

### MOD14

Основным продуктом из этой группы являются продукты второго уровня обработки M\[O,Y\]D14 ([англ](https://lpdaac.usgs.gov/lpdaac/products/modis_products_table/thermal_anomalies_fire/5_min_l2_swath_1km/mod14)). Продукт содержит:

- Маску очагов пожаров и сопутствующие классы (например облачность);
- Матрицы контроля качества (QA) включающую 19 бит контрольной информации о каждом пикселе;
- Таблицу сопутствующей информации включающую 19 параметров о радиометрической природе очага и параметров генерируемых алгоритмом по каждому пикселю;
- обязательные метаданные и метаданные о данном продукте;

### MOD14A1

Продукт M\[O,Y\]D14A1 ([англ](https://lpdaac.usgs.gov/lpdaac/products/modis_products_table/thermal_anomalies_fire/daily_l3_global_1km/mod14a1)) является продуктом третьего уровня и выпускается каждые 8 дней на основе M\[O,Y\]D14. Его особенность заключается в том, что у него есть три измерения: маска пожаров (1D), максимальная сила излучения пожара (maximum fire-radiative-power) (2D) и они предоставляются каждый день (3D) 8-дневного интервала. Таким образом, маска пожаров содержит восемь последовательных (дневных) изображений. Каждая ячейка объединяет пиксели с очагами детектированными в течение 24 часов.

### MOD14A2

Продукт M\[O,Y\]D14A2 ([англ](https://lpdaac.usgs.gov/lpdaac/products/modis_products_table/thermal_anomalies_fire/8_day_l3_global_1km/mod14a2)) является значительно упрощенной версией M\[O,Y\]D14A1. Данные в каждой ячейке объединенны за 8-дневный период.

### Характеристика данных

|  | M\[O,Y\]D14 | M\[O,Y\]D14A1 | M\[O,Y\]D14A2 |
| --- | --- | --- | --- |
| Площадь | <a id="Abstract"></a>~2330 x 1300 км | 10 x 10 гр | 10 x 10 гр |
| Размер матрицы, рядов/колонок | <a id="Abstract"></a>2030 x 1354 | 1200 x 1200 | 1200 x 1200 |
| Размер файла на диске | ~0.4 Мб | ~0.5 Мб | ~0.04 Мб |
| Разрешение | 1 км | 1 км | 1 км |
| Проекция | нет (Swath) | Синусоидальная | Синусоидальная |
| Тип данных | 8 бит, без знака | 8 бит, без знака | 8 бит, без знака |
| Формат данных | HDF-EOS | HDF-EOS | HDF-EOS |
| Слоёв SDS HDF | 23 | 4 | 2 |
| Уровень | 2 | 3 | 3 |

Версия 5 продуктов группы MOD14 прошла валидацию, что означает, что была произведена систематическая оценка ошибок продуктов в диапазоне представительных условий. Хотя это не отменяет появление новых версий, эта версия данных готова к использованию в научных публикациях.

| 0 | отсутствует исходная информация | missing input data |
| --- | --- | --- |
| 1 | не обрабатывалось (устарело) | not processed (obsolete) |
| 2 | не обрабатывалось (устарело) | not processed (obsolete) |
| 3 | вода | water |
| 4 | облако | cloud |
| 5 | не пожар | non-fire |
| 6 | неизвестно | unknown |
| 7 | пожар (низкая достоверность) | fire (low confidence) |
| 8 | пожар (номинальная достоверность) | fire (nominal confidence) |
| 9 | пожар (высокая достоверность) | fire (high confidence) |

## Получение данных

Данные доступны бесплатно. Получить данные можно через систему WIST (Warehouse Inventory Search Tool). Подробное описание работы с системой можно [прочитать здесь](/qa/wist/).

Данные без прохождение процедуры регистрации, заказа и ожидания также можно на GIS-Lab. На данный момент доступны для скачивания только данные MOD14A1 ([http](/data/mod14a1)) и MYD14A1 ([http](/data/myd14a1)). Покрытие доступных данных доступных через наш FTP приведено на иллюстрации ниже.

![Покрытие тайлов MOD14A1 доступных для скачивания через GIS-Lab](/images/mod14-01.gif) Покрытие тайлов MOD14A1 доступных для скачивания через GIS-Lab (синусоидальная проекция)

Для получения данных необходимо определить фрагмент или фрагменты (так же можно использовать разграфку, которую в разных форматах можно скачать [здесь](/qa/modis-tiles/)) и по ссылкам перейти к скачиванию исходных данных (часть за 180 меридианом горит мало и пока для скачивания недоступна):

<table border="1">
<tbody><tr>
<td>v\h</td>
<td>10</td>
<td>11</td>
<td>12</td>
<td class="gray"> </td>
<td>19</td>
<td>20</td>
<td>21</td>
<td>22</td>
<td>23</td>
<td>24</td>
<td>25</td>
<td>26</td>
<td>27</td>
<td>28</td>
</tr>
<tr>
<td>01</td>
<td> </td>
<td> </td>
<td>MOD<br>
MYD</td>
<td class="gray"> </td>
<td><a href="/data/mod14a1/h19v01.7z">MOD</a><br>
<a href="/data/myd14a1/h19v01.7z">MYD</a></td>
<td><a href="/data/mod14a1/h20v01.7z">MOD</a><br>
<a href="/data/myd14a1/h20v01.7z">MYD</a></td>
<td><a href="/data/mod14a1/h21v01.7z">MOD</a><br>
<a href="/data/myd14a1/h21v01.7z">MYD</a></td>
<td><a href="/data/mod14a1/h22v01.7z">MOD</a><br>
<a href="/data/myd14a1/h22v01.7z">MYD</a></td>
<td><a href="/data/mod14a1/h23v01.7z">MOD</a><br>
<a href="/data/myd14a1/h23v01.7z">MYD</a></td>
<td> </td>
<td> </td>
<td> </td>
<td> </td>
<td> </td>
</tr>
<tr>
<td>02</td>
<td>MOD<br>
MYD</td>
<td>MOD<br>
MYD</td>
<td> </td>
<td class="gray"> </td>
<td><a href="/data/mod14a1/h19v02.7z">MOD</a><br>
<a href="/data/myd14a1/h19v02.7z">MYD</a></td>
<td><a href="/data/mod14a1/h20v02.7z">MOD</a><br>
<a href="/data/myd14a1/h20v02.7z">MYD</a></td>
<td><a href="/data/mod14a1/h21v02.7z">MOD</a><br>
<a href="/data/myd14a1/h21v02.7z">MYD</a></td>
<td><a href="/data/mod14a1/h22v02.7z">MOD</a><br>
<a href="/data/myd14a1/h22v02.7z">MYD</a></td>
<td><a href="/data/mod14a1/h23v02.7z">MOD</a><br>
<a href="/data/myd14a1/h23v02.7z">MYD</a></td>
<td><a href="/data/mod14a1/h24v02.7z">MOD</a><br>
<a href="/data/myd14a1/h24v02.7z">MYD</a></td>
<td><a href="/data/mod14a1/h25v02.7z">MOD</a><br>
<a href="/data/myd14a1/h25v02.7z">MYD</a></td>
<td><a href="/data/mod14a1/h26v02.7z">MOD</a><br>
<a href="/data/myd14a1/h26v02.7z">MYD</a></td>
<td> </td>
<td> </td>
</tr>
<tr>
<td>03</td>
<td> </td>
<td> </td>
<td> </td>
<td class="gray"> </td>
<td><a href="/data/mod14a1/h19v03.7z">MOD</a><br>
<a href="/data/myd14a1/h19v03.7z">MYD</a></td>
<td><a href="/data/mod14a1/h20v03.7z">MOD</a><br>
<a href="/data/myd14a1/h20v03.7z">MYD</a></td>
<td><a href="/data/mod14a1/h21v03.7z">MOD</a><br>
<a href="/data/myd14a1/h21v03.7z">MYD</a></td>
<td><a href="/data/mod14a1/h22v03.7z">MOD</a><br>
<a href="/data/myd14a1/h22v03.7z">MYD</a></td>
<td><a href="/data/mod14a1/h23v04.7z">MOD</a><br>
<a href="/data/myd14a1/h23v04.7z">MYD</a></td>
<td><a href="/data/mod14a1/h24v03.7z">MOD</a><br>
<a href="/data/myd14a1/h24v03.7z">MYD</a></td>
<td><a href="/data/mod14a1/h25v03.7z">MOD</a><br>
<a href="/data/myd14a1/h25v03.7z">MYD</a></td>
<td><a href="/data/mod14a1/h26v03.7z">MOD</a><br>
<a href="/data/myd14a1/h26v03.7z">MYD</a></td>
<td><a href="/data/mod14a1/h27v03.7z">MOD</a><br>
<a href="/data/myd14a1/h27v03.7z">MYD</a></td>
<td> </td>
</tr>
<tr>
<td>04</td>
<td> </td>
<td> </td>
<td> </td>
<td class="gray"> </td>
<td> </td>
<td><a href="/data/mod14a1/h20v04.7z">MOD</a><br>
<a href="/data/myd14a1/h20v04.7z">MYD</a></td>
<td><a href="/data/mod14a1/h21v04.7z">MOD</a><br>
<a href="/data/myd14a1/h21v04.7z">MYD</a></td>
<td><a href="/data/mod14a1/h22v04.7z">MOD</a><br>
<a href="/data/myd14a1/h22v04.7z">MYD</a></td>
<td><a href="/data/mod14a1/h23v04.7z">MOD</a><br>
<a href="/data/myd14a1/h23v04.7z">MYD</a></td>
<td><a href="/data/mod14a1/h24v04.7z">MOD</a><br>
<a href="/data/myd14a1/h24v04.7z">MYD</a></td>
<td><a href="/data/mod14a1/h25v04.7z">MOD</a><br>
<a href="/data/myd14a1/h25v04.7z">MYD</a></td>
<td><a href="/data/mod14a1/h26v04.7z">MOD</a><br>
<a href="/data/myd14a1/h26v04.7z">MYD</a></td>
<td><a href="/data/mod14a1/h27v04.7z">MOD</a><br>
<a href="/data/myd14a1/h27v04.7z">MYD</a></td>
<td><a href="/data/mod14a1/h28v04.7z">MOD</a><br>
<a href="/data/myd14a1/h28v04.7z">MYD</a></td>
</tr>
</tbody></table>

Shape-файлы (в каждом архиве находятся данные в синусоидальной проекции и lat/long WGS84):

<table border="1">
<tbody><tr>
<td>v\h</td>
<td>10</td>
<td>11</td>
<td>12</td>
<td class="gray"> </td>
<td>19</td>
<td>20</td>
<td>21</td>
<td>22</td>
<td>23</td>
<td>24</td>
<td>25</td>
<td>26</td>
<td>27</td>
<td>28</td>
</tr>
<tr>
<td>01</td>
<td> </td>
<td> </td>
<td>MOD<br>
MYD</td>
<td class="gray"> </td>
<td><a href="/data/mod14a1/h19v01_shp.7z">MOD</a><br>
<a href="/data/myd14a1/h19v01_shp.7z">MYD</a></td>
<td><a href="/data/mod14a1/h20v01_shp.7z">MOD</a><br>
<a href="/data/myd14a1/h20v01_shp.7z">MYD</a></td>
<td><a href="/data/mod14a1/h21v01_shp.7z">MOD</a><br>
<a href="/data/myd14a1/h21v01_shp.7z">MYD</a></td>
<td><a href="/data/mod14a1/h22v01_shp.7z">MOD</a><br>
<a href="/data/myd14a1/h22v01_shp.7z">MYD</a></td>
<td><a href="/data/mod14a1/h23v01_shp.7z">MOD</a><br>
<a href="/data/myd14a1/h23v01_shp.7z">MYD</a></td>
<td> </td>
<td> </td>
<td> </td>
<td> </td>
<td> </td>
</tr>
<tr>
<td>02</td>
<td>MOD<br>
MYD</td>
<td>MOD<br>
MYD</td>
<td> </td>
<td class="gray"> </td>
<td><a href="/data/mod14a1/h19v02_shp.7z">MOD</a><br>
<a href="/data/myd14a1/h19v02_shp.7z">MYD</a></td>
<td><a href="/data/mod14a1/h20v02_shp.7z">MOD</a><br>
<a href="/data/myd14a1/h20v02_shp.7z">MYD</a></td>
<td><a href="/data/mod14a1/h21v02_shp.7z">MOD</a><br>
<a href="/data/myd14a1/h21v02_shp.7z">MYD</a></td>
<td><a href="/data/mod14a1/h22v02_shp.7z">MOD</a><br>
<a href="/data/myd14a1/h22v02_shp.7z">MYD</a></td>
<td><a href="/data/mod14a1/h23v02_shp.7z">MOD</a><br>
<a href="/data/myd14a1/h23v02_shp.7z">MYD</a></td>
<td><a href="/data/mod14a1/h24v02_shp.7z">MOD</a><br>
<a href="/data/myd14a1/h24v02_shp.7z">MYD</a></td>
<td><a href="/data/mod14a1/h25v02_shp.7z">MOD</a><br>
<a href="/data/myd14a1/h25v02_shp.7z">MYD</a></td>
<td><a href="/data/mod14a1/h26v02_shp.7z">MOD</a><br>
<a href="/data/myd14a1/h26v02_shp.7z">MYD</a></td>
<td> </td>
<td> </td>
</tr>
<tr>
<td>03</td>
<td> </td>
<td> </td>
<td> </td>
<td class="gray"> </td>
<td><a href="/data/mod14a1/h19v03_shp.7z">MOD</a><br>
<a href="/data/myd14a1/h19v03_shp.7z">MYD</a></td>
<td><a href="/data/mod14a1/h20v03_shp.7z">MOD</a><br>
<a href="/data/myd14a1/h20v03_shp.7z">MYD</a></td>
<td><a href="/data/mod14a1/h21v03_shp.7z">MOD</a><br>
<a href="/data/myd14a1/h21v03_shp.7z">MYD</a></td>
<td><a href="/data/mod14a1/h22v03_shp.7z">MOD</a><br>
<a href="/data/myd14a1/h22v03_shp.7z">MYD</a></td>
<td><a href="/data/mod14a1/h23v04_shp.7z">MOD</a><br>
<a href="/data/myd14a1/h23v04_shp.7z">MYD</a></td>
<td><a href="/data/mod14a1/h24v03_shp.7z">MOD</a><br>
<a href="/data/myd14a1/h24v03_shp.7z">MYD</a></td>
<td><a href="/data/mod14a1/h25v03_shp.7z">MOD</a><br>
<a href="/data/myd14a1/h25v03_shp.7z">MYD</a></td>
<td><a href="/data/mod14a1/h26v03_shp.7z">MOD</a><br>
<a href="/data/myd14a1/h26v03_shp.7z">MYD</a></td>
<td><a href="/data/mod14a1/h27v03_shp.7z">MOD</a><br>
<a href="/data/myd14a1/h27v03_shp.7z">MYD</a></td>
<td> </td>
</tr>
<tr>
<td>04</td>
<td> </td>
<td> </td>
<td> </td>
<td class="gray"> </td>
<td> </td>
<td><a href="/data/mod14a1/h20v04_shp.7z">MOD</a><br>
<a href="/data/myd14a1/h20v04_shp.7z">MYD</a></td>
<td><a href="/data/mod14a1/h21v04_shp.7z">MOD</a><br>
<a href="/data/myd14a1/h21v04_shp.7z">MYD</a></td>
<td><a href="/data/mod14a1/h22v04_shp.7z">MOD</a><br>
<a href="/data/myd14a1/h22v04_shp.7z">MYD</a></td>
<td><a href="/data/mod14a1/h23v04_shp.7z">MOD</a><br>
<a href="/data/myd14a1/h23v04_shp.7z">MYD</a></td>
<td><a href="/data/mod14a1/h24v04_shp.7z">MOD</a><br>
<a href="/data/myd14a1/h24v04_shp.7z">MYD</a></td>
<td><a href="/data/mod14a1/h25v04_shp.7z">MOD</a><br>
<a href="/data/myd14a1/h25v04_shp.7z">MYD</a></td>
<td><a href="/data/mod14a1/h26v04_shp.7z">MOD</a><br>
<a href="/data/myd14a1/h26v04_shp.7z">MYD</a></td>
<td><a href="/data/mod14a1/h27v04_shp.7z">MOD</a><br>
<a href="/data/myd14a1/h27v04_shp.7z">MYD</a></td>
<td><a href="/data/mod14a1/h28v04_shp.7z">MOD</a><br>
<a href="/data/myd14a1/h28v04_shp.7z">MYD</a></td>
</tr>
</tbody></table>

Скачать [все данные](/data/mod14a1-myd14a1/mod14a1-myd14a1.7z) одним архивом.

## Основная литература по продуктам

Giglio, L. (2010). MODIS Collection 5 Active Fire Product User's Guide Version 2.4. 18 February 2010. ([скачать](/docs/mod14_users_guide_2.4.pdf))

Justice, C. O., L. Giglio, et al. (2006). Algorithm Technical Background Document. MODIS fire products. Version 2.3, 1 October 2006 ([скачать](/docs/atbd_mod14.pdf)).\
Justice, C. O., L. Giglio, et al. (2002). "The MODIS fire products." Remote Sensing of Environment 83(1-2): 244-262 ([скачать](/docs/justice02_the_modis_fire_products.pdf))
