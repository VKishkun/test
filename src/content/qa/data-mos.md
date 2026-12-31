---
title: 'Нормализованные данные с портала открытых данных Москвы'
ann: 'Описание данных и копия данных в более удобном для ГИС формате'
created: 2013-03-12
authors:
  - name: 'Максим Дубинин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2'
  - name: 'Денис Рыков'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=6901'
forumThread: 12882
---

Источник данных: Портал открытых данных г. Москва <http://data.mos.ru>

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Об исходных данных](#Об_исходных_данных)
- [2 Сомнительные места организации и ошибки в исходных данных](#Сомнительные_места_организации_и_ошибки_в_исходных_данных)
- [3 TODO](#TODO)
- [4 Актуальность производных данных и архив](#Актуальность_производных_данных_и_архив)
  - [4.1 Что делать если в свежей версии поломаны данные?](#Что_делать_если_в_свежей_версии_поломаны_данные?)
- [5 Нормализованные данные](#Нормализованные_данные)
  - [5.1 О нормализованных данных](#О_нормализованных_данных)
  - [5.2 Скачать данные](#Скачать_данные)
- [6 Известные проблемы нормализации](#Известные_проблемы_нормализации)
- [7 Использованные скрипты и сопутствующие файлы, процесс обновления](#Использованные_скрипты_и_сопутствующие_файлы,_процесс_обновления)

## <a id="Об_исходных_данных"></a>Об исходных данных

Системы координат данных:

- EPSG: 4326 (latlon/WGS84)
- EPSG: 3857 (Web Mercator/WGS84)
- Местная московская система координат (ПМСК [1](http://sngo.mggt.ru/coord-systems.html), [2](http://www.mggt.ru/geo/ogs.html))

Формат данных: CSV\
Кодировка: UTF-8\
Формат хранения геометрий: WKT или пара полей с координатами.

[Лицензия данных](http://data.mos.ru/about/terms/) разрешает любое использование (включая коммерческое) при условии наличия ссылки на первоисточник.

```
Условия использования набора данных не предполагают ограничений использования набора данных в некоммерческих и коммерческих целях.
```

Лицензия не указывает явным образом согласие с CT OpenStreetMap.

## <a id="Сомнительные_места_организации_и_ошибки_в_исходных_данных"></a>Сомнительные места организации и ошибки в исходных данных

Уровень проблемности этих пунктов разный. Некоторые из них не позволят даже начать работу с данными, многие улучшили бы данные, но не помешают их использовать специалисту. Пометка "-\> исправлено" означает, что данная проблема исправлена в нормализованной версии данных представленных в этом проекте.

1. Служебная информация в названиях полей *-\> исправлено*
2. Исходные данные в системе координат: EPSG:3857 (плохая СК для распространения векторных данных) *-\> исправлено*
3. Исходные данные в системе координат: ПМСК (местная система координат г. Москвы) (ужасная СК для распространения векторных данных) *-\> исправлено*
4. Смешивание данных в разных системах координат в одних и тех же столбцах в одном наборе данных *-\> исправлено*
5. Непоследовательное применение WKT представлений координат, то используется, то не используется.
6. Названия полей на кириллице (проблемы с конвертацией в ESRI Shape) *-\> исправлено*
7. Названия полей очень длинные (проблемы с конвертацией в ESRI Shape) *-\> исправлено*
8. Названия полей содержат спецсимволы (например "№", "/", "," - проблемы с конвертацией) *-\> исправлено*
9. Названия полей содержат разрывы строк (например: [782.csv](/data/mos.ru/20130806/782.7z) от 20130806) *-\> исправлено*
10. Одни и те же названия полей то в кавычках, то без (просто некрасиво) *-\> исправлено*
11. Одни и те же названия полей то с пробелами, то с "\_" вместо пробелов (просто некрасиво) *-\> исправлено*
12. Названия полей с опечатками (например "1_Дополнителтная информация", "0_Дифицит_профицит", просто некрасиво) *-\> исправлено*
13. Варианты в названиях полей обозначающие одно и тоже (например "0_POINT_X", "0_X", просто некрасиво) *-\> исправлено*
14. Отсутствуют вспомогательные файлы описания системы координат данных *-\> исправлено*
15. Отсутствуют файлы csvt (проблемы с конвертацией с распознаванием корректного типа значений) *-\> исправлено*
16. Отсутствуют файлы vrt (проблемы с немедленной подгрузкой данных в ГИС) *-\> исправлено*
17. Многочисленные неоправданные последовательности символов "пробел" в атрибутике *-\> исправлено*
18. Пустые поля. ";" в конце заголовка и ";" в конце каждой записи (пример: 619), иногда нерегулярно встречается "; " *-\> исправлено*
19. На данный момент (20130609) многие наборы данных, ранее имевшие геопривязку, ее [потеряли](https://twitter.com/gislab/status/336937394886549504) - [используйте архивные версии](/qa/data-mos/#.D0.A7.D1.82.D0.BE_.D0.B4.D0.B5.D0.BB.D0.B0.D1.82.D1.8C_.D0.B5.D1.81.D0.BB.D0.B8_.D0.B2_.D1.81.D0.B2.D0.B5.D0.B6.D0.B5.D0.B9_.D0.B2.D0.B5.D1.80.D1.81.D0.B8.D0.B8_.D0.BF.D0.BE.D0.BB.D0.BE.D0.BC.D0.B0.D0.BD.D1.8B_.D0.B4.D0.B0.D0.BD.D0.BD.D1.8B.D0.B5.3F).
20. Неоправданные разрывы строк в записях (например: [493.csv](/data/mos.ru/20130806/493.7z) от 20130806, [форум](https://gis-lab.info/forum/viewtopic.php?f=3&t=12882&p=90207#p90207)) *-\> исправлено*
21. Названия полей отсутствующие в принципе (например пропавшее поле WKT [562.csv](/data/mos.ru/20130806/562.7z) от 20130806) *-\> исправлено*
22. Различные переносы строк - Windows, UNIX (сравнить например [493.csv](/data/mos.ru/20130806/493.7z) и [914.csv](/data/mos.ru/20130806/914.7z) от 20130806) *-\> исправлено*
23. Поля с координатами называются так, что невозможно понять, что там координаты (например: поля X,Y [501.csv](/data/mos.ru/20130929/501.7z) от 201309029 называются "0_Тип Выходного" и "0_Доп информация") *-\> исправлено*
24. Поля с координатами называются так, как будто они в одной СК, когда на самом деле они в другой (например: поля X,Y \[589.7z 589.csv\] от 2013???? называются "X_MSK77;Y_MSK77")
25. Поля с координатами неправильно указаны в заголовке (например: поля X,Y [591.csv](http://data.mos.ru/datasets/591) или [673.csv](http://data.mos.ru/datasets/673) от 20131212 соответствуют телефону и времени работы) *-\> исправлено*

## <a id="TODO"></a>TODO

Мы будем рады если кто-то подключится и поможет со следующими делами.

1. \*.csvt файлы пока рассматривают все поля как тип String(255). Нужно пройтись по всем полям и выяснить их тип, добавив его в fields.csv *\<- вручную*
2. создать \*.qml *\<- вручную*
3. сконвертировать все в GeoJSON *\<- скриптом (пока скрипта нет)*
4. обновлять только обновившееся, дату можно взять из метаданных, (но вдруг нас обманут? :) либо побайтово сравнивать с пред.версией CSV *\<- плохая идея*
5. добавить поле CODE_OLD показывающее как набор данных назывался в предыдущих версиях *\<- вручную*
6. добавить отдельную таблицу удаленных (unavailable) наборов данных *\<- скриптом (доделать batch_table.py)*
7. добавить поле "Геоданные, вообще" - показывающее есть ли геоданные в любой версии набора \<- вручную
8. переделать таблицу замен имен полей *\<- скриптом + вручную*

## <a id="Актуальность_производных_данных_и_архив"></a>Актуальность производных данных и архив

Текущая версия данных расположенная здесь: 12 декабря 2013.

Чтобы посмотреть архивную версию данных, возьмите ссылку из таблице ниже и добавьте дату в формате YYYYMMDD. Например:\
Актуальная версия:

<pre> <a rel="nofollow" class="external free" href="/data/mos.ru/493_shp.7z">http://gis-lab.info/data/mos.ru/493_shp.7z</a>
</pre>

Архивная:

<pre> <a rel="nofollow" class="external free" href="/data/mos.ru/20130213/493_shp.7z">http://gis-lab.info/data/mos.ru/20130213/493_shp.7z</a>
</pre>

Доступны архивы за следующие числа:\
[20130213](/data/mos.ru/20130213),[20130222](/data/mos.ru/20130222),[20130503](/data/mos.ru/20130503),[20130522](/data/mos.ru/20130522),[20130611](/data/mos.ru/20130611),[20130626](/data/mos.ru/20130626),[20130806](/data/mos.ru/20130806),[20130929](/data/mos.ru/20130929),[20131212](/data/mos.ru/20131212)

Вы можете также воспользоваться [специальным сервисом](/qa/data-mos-control/), который следит за обновлениями исходных данных на data.mos.ru и архивирует все версии. Пока этот сервис не занимается нормализацией данных. Планируется объединить эти два сервиса.

### <a id="Что_делать_если_в_свежей_версии_поломаны_данные?"></a>Что делать если в свежей версии поломаны данные?

ДИТ периодически "ломает" выкладываемые данные (см. перечень проблем выше). Возможно данные или геоданные не поломаны в архивной версии. Соответственно, чтобы восстановить данные, нужно взять их предыдущую версию. Для этого нужно:

1. Выбрать одну из архивных версий выше, например [20130222](/data/mos.ru/20130222/).
2. Определить старый номер набора данных (да, у ДИТа нестабильные номера наборов данных), посмотрев в файл [\_list.csv](/data/mos.ru/20130222/_list.csv) лежащий в папке архива. Если такого файла нет, то нужно посмотреть список наборов по этой [ссылке](/data/mos.ru/data/_listings/_general.csv).
3. Определить старый номер этого набора (если он изменился) и скачать соответствующий набор из папки архива.

## <a id="Нормализованные_данные"></a>Нормализованные данные

### <a id="О_нормализованных_данных"></a>О нормализованных данных

Все данные - в UTF-8, геометрии - в EPSG:4326. Дополнительно 2 поля: LAT, LON содержащие координаты исходно хранящиеся в 3 разных системах (см. выше), приведенные в эту систему координат в преобразованных данных.

В таблице в поле Источник и Данные данные для скачивания:

- **csv** - исходные данные 'как есть' на data.mos.ru.
- **csv-norm** - данные в формате CSV, с нормализованными названиями полей, \*.csvt, \*.prj, \*.vrt файлами.
- **shp** - данные в формате ESRI Shape (максимальная длина строк 255 символов).
- **osm** - данные в формате OSM XML, без обрезки атрибутики.

[Полный перечень](/data/mos.ru/_fields.csv) названий полей и их замен для нормализованых данных.

### <a id="Скачать_данные"></a>Скачать данные

Поля:

- "Изменение" - сравнение с версией от 20130929. Цветами показаны: <span style="background-color:LightGreen">увеличение</span> или <span style="background-color:Salmon">уменьшение</span> количества объектов, <span style="background-color:Yellow">новый набор</span> (отсутствовавший 20130929)
- "Геоданные, официально" - значится ли, что это геоданные на официальном портале.
- "Геоданные, реально" - есть ли геоданные в последней версии данных, если нет, см. также [тут](/qa/data-mos/#.D0.A7.D1.82.D0.BE_.D0.B4.D0.B5.D0.BB.D0.B0.D1.82.D1.8C_.D0.B5.D1.81.D0.BB.D0.B8_.D0.B2_.D1.81.D0.B2.D0.B5.D0.B6.D0.B5.D0.B9_.D0.B2.D0.B5.D1.80.D1.81.D0.B8.D0.B8_.D0.BF.D0.BE.D0.BB.D0.BE.D0.BC.D0.B0.D0.BD.D1.8B_.D0.B4.D0.B0.D0.BD.D0.BD.D1.8B.D0.B5.3F).

<table class="wikitable sortable" border="1" width="100%">
<tbody><tr>
<th>Код
</th>
<th>Описание набора
</th>
<th>Категория
</th>
<th>Объектов
</th>
<th>Изменение
</th>
<th>Геоданные<br>официально
</th>
<th>Геоданные<br>реально
</th>
<th>Оригинал
</th>
<th>Версии
</th>
<th>Данные
</th></tr>
<tr>
<td>
</td>
<td>Все данные
</td>
<td>Все
</td>
<td>
</td>
<td>
</td>
<td>
</td>
<td>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/csv.7z">csv</a>
</td>
<td>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/osm.7z">osm</a>
</td></tr>
<tr>
<td>
</td>
<td>
</td>
<td>
</td>
<td>
</td>
<td>
</td>
<td>
</td>
<td>
</td>
<td>
</td>
<td>
</td></tr>
<tr>
<td>493
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/493">Дома культуры и клубы</a>
</td>
<td>Досуг и отдых
</td>
<td>245
</td>
<td bgcolor="Salmon">-34
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/493.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/493/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/493/493_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/493_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/493_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/493_osm.7z">osm</a>
</td></tr>
<tr>
<td>494
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/494">Парки (включая парки не подведомственные)</a>
</td>
<td>Досуг и отдых
</td>
<td>80
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/494.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/494/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/494/494_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/494_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/494_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/494_osm.7z">osm</a>
</td></tr>
<tr>
<td>495
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/495">Кинотеатры</a>
</td>
<td>Досуг и отдых
</td>
<td>159
</td>
<td bgcolor="Salmon">-45
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/495.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/495/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/495/495_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/495_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/495_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/495_osm.7z">osm</a>
</td></tr>
<tr>
<td>496
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/496">Молодежные центры</a>
</td>
<td>Досуг и отдых
</td>
<td>15
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/496.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/496/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/496/496_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/496_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/496_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/496_osm.7z">osm</a>
</td></tr>
<tr>
<td>497
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/497">Учреждения семейной и молодежной политики</a>
</td>
<td>Досуг и отдых
</td>
<td>5
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/497.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/497/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/497/497_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/497_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/497_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/497_osm.7z">osm</a>
</td></tr>
<tr>
<td>498
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/498">Аттракционная техника с механическим приводом, установленная в скверах и парках</a>
</td>
<td>Досуг и отдых
</td>
<td>462
</td>
<td bgcolor="LightGreen">+74
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/498.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/498/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/498/498_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/498_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/498_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/498_osm.7z">osm</a>
</td></tr>
<tr>
<td>499
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/499">Государственные учреждения, подведомственные Департаменту жилищно-коммунального хозяйства и благоустройства города Москвы</a>
</td>
<td>Жилищно-коммунальное хозяйство
</td>
<td>27
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/499.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/499/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/499/499_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/499_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/499_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/499_osm.7z">osm</a>
</td></tr>
<tr>
<td>500
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/500">Районные инженерные службы</a>
</td>
<td>Жилищно-коммунальное хозяйство
</td>
<td>119
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/500.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/500/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/500/500_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/500_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/500_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/500_osm.7z">osm</a>
</td></tr>
<tr>
<td>501
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/501">Аптеки</a>
</td>
<td>Здравоохранение
</td>
<td>4119
</td>
<td bgcolor="Salmon">-2
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/501.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/501/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/501/501_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/501_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/501_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/501_osm.7z">osm</a>
</td></tr>
<tr>
<td>502
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/502">Больницы города Москвы</a>
</td>
<td>Здравоохранение
</td>
<td>23
</td>
<td bgcolor="Salmon">-77
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/502.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/502/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/502/502_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/502_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/502_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/502_osm.7z">osm</a>
</td></tr>
<tr>
<td>503
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/503">Городские поликлиники</a>
</td>
<td>Здравоохранение
</td>
<td>274
</td>
<td bgcolor="LightGreen">+88
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/503.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/503/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/503/503_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/503_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/503_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/503_osm.7z">osm</a>
</td></tr>
<tr>
<td>504
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/504">Госпитали всех наименований, учредителем которых является город Москва</a>
</td>
<td>Здравоохранение
</td>
<td>4
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/504.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/504/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/504/504_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/504_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/504_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/504_osm.7z">osm</a>
</td></tr>
<tr>
<td>505
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/505">Детские поликлиники</a>
</td>
<td>Здравоохранение
</td>
<td>185
</td>
<td bgcolor="LightGreen">+13
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/505.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/505/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/505/505_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/505_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/505_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/505_osm.7z">osm</a>
</td></tr>
<tr>
<td>506
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/506">Детские стоматологические поликлиники</a>
</td>
<td>Здравоохранение
</td>
<td>37
</td>
<td bgcolor="LightGreen">+12
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/506.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/506/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/506/506_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/506_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/506_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/506_osm.7z">osm</a>
</td></tr>
<tr>
<td>507
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/507">Диспансеры</a>
</td>
<td>Здравоохранение
</td>
<td>91
</td>
<td bgcolor="LightGreen">+37
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/507.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/507/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/507/507_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/507_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/507_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/507_osm.7z">osm</a>
</td></tr>
<tr>
<td>508
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/508">Дома ребенка</a>
</td>
<td>Здравоохранение
</td>
<td>17
</td>
<td bgcolor="LightGreen">+1
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/508.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/508/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/508/508_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/508_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/508_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/508_osm.7z">osm</a>
</td></tr>
<tr>
<td>509
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/509">Женские консультации</a>
</td>
<td>Здравоохранение
</td>
<td>92
</td>
<td bgcolor="LightGreen">+74
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/509.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/509/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/509/509_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/509_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/509_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/509_osm.7z">osm</a>
</td></tr>
<tr>
<td>510
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/510">Здравоохранение. Санатории</a>
</td>
<td>Здравоохранение
</td>
<td>21
</td>
<td bgcolor="Salmon">-21
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/510.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/510/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/510/510_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/510_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/510_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/510_osm.7z">osm</a>
</td></tr>
<tr>
<td>511
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/511">Консультативно диагностические центры</a>
</td>
<td>Здравоохранение
</td>
<td>18
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/511.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/511/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/511/511_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/511_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/511_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/511_osm.7z">osm</a>
</td></tr>
<tr>
<td>512
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/512">Молочные кухни</a>
</td>
<td>Здравоохранение
</td>
<td>194
</td>
<td bgcolor="LightGreen">+49
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/512.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/512/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/512/512_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/512_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/512_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/512_osm.7z">osm</a>
</td></tr>
<tr>
<td>513
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/513">Научно-практические медицинские центры, учредителем которых является город Москва</a>
</td>
<td>Здравоохранение
</td>
<td>36
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/513.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/513/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/513/513_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/513_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/513_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/513_osm.7z">osm</a>
</td></tr>
<tr>
<td>514
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/514">Родильные дома г. Москвы</a>
</td>
<td>Здравоохранение
</td>
<td>28
</td>
<td bgcolor="LightGreen">+5
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/514.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/514/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/514/514_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/514_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/514_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/514_osm.7z">osm</a>
</td></tr>
<tr>
<td>515
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/515">Станции переливания крови</a>
</td>
<td>Здравоохранение
</td>
<td>18
</td>
<td bgcolor="LightGreen">+17
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/515.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/515/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/515/515_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/515_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/515_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/515_osm.7z">osm</a>
</td></tr>
<tr>
<td>516
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/516">Станции скорой и неотложной медицинской помощи</a>
</td>
<td>Здравоохранение
</td>
<td>96
</td>
<td bgcolor="LightGreen">+95
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/516.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/516/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/516/516_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/516_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/516_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/516_osm.7z">osm</a>
</td></tr>
<tr>
<td>517
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/517">Стационары</a>
</td>
<td>Здравоохранение
</td>
<td>63
</td>
<td bgcolor="LightGreen">+4
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/517.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/517/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/517/517_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/517_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/517_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/517_osm.7z">osm</a>
</td></tr>
<tr>
<td>518
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/518">Стоматологические поликлиники</a>
</td>
<td>Здравоохранение
</td>
<td>97
</td>
<td bgcolor="LightGreen">+60
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/518.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/518/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/518/518_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/518_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/518_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/518_osm.7z">osm</a>
</td></tr>
<tr>
<td>519
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/519">Хосписы</a>
</td>
<td>Здравоохранение
</td>
<td>8
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/519.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/519/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/519/519_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/519_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/519_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/519_osm.7z">osm</a>
</td></tr>
<tr>
<td>520
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/520">Паспортизация квартир в домах-новостройках, строительство которых выполнено за счет городского бюджета и по инвестиционным проектам</a>
</td>
<td>Имущество и земля города Москвы
</td>
<td>1041
</td>
<td bgcolor="LightGreen">+4
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/520.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/520/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/520/520_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/520_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/520_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/520_osm.7z">osm</a>
</td></tr>
<tr>
<td>521
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/521">Земельные участки, находящиеся в собственности г. Москвы</a>
</td>
<td>Имущество и земля города Москвы
</td>
<td>1000
</td>
<td>0
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/521.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/521/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/521/521_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/521_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/521_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/521_osm.7z">osm</a>
</td></tr>
<tr>
<td>522
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/522">Рейтинг топ-100 должников арендной платы</a>
</td>
<td>Имущество и земля города Москвы
</td>
<td>100
</td>
<td>0
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/522.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/522/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/522/522_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/522_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/522_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/522_osm.7z">osm</a>
</td></tr>
<tr>
<td>523
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/523">Нежилые помещения, зарегистрированные в собственность г. Москвы</a>
</td>
<td>Имущество и земля города Москвы
</td>
<td>37849
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/523.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/523/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/523/523_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/523_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/523_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/523_osm.7z">osm</a>
</td></tr>
<tr>
<td>524
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/524">Ремонтируемые объекты жилищного фонда</a>
</td>
<td>Имущество и земля города Москвы
</td>
<td>1050
</td>
<td>0
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/524.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/524/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/524/524_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/524_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/524_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/524_osm.7z">osm</a>
</td></tr>
<tr>
<td>525
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/525">Ремонтируемые объекты нежилого фонда</a>
</td>
<td>Имущество и земля города Москвы
</td>
<td>41
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/525.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/525/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/525/525_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/525_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/525_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/525_osm.7z">osm</a>
</td></tr>
<tr>
<td>526
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/526">Библиотеки</a>
</td>
<td>Культура
</td>
<td>470
</td>
<td bgcolor="Salmon">-54
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/526.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/526/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/526/526_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/526_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/526_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/526_osm.7z">osm</a>
</td></tr>
<tr>
<td>527
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/527">Выставочные залы</a>
</td>
<td>Культура
</td>
<td>25
</td>
<td bgcolor="Salmon">-1
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/527.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/527/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/527/527_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/527_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/527_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/527_osm.7z">osm</a>
</td></tr>
<tr>
<td>528
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/528">Концертные организации</a>
</td>
<td>Культура
</td>
<td>80
</td>
<td bgcolor="Salmon">-7
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/528.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/528/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/528/528_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/528_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/528_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/528_osm.7z">osm</a>
</td></tr>
<tr>
<td>529
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/529">Музеи</a>
</td>
<td>Культура
</td>
<td>303
</td>
<td bgcolor="LightGreen">+15
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/529.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/529/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/529/529_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/529_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/529_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/529_osm.7z">osm</a>
</td></tr>
<tr>
<td>530
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/530">Объекты культурного наследия и Выявленные объекты культурного наследия</a>
</td>
<td>Культура
</td>
<td>6104
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/530.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/530/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/530/530_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/530_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/530_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/530_osm.7z">osm</a>
</td></tr>
<tr>
<td>531
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/531">Театры</a>
</td>
<td>Культура
</td>
<td>237
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/531.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/531/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/531/531_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/531_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/531_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/531_osm.7z">osm</a>
</td></tr>
<tr>
<td>532
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/532">Детские музыкальные школы</a>
</td>
<td>Образование
</td>
<td>107
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/532.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/532/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/532/532_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/532_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/532_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/532_osm.7z">osm</a>
</td></tr>
<tr>
<td>533
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/533">Детские художественные школы</a>
</td>
<td>Образование
</td>
<td>19
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/533.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/533/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/533/533_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/533_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/533_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/533_osm.7z">osm</a>
</td></tr>
<tr>
<td>534
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/534">Детские школы искусств</a>
</td>
<td>Образование
</td>
<td>47
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/534.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/534/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/534/534_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/534_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/534_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/534_osm.7z">osm</a>
</td></tr>
<tr>
<td>535
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/535">Вечерние школы</a>
</td>
<td>Образование
</td>
<td>10
</td>
<td bgcolor="LightGreen">+3
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/535.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/535/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/535/535_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/535_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/535_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/535_osm.7z">osm</a>
</td></tr>
<tr>
<td>536
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/536">Военно-патриотическое направление</a>
</td>
<td>Образование
</td>
<td>92
</td>
<td bgcolor="LightGreen">+83
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/536.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/536/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/536/536_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/536_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/536_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/536_osm.7z">osm</a>
</td></tr>
<tr>
<td>537
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/537">Учреждения высшего профессионального образования</a>
</td>
<td>Образование
</td>
<td>46
</td>
<td bgcolor="LightGreen">+36
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/537.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/537/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/537/537_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/537_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/537_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/537_osm.7z">osm</a>
</td></tr>
<tr>
<td>538
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/538">Гимназия</a>
</td>
<td>Образование
</td>
<td>169
</td>
<td bgcolor="LightGreen">+85
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/538.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/538/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/538/538_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/538_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/538_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/538_osm.7z">osm</a>
</td></tr>
<tr>
<td>539
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/539">Детские сады в составе школ (образовательные комплексы)</a>
</td>
<td>Образование
</td>
<td>876
</td>
<td bgcolor="LightGreen">+744
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/539.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/539/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/539/539_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/539_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/539_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/539_osm.7z">osm</a>
</td></tr>
<tr>
<td>540
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/540">Детские сады</a>
</td>
<td>Образование
</td>
<td>1925
</td>
<td bgcolor="LightGreen">+770
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/540.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/540/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/540/540_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/540_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/540_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/540_osm.7z">osm</a>
</td></tr>
<tr>
<td>541
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/541">Детский сад комбинированного вида</a>
</td>
<td>Образование
</td>
<td>481
</td>
<td bgcolor="LightGreen">+76
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/541.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/541/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/541/541_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/541_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/541_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/541_osm.7z">osm</a>
</td></tr>
<tr>
<td>542
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/542">Детский сад компенсирующего вида</a>
</td>
<td>Образование
</td>
<td>191
</td>
<td bgcolor="LightGreen">+1
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/542.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/542/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/542/542_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/542_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/542_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/542_osm.7z">osm</a>
</td></tr>
<tr>
<td>543
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/543">Естественнонаучное направление</a>
</td>
<td>Образование
</td>
<td>72
</td>
<td bgcolor="LightGreen">+66
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/543.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/543/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/543/543_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/543_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/543_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/543_osm.7z">osm</a>
</td></tr>
<tr>
<td>544
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/544">Кадетские школы</a>
</td>
<td>Образование
</td>
<td>9
</td>
<td bgcolor="LightGreen">+1
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/544.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/544/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/544/544_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/544_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/544_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/544_osm.7z">osm</a>
</td></tr>
<tr>
<td>545
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/545">Кадетские школы-интернаты</a>
</td>
<td>Образование
</td>
<td>25
</td>
<td bgcolor="LightGreen">+14
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/545.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/545/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/545/545_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/545_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/545_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/545_osm.7z">osm</a>
</td></tr>
<tr>
<td>546
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/546">Колледжи</a>
</td>
<td>Образование
</td>
<td>285
</td>
<td bgcolor="LightGreen">+178
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/546.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/546/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/546/546_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/546_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/546_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/546_osm.7z">osm</a>
</td></tr>
<tr>
<td>547
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/547">Коррекционная начальная школа-детский сад</a>
</td>
<td>Образование
</td>
<td>8
</td>
<td bgcolor="LightGreen">+3
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/547.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/547/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/547/547_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/547_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/547_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/547_osm.7z">osm</a>
</td></tr>
<tr>
<td>548
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/548">Коррекционная общеобразовательная школа</a>
</td>
<td>Образование
</td>
<td>29
</td>
<td bgcolor="LightGreen">+4
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/548.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/548/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/548/548_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/548_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/548_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/548_osm.7z">osm</a>
</td></tr>
<tr>
<td>549
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/549">Коррекционная общеобразовательная школа-интернат</a>
</td>
<td>Образование
</td>
<td>57
</td>
<td bgcolor="LightGreen">+28
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/549.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/549/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/549/549_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/549_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/549_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/549_osm.7z">osm</a>
</td></tr>
<tr>
<td>550
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/550">Коррекционная школа-интернат для детей-сирот и детей, оставшихся без попечения родителей</a>
</td>
<td>Образование
</td>
<td>4
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/550.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/550/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/550/550_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/550_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/550_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/550_osm.7z">osm</a>
</td></tr>
<tr>
<td>551
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/551">Культурологическое направление</a>
</td>
<td>Образование
</td>
<td>179
</td>
<td bgcolor="LightGreen">+119
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/551.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/551/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/551/551_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/551_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/551_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/551_osm.7z">osm</a>
</td></tr>
<tr>
<td>552
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/552">Лицей</a>
</td>
<td>Образование
</td>
<td>91
</td>
<td bgcolor="LightGreen">+51
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/552.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/552/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/552/552_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/552_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/552_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/552_osm.7z">osm</a>
</td></tr>
<tr>
<td>553
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/553">Научно-техническое направление</a>
</td>
<td>Образование
</td>
<td>147
</td>
<td bgcolor="LightGreen">+137
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/553.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/553/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/553/553_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/553_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/553_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/553_osm.7z">osm</a>
</td></tr>
<tr>
<td>554
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/554">Начальная школа - десткий сад компенсирующего вида</a>
</td>
<td>Образование
</td>
<td>21
</td>
<td bgcolor="LightGreen">+7
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/554.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/554/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/554/554_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/554_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/554_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/554_osm.7z">osm</a>
</td></tr>
<tr>
<td>555
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/555">Начальная школа - детский сад</a>
</td>
<td>Образование
</td>
<td>21
</td>
<td bgcolor="LightGreen">+8
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/555.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/555/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/555/555_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/555_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/555_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/555_osm.7z">osm</a>
</td></tr>
<tr>
<td>556
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/556">Образовательные учреждения города Москвы, реализующие программы среднего профессионального образования. Техникумы</a>
</td>
<td>Образование
</td>
<td>27
</td>
<td bgcolor="LightGreen">+18
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/556.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/556/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/556/556_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/556_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/556_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/556_osm.7z">osm</a>
</td></tr>
<tr>
<td>557
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/557">Прогимназия</a>
</td>
<td>Образование
</td>
<td>28
</td>
<td bgcolor="LightGreen">+4
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/557.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/557/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/557/557_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/557_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/557_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/557_osm.7z">osm</a>
</td></tr>
<tr>
<td>559
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/559">Санаторная школа-интернат</a>
</td>
<td>Образование
</td>
<td>11
</td>
<td bgcolor="LightGreen">+6
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/559.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/559/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/559/559_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/559_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/559_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/559_osm.7z">osm</a>
</td></tr>
<tr>
<td>560
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/560">Санаторно-лесная школа</a>
</td>
<td>Образование
</td>
<td>5
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/560.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/560/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/560/560_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/560_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/560_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/560_osm.7z">osm</a>
</td></tr>
<tr>
<td>561
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/561">Социально-педагогическое направление</a>
</td>
<td>Образование
</td>
<td>195
</td>
<td bgcolor="LightGreen">+154
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/561.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/561/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/561/561_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/561_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/561_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/561_osm.7z">osm</a>
</td></tr>
<tr>
<td>562
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/562">Социально-экономическое направление</a>
</td>
<td>Образование
</td>
<td>28
</td>
<td bgcolor="LightGreen">+26
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/562.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/562/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/562/562_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/562_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/562_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/562_osm.7z">osm</a>
</td></tr>
<tr>
<td>563
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/563">Специальная общеобразовательная школа для детей и подростков с девиантным поведением</a>
</td>
<td>Образование
</td>
<td>6
</td>
<td bgcolor="Salmon">-1
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/563.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/563/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/563/563_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/563_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/563_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/563_osm.7z">osm</a>
</td></tr>
<tr>
<td>564
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/564">Спортивно-техническое направление</a>
</td>
<td>Образование
</td>
<td>93
</td>
<td bgcolor="LightGreen">+91
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/564.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/564/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/564/564_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/564_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/564_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/564_osm.7z">osm</a>
</td></tr>
<tr>
<td>565
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/565">Средняя образовательная школа</a>
</td>
<td>Образование
</td>
<td>1230
</td>
<td bgcolor="LightGreen">+444
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/565.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/565/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/565/565_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/565_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/565_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/565_osm.7z">osm</a>
</td></tr>
<tr>
<td>566
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/566">Средняя образовательная школа "Школа Здоровья"</a>
</td>
<td>Образование
</td>
<td>65
</td>
<td bgcolor="LightGreen">+6
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/566.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/566/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/566/566_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/566_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/566_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/566_osm.7z">osm</a>
</td></tr>
<tr>
<td>567
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/567">Средняя образовательная школа с углубленным изучением отдельных предметов</a>
</td>
<td>Образование
</td>
<td>267
</td>
<td bgcolor="LightGreen">+98
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/567.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/567/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/567/567_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/567_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/567_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/567_osm.7z">osm</a>
</td></tr>
<tr>
<td>568
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/568">Средняя общеобразовательная школа с этнокультурным (национальным) компонентом образования</a>
</td>
<td>Образование
</td>
<td>24
</td>
<td bgcolor="LightGreen">+2
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/568.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/568/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/568/568_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/568_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/568_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/568_osm.7z">osm</a>
</td></tr>
<tr>
<td>569
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/569">Туристко-краеведческое направление</a>
</td>
<td>Образование
</td>
<td>136
</td>
<td bgcolor="LightGreen">+127
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/569.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/569/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/569/569_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/569_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/569_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/569_osm.7z">osm</a>
</td></tr>
<tr>
<td>570
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/570">Учебно-производственные комбинаты</a>
</td>
<td>Образование
</td>
<td>6
</td>
<td bgcolor="LightGreen">+3
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/570.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/570/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/570/570_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/570_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/570_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/570_osm.7z">osm</a>
</td></tr>
<tr>
<td>571
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/571">Учреждения для детей-сирот и детей, оставшихся без попечения родителей</a>
</td>
<td>Образование
</td>
<td>29
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/571.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/571/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/571/571_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/571_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/571_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/571_osm.7z">osm</a>
</td></tr>
<tr>
<td>572
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/572">Физкультурно-спортивное направление</a>
</td>
<td>Образование
</td>
<td>199
</td>
<td bgcolor="LightGreen">+185
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/572.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/572/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/572/572_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/572_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/572_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/572_osm.7z">osm</a>
</td></tr>
<tr>
<td>573
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/573">Художественно-эстетическое направление</a>
</td>
<td>Образование
</td>
<td>206
</td>
<td bgcolor="LightGreen">+132
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/573.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/573/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/573/573_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/573_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/573_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/573_osm.7z">osm</a>
</td></tr>
<tr>
<td>574
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/574">Центр диагностики и консультирования</a>
</td>
<td>Образование
</td>
<td>69
</td>
<td bgcolor="LightGreen">+63
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/574.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/574/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/574/574_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/574_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/574_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/574_osm.7z">osm</a>
</td></tr>
<tr>
<td>575
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/575">Центр лечебной педагогики и дифференцированного обучения</a>
</td>
<td>Образование
</td>
<td>4
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/575.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/575/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/575/575_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/575_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/575_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/575_osm.7z">osm</a>
</td></tr>
<tr>
<td>576
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/576">Центр образования</a>
</td>
<td>Образование
</td>
<td>255
</td>
<td bgcolor="LightGreen">+75
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/576.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/576/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/576/576_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/576_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/576_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/576_osm.7z">osm</a>
</td></tr>
<tr>
<td>577
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/577">Центр психолого-педагогической реабилитации и коррекции</a>
</td>
<td>Образование
</td>
<td>17
</td>
<td bgcolor="LightGreen">+1
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/577.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/577/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/577/577_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/577_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/577_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/577_osm.7z">osm</a>
</td></tr>
<tr>
<td>578
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/578">Центры повышения квалификации</a>
</td>
<td>Образование
</td>
<td>2
</td>
<td bgcolor="Salmon">-1
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/578.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/578/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/578/578_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/578_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/578_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/578_osm.7z">osm</a>
</td></tr>
<tr>
<td>579
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/579">Центры психолого-медико-социального сопровождения</a>
</td>
<td>Образование
</td>
<td>39
</td>
<td bgcolor="LightGreen">+14
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/579.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/579/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/579/579_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/579_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/579_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/579_osm.7z">osm</a>
</td></tr>
<tr>
<td>580
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/580">Школа-интернат для детей-сирот и детей, оставшихся без попечения родителей</a>
</td>
<td>Образование
</td>
<td>3
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/580.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/580/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/580/580_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/580_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/580_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/580_osm.7z">osm</a>
</td></tr>
<tr>
<td>581
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/581">Школы надомного обучения</a>
</td>
<td>Образование
</td>
<td>13
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/581.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/581/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/581/581_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/581_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/581_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/581_osm.7z">osm</a>
</td></tr>
<tr>
<td>582
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/582">Школы, имеющие в своем составе детские сады (образовательные комплексы)</a>
</td>
<td>Образование
</td>
<td>876
</td>
<td bgcolor="LightGreen">+744
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/582.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/582/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/582/582_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/582_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/582_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/582_osm.7z">osm</a>
</td></tr>
<tr>
<td>583
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/583">Школы-интернаты</a>
</td>
<td>Образование
</td>
<td>22
</td>
<td bgcolor="LightGreen">+16
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/583.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/583/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/583/583_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/583_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/583_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/583_osm.7z">osm</a>
</td></tr>
<tr>
<td>584
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/584">Школы-интернаты с углубленным изучением отдельных предметов</a>
</td>
<td>Образование
</td>
<td>8
</td>
<td bgcolor="LightGreen">+4
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/584.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/584/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/584/584_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/584_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/584_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/584_osm.7z">osm</a>
</td></tr>
<tr>
<td>585
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/585">Эколого-биологическое направление</a>
</td>
<td>Образование
</td>
<td>116
</td>
<td bgcolor="LightGreen">+112
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/585.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/585/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/585/585_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/585_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/585_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/585_osm.7z">osm</a>
</td></tr>
<tr>
<td>586
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/586">Объекты розничной торговли и общественного питания, имеющие лицензию на розничную продажу алкогольной продукции с указанием срока ее дейст</a>
</td>
<td>Общественное питание
</td>
<td>10874
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/586.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/586/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/586/586_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/586_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/586_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/586_osm.7z">osm</a>
</td></tr>
<tr>
<td>587
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/587">Сезонные кафе при стационарных объектах общественного питания</a>
</td>
<td>Общественное питание
</td>
<td>1610
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/587.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/587/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/587/587_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/587_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/587_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/587_osm.7z">osm</a>
</td></tr>
<tr>
<td>588
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/588">Объекты гаражного назначения по программе «Народный гараж»</a>
</td>
<td>Объекты общегородских программ
</td>
<td>172
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/588.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/588/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/588/588_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/588_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/588_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/588_osm.7z">osm</a>
</td></tr>
<tr>
<td>589
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/589">Органы ЗАГС Москвы</a>
</td>
<td>Органы государственной власти города Москвы
</td>
<td>38
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/589.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/589/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/589/589_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/589_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/589_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/589_osm.7z">osm</a>
</td></tr>
<tr>
<td>590
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/590">Судебные участки мировых судей города Москвы</a>
</td>
<td>Органы государственной власти города Москвы
</td>
<td>438
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/590.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/590/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/590/590_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/590_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/590_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/590_osm.7z">osm</a>
</td></tr>
<tr>
<td>591
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/591">Перечень выданных субсидий организациям промышленности, науки и инновационной инфраструктуры города</a>
</td>
<td>Реестр справочной информации
</td>
<td>87
</td>
<td bgcolor="LightGreen">+35
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/591.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/591/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/591/591_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/591_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/591_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/591_osm.7z">osm</a>
</td></tr>
<tr>
<td>593
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/593">Перечень приоритетных продуктов и технологий, используемых в отраслях городского хозяйства</a>
</td>
<td>Реестр справочной информации
</td>
<td>580
</td>
<td bgcolor="LightGreen">+217
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/593.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/593/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/593/593_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/593_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/593_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/593_osm.7z">osm</a>
</td></tr>
<tr>
<td>594
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/594">Городские отделы жилищных субсидий</a>
</td>
<td>Социальная сфера
</td>
<td>130
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/594.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/594/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/594/594_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/594_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/594_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/594_osm.7z">osm</a>
</td></tr>
<tr>
<td>596
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/596">Центры социально-трудовой адаптации и профориентации</a>
</td>
<td>Социальная сфера
</td>
<td>5
</td>
<td bgcolor="LightGreen">+1
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/596.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/596/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/596/596_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/596_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/596_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/596_osm.7z">osm</a>
</td></tr>
<tr>
<td>597
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/597">Городской центр - Дети улиц</a>
</td>
<td>Социальная сфера
</td>
<td>12
</td>
<td bgcolor="Salmon">-5
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/597.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/597/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/597/597_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/597_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/597_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/597_osm.7z">osm</a>
</td></tr>
<tr>
<td>598
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/598">Детские дома</a>
</td>
<td>Социальная сфера
</td>
<td>27
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/598.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/598/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/598/598_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/598_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/598_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/598_osm.7z">osm</a>
</td></tr>
<tr>
<td>599
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/599">Объекты инфраструктуры приспособленные для инвалидов</a>
</td>
<td>Социальная сфера
</td>
<td>203
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/599.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/599/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/599/599_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/599_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/599_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/599_osm.7z">osm</a>
</td></tr>
<tr>
<td>600
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/600">Пансионаты для ветеранов</a>
</td>
<td>Социальная сфера
</td>
<td>9
</td>
<td bgcolor="Salmon">-5
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/600.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/600/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/600/600_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/600_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/600_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/600_osm.7z">osm</a>
</td></tr>
<tr>
<td>601
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/601">Психоневрологические интернаты</a>
</td>
<td>Социальная сфера
</td>
<td>12
</td>
<td bgcolor="Salmon">-6
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/601.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/601/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/601/601_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/601_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/601_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/601_osm.7z">osm</a>
</td></tr>
<tr>
<td>602
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/602">Территориальные центры социального обслуживания и филиалы</a>
</td>
<td>Социальная сфера
</td>
<td>127
</td>
<td bgcolor="Salmon">-4
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/602.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/602/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/602/602_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/602_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/602_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/602_osm.7z">osm</a>
</td></tr>
<tr>
<td>603
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/603">Управления социальной защиты населения</a>
</td>
<td>Социальная сфера
</td>
<td>127
</td>
<td bgcolor="LightGreen">+1
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/603.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/603/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/603/603_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/603_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/603_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/603_osm.7z">osm</a>
</td></tr>
<tr>
<td>604
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/604">Центр социальной помощи семье и детям</a>
</td>
<td>Социальная сфера
</td>
<td>36
</td>
<td bgcolor="Salmon">-1
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/604.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/604/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/604/604_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/604_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/604_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/604_osm.7z">osm</a>
</td></tr>
<tr>
<td>605
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/605">Центры психологической помощи</a>
</td>
<td>Социальная сфера
</td>
<td>13
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/605.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/605/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/605/605_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/605_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/605_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/605_osm.7z">osm</a>
</td></tr>
<tr>
<td>606
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/606">Центры реабилитации</a>
</td>
<td>Социальная сфера
</td>
<td>20
</td>
<td bgcolor="LightGreen">+4
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/606.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/606/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/606/606_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/606_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/606_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/606_osm.7z">osm</a>
</td></tr>
<tr>
<td>607
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/607">Объекты ритуального обслуживания</a>
</td>
<td>Социальная сфера
</td>
<td>77
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/607.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/607/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/607/607_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/607_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/607_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/607_osm.7z">osm</a>
</td></tr>
<tr>
<td>608
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/608">Отделы трудоустройства</a>
</td>
<td>Социальная сфера
</td>
<td>57
</td>
<td bgcolor="LightGreen">+5
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/608.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/608/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/608/608_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/608_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/608_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/608_osm.7z">osm</a>
</td></tr>
<tr>
<td>609
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/609">Специализированные центры труда и занятости населения города Москвы</a>
</td>
<td>Социальная сфера
</td>
<td>30
</td>
<td bgcolor="LightGreen">+1
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/609.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/609/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/609/609_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/609_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/609_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/609_osm.7z">osm</a>
</td></tr>
<tr>
<td>610
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/610">Центры занятости населения</a>
</td>
<td>Социальная сфера
</td>
<td>11
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/610.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/610/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/610/610_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/610_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/610_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/610_osm.7z">osm</a>
</td></tr>
<tr>
<td>611
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/611">Многофункциональные центры</a>
</td>
<td>Социальная сфера
</td>
<td>69
</td>
<td bgcolor="LightGreen">+4
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/611.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/611/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/611/611_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/611_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/611_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/611_osm.7z">osm</a>
</td></tr>
<tr>
<td>612
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/612">Расположение мест приема документов ДЗР</a>
</td>
<td>Территориальное планирование
</td>
<td>12
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/612.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/612/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/612/612_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/612_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/612_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/612_osm.7z">osm</a>
</td></tr>
<tr>
<td>613
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/613">Границы зон охраны объектов культурного наследия</a>
</td>
<td>Территориальное планирование
</td>
<td>456
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/613.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/613/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/613/613_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/613_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/613_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/613_osm.7z">osm</a>
</td></tr>
<tr>
<td>614
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/614">Границы территорий объектов культурного наследия</a>
</td>
<td>Территориальное планирование
</td>
<td>1483
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/614.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/614/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/614/614_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/614_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/614_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/614_osm.7z">osm</a>
</td></tr>
<tr>
<td>615
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/615">Границы административных округов г. Москвы</a>
</td>
<td>Территориальное планирование
</td>
<td>12
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/615.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/615/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/615/615_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/615_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/615_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/615_osm.7z">osm</a>
</td></tr>
<tr>
<td>616
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/616">Границы внутригородских муницип обр в г Москве</a>
</td>
<td>Территориальное планирование
</td>
<td>151
</td>
<td bgcolor="LightGreen">+1
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/616.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/616/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/616/616_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/616_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/616_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/616_osm.7z">osm</a>
</td></tr>
<tr>
<td>617
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/617">Границы районов города Москвы</a>
</td>
<td>Территориальное планирование
</td>
<td>129
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/617.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/617/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/617/617_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/617_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/617_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/617_osm.7z">osm</a>
</td></tr>
<tr>
<td>618
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/618">Границы территорий, по которым утверждены проекты планировок</a>
</td>
<td>Территориальное планирование
</td>
<td>287
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/618.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/618/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/618/618_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/618_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/618_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/618_osm.7z">osm</a>
</td></tr>
<tr>
<td>619
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/619">Нестационарные торговые объекты</a>
</td>
<td>Торговля
</td>
<td>10216
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/619.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/619/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/619/619_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/619_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/619_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/619_osm.7z">osm</a>
</td></tr>
<tr>
<td>620
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/620">Ярмарки выходного дня</a>
</td>
<td>Торговля
</td>
<td>118
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/620.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/620/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/620/620_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/620_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/620_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/620_osm.7z">osm</a>
</td></tr>
<tr>
<td>621
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/621">Парковки такси</a>
</td>
<td>Транспорт
</td>
<td>226
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/621.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/621/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/621/621_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/621_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/621_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/621_osm.7z">osm</a>
</td></tr>
<tr>
<td>622
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/622">Перехватывающие парковки</a>
</td>
<td>Транспорт
</td>
<td>62
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/622.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/622/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/622/622_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/622_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/622_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/622_osm.7z">osm</a>
</td></tr>
<tr>
<td>623
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/623">Платные парковки на улично-дорожной сети</a>
</td>
<td>Транспорт
</td>
<td>485
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/623.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/623/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/623/623_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/623_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/623_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/623_osm.7z">osm</a>
</td></tr>
<tr>
<td>624
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/624">Станции метрополитена</a>
</td>
<td>Транспорт
</td>
<td>579
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/624.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/624/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/624/624_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/624_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/624_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/624_osm.7z">osm</a>
</td></tr>
<tr>
<td>625
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/625">Объекты капитального ремонта улично-дорожной сети</a>
</td>
<td>Улично-дорожная сеть
</td>
<td>379
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/625.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/625/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/625/625_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/625_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/625_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/625_osm.7z">osm</a>
</td></tr>
<tr>
<td>626
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/626">Горнолыжные склоны Москвы</a>
</td>
<td>Физическая культура и спорт
</td>
<td>8
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/626.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/626/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/626/626_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/626_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/626_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/626_osm.7z">osm</a>
</td></tr>
<tr>
<td>627
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/627">Лыжные трассы города Москвы</a>
</td>
<td>Физическая культура и спорт
</td>
<td>197
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/627.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/627/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/627/627_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/627_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/627_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/627_osm.7z">osm</a>
</td></tr>
<tr>
<td>628
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/628">Открытые ледовые катки города Москвы</a>
</td>
<td>Физическая культура и спорт
</td>
<td>123
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/628.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/628/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/628/628_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/628_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/628_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/628_osm.7z">osm</a>
</td></tr>
<tr>
<td>629
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/629">Спортивные объекты города Москвы</a>
</td>
<td>Физическая культура и спорт
</td>
<td>256
</td>
<td bgcolor="Salmon">-3730
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/629.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/629/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/629/629_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/629_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/629_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/629_osm.7z">osm</a>
</td></tr>
<tr>
<td>630
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/630">Спортивные секции города Москвы</a>
</td>
<td>Физическая культура и спорт
</td>
<td>1762
</td>
<td bgcolor="LightGreen">+1
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/630.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/630/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/630/630_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/630_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/630_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/630_osm.7z">osm</a>
</td></tr>
<tr>
<td>651
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/651">Государственные казенные учреждения дирекции ЖКХ и благоустройства административных округов города Москвы</a>
</td>
<td>Жилищно-коммунальное хозяйство
</td>
<td>16
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/651.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/651/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/651/651_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/651_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/651_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/651_osm.7z">osm</a>
</td></tr>
<tr>
<td>652
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/652">Инфраструктура поддержки малого и среднего предпринимательства</a>
</td>
<td>Объекты общегородских программ
</td>
<td>11
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/652.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/652/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/652/652_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/652_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/652_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/652_osm.7z">osm</a>
</td></tr>
<tr>
<td>653
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/653">Региональные ярмарки</a>
</td>
<td>Торговля
</td>
<td>53
</td>
<td bgcolor="LightGreen">+24
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/653.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/653/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/653/653_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/653_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/653_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/653_osm.7z">osm</a>
</td></tr>
<tr>
<td>654
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/654">Розничные рынки</a>
</td>
<td>Торговля
</td>
<td>51
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/654.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/654/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/654/654_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/654_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/654_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/654_osm.7z">osm</a>
</td></tr>
<tr>
<td>655
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/655">Выданные разрешения на осуществление деятельности по перевозке пассажиров и багажа легковым такси</a>
</td>
<td>Транспорт
</td>
<td>35270
</td>
<td bgcolor="LightGreen">+6452
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/655.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/655/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/655/655_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/655_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/655_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/655_osm.7z">osm</a>
</td></tr>
<tr>
<td>658
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/658">Тарифы на проезд в городском пассажирском транспорте</a>
</td>
<td>Транспорт
</td>
<td>131
</td>
<td bgcolor="Salmon">-152
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/658.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/658/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/658/658_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/658_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/658_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/658_osm.7z">osm</a>
</td></tr>
<tr>
<td>671
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/671">Продажа билетов на пригородные поезда</a>
</td>
<td>Транспорт
</td>
<td>252372
</td>
<td bgcolor="LightGreen">+166874
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/671.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/671/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/671/671_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/671_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/671_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/671_osm.7z">osm</a>
</td></tr>
<tr>
<td>672
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/672">Реестр стационарных объектов наблюдения</a>
</td>
<td>Транспорт
</td>
<td>702
</td>
<td bgcolor="LightGreen">+101
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/672.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/672/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/672/672_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/672_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/672_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/672_osm.7z">osm</a>
</td></tr>
<tr>
<td>673
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/673">Точки продажи билетов для проезда на наземном городском пассажирском транспорте</a>
</td>
<td>Транспорт
</td>
<td>684
</td>
<td bgcolor="LightGreen">+41
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/673.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/673/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/673/673_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/673_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/673_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/673_osm.7z">osm</a>
</td></tr>
<tr>
<td>674
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/674">Реестр искусственных неровностей</a>
</td>
<td>Улично-дорожная сеть
</td>
<td>1389
</td>
<td bgcolor="Salmon">-2063
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/674.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/674/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/674/674_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/674_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/674_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/674_osm.7z">osm</a>
</td></tr>
<tr>
<td>744
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/744">Перечень приютов для бродячих животных (включая приюты префектур АО)</a>
</td>
<td>Жилищно-коммунальное хозяйство
</td>
<td>17
</td>
<td>0
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/744.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/744/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/744/744_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/744_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/744_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/744_osm.7z">osm</a>
</td></tr>
<tr>
<td>745
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/745">Пешеходные тоннели и фонтаны</a>
</td>
<td>Жилищно-коммунальное хозяйство
</td>
<td>413
</td>
<td>0
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/745.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/745/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/745/745_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/745_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/745_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/745_osm.7z">osm</a>
</td></tr>
<tr>
<td>746
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/746">Реестр образовательных учреждений. Дополнительное образование</a>
</td>
<td>Образование
</td>
<td>36535
</td>
<td>0
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/746.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/746/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/746/746_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/746_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/746_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/746_osm.7z">osm</a>
</td></tr>
<tr>
<td>747
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/747">Реестр образовательных учреждений. Общие сведения</a>
</td>
<td>Образование
</td>
<td>3492
</td>
<td>0
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/747.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/747/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/747/747_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/747_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/747_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/747_osm.7z">osm</a>
</td></tr>
<tr>
<td>749
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/749">Специализированные службы по вопросам похоронного дела</a>
</td>
<td>Социальная сфера
</td>
<td>21
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/749.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/749/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/749/749_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/749_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/749_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/749_osm.7z">osm</a>
</td></tr>
<tr>
<td>750
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/750">Список аккредитованных социальных магазинов</a>
</td>
<td>Торговля
</td>
<td>448
</td>
<td bgcolor="Salmon">-3
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/750.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/750/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/750/750_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/750_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/750_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/750_osm.7z">osm</a>
</td></tr>
<tr>
<td>751
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/751">Маршруты мобильных комплексов фиксации нарушений</a>
</td>
<td>Транспорт
</td>
<td>205
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/751.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/751/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/751/751_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/751_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/751_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/751_osm.7z">osm</a>
</td></tr>
<tr>
<td>752
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/752">Остановки НГПТ</a>
</td>
<td>Транспорт
</td>
<td>11837
</td>
<td bgcolor="Salmon">-98
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/752.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/752/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/752/752_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/752_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/752_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/752_osm.7z">osm</a>
</td></tr>
<tr>
<td>753
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/753">Список АЗС города Москвы, реализующих моторное топливо, соответствующее установленным экологическим требованиям</a>
</td>
<td>Экология
</td>
<td>83
</td>
<td bgcolor="LightGreen">+36
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/753.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/753/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/753/753_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/753_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/753_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/753_osm.7z">osm</a>
</td></tr>
<tr>
<td>754
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/754">Список АЗС города Москвы, реализующих моторное топливо, несоответствующее установленным экологическим требованиям</a>
</td>
<td>Экология
</td>
<td>19
</td>
<td bgcolor="LightGreen">+7
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/754.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/754/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/754/754_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/754_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/754_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/754_osm.7z">osm</a>
</td></tr>
<tr>
<td>758
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/758">Межрегиональные маршруты пассажирских перевозок</a>
</td>
<td>Транспорт
</td>
<td>660
</td>
<td>0
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/758.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/758/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/758/758_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/758_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/758_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/758_osm.7z">osm</a>
</td></tr>
<tr>
<td>759
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/759">Нарушения ПДД выявляемые с использованием автоматической системы фотовидеофиксации нарушений ПДД</a>
</td>
<td>Транспорт
</td>
<td>288
</td>
<td bgcolor="LightGreen">+203
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/759.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/759/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/759/759_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/759_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/759_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/759_osm.7z">osm</a>
</td></tr>
<tr>
<td>760
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/760">Согласованные маршруты пассажирских перевозок коммерческими перевозчиками</a>
</td>
<td>Транспорт
</td>
<td>608
</td>
<td>0
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/760.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/760/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/760/760_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/760_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/760_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/760_osm.7z">osm</a>
</td></tr>
<tr>
<td>761
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/761">Данные по проверкам Госинспекции по недвижимости с нарушениями за 2012 год</a>
</td>
<td>Имущество и земля города Москвы
</td>
<td>5043
</td>
<td bgcolor="LightGreen">+1
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/761.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/761/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/761/761_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/761_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/761_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/761_osm.7z">osm</a>
</td></tr>
<tr>
<td>781
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/781">Перечень выданных субсидий и льгот субъектам малого и среднего предпринимательства</a>
</td>
<td>Реестр справочной информации
</td>
<td>112337
</td>
<td bgcolor="LightGreen">+5685
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/781.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/781/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/781/781_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/781_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/781_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/781_osm.7z">osm</a>
</td></tr>
<tr>
<td>782
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/782">Итоги размещения госзаказа в сфере городской информатизации за 2012 год</a>
</td>
<td>Реестр справочной информации
</td>
<td>362
</td>
<td>0
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/782.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/782/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/782/782_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/782_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/782_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/782_osm.7z">osm</a>
</td></tr>
<tr>
<td>801
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/801">График отключения горячей воды</a>
</td>
<td>Жилищно-коммунальное хозяйство
</td>
<td>50506
</td>
<td>0
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/801.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/801/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/801/801_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/801_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/801_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/801_osm.7z">osm</a>
</td></tr>
<tr>
<td>821
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/821">Ремонтируемые объекты жилищного фонда</a>
</td>
<td>Имущество и земля города Москвы
</td>
<td>1050
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/821.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/821/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/821/821_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/821_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/821_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/821_osm.7z">osm</a>
</td></tr>
<tr>
<td>841
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/841">Таксофоны МГТС</a>
</td>
<td>Связь
</td>
<td>3033
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/841.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/841/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/841/841_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/841_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/841_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/841_osm.7z">osm</a>
</td></tr>
<tr>
<td>842
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/842">Стационарные общественные туалеты</a>
</td>
<td>Социальная сфера
</td>
<td>215
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/842.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/842/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/842/842_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/842_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/842_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/842_osm.7z">osm</a>
</td></tr>
<tr>
<td>861
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/861">Wi-Fi в парках</a>
</td>
<td>Связь
</td>
<td>165
</td>
<td bgcolor="LightGreen">+33
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/861.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/861/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/861/861_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/861_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/861_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/861_osm.7z">osm</a>
</td></tr>
<tr>
<td>883
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/883">Поля для гольфа</a>
</td>
<td>Физическая культура и спорт
</td>
<td>4
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/883.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/883/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/883/883_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/883_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/883_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/883_osm.7z">osm</a>
</td></tr>
<tr>
<td>884
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/884">Площадки для пляжных видов спорта</a>
</td>
<td>Физическая культура и спорт
</td>
<td>17
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/884.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/884/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/884/884_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/884_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/884_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/884_osm.7z">osm</a>
</td></tr>
<tr>
<td>885
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/885">Поля регбийные</a>
</td>
<td>Физическая культура и спорт
</td>
<td>5
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/885.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/885/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/885/885_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/885_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/885_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/885_osm.7z">osm</a>
</td></tr>
<tr>
<td>886
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/886">Поля футбольные</a>
</td>
<td>Физическая культура и спорт
</td>
<td>749
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/886.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/886/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/886/886_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/886_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/886_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/886_osm.7z">osm</a>
</td></tr>
<tr>
<td>887
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/887">Прокаты спортивного инвентаря (отдельностоящие)</a>
</td>
<td>Физическая культура и спорт
</td>
<td>22
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/887.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/887/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/887/887_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/887_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/887_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/887_osm.7z">osm</a>
</td></tr>
<tr>
<td>888
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/888">Стрелковые тиры</a>
</td>
<td>Физическая культура и спорт
</td>
<td>31
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/888.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/888/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/888/888_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/888_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/888_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/888_osm.7z">osm</a>
</td></tr>
<tr>
<td>889
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/889">Стрельбища</a>
</td>
<td>Физическая культура и спорт
</td>
<td>1
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/889.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/889/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/889/889_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/889_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/889_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/889_osm.7z">osm</a>
</td></tr>
<tr>
<td>890
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/890">Бассейны плавательные крытые</a>
</td>
<td>Физическая культура и спорт
</td>
<td>208
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/890.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/890/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/890/890_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/890_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/890_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/890_osm.7z">osm</a>
</td></tr>
<tr>
<td>891
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/891">Теннисные корты</a>
</td>
<td>Физическая культура и спорт
</td>
<td>79
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/891.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/891/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/891/891_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/891_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/891_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/891_osm.7z">osm</a>
</td></tr>
<tr>
<td>892
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/892">Поля для мини-гольфа</a>
</td>
<td>Физическая культура и спорт
</td>
<td>3
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/892.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/892/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/892/892_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/892_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/892_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/892_osm.7z">osm</a>
</td></tr>
<tr>
<td>893
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/893">Площадки спортивные универсальные</a>
</td>
<td>Физическая культура и спорт
</td>
<td>5090
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/893.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/893/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/893/893_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/893_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/893_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/893_osm.7z">osm</a>
</td></tr>
<tr>
<td>894
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/894">Бассейны плавательные открытые</a>
</td>
<td>Физическая культура и спорт
</td>
<td>5
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/894.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/894/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/894/894_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/894_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/894_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/894_osm.7z">osm</a>
</td></tr>
<tr>
<td>895
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/895">Площадки пейнтбольные</a>
</td>
<td>Физическая культура и спорт
</td>
<td>17
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/895.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/895/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/895/895_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/895_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/895_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/895_osm.7z">osm</a>
</td></tr>
<tr>
<td>896
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/896">Городки тренажерные (воркауты)</a>
</td>
<td>Физическая культура и спорт
</td>
<td>74
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/896.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/896/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/896/896_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/896_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/896_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/896_osm.7z">osm</a>
</td></tr>
<tr>
<td>897
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/897">Дорожки велосипедные</a>
</td>
<td>Физическая культура и спорт
</td>
<td>2
</td>
<td bgcolor="LightGreen">+1
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/897.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/897/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/897/897_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/897_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/897_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/897_osm.7z">osm</a>
</td></tr>
<tr>
<td>898
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/898">Городки тренажерные универсальные</a>
</td>
<td>Физическая культура и спорт
</td>
<td>742
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/898.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/898/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/898/898_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/898_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/898_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/898_osm.7z">osm</a>
</td></tr>
<tr>
<td>899
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/899">Дорожки беговые-прогулочные</a>
</td>
<td>Физическая культура и спорт
</td>
<td>156
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/899.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/899/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/899/899_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/899_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/899_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/899_osm.7z">osm</a>
</td></tr>
<tr>
<td>900
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/900">Скалодромы</a>
</td>
<td>Физическая культура и спорт
</td>
<td>15
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/900.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/900/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/900/900_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/900_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/900_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/900_osm.7z">osm</a>
</td></tr>
<tr>
<td>901
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/901">Гребные базы и каналы</a>
</td>
<td>Физическая культура и спорт
</td>
<td>1
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/901.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/901/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/901/901_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/901_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/901_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/901_osm.7z">osm</a>
</td></tr>
<tr>
<td>902
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/902">Поля конно-спортивные для конкура и выездки</a>
</td>
<td>Физическая культура и спорт
</td>
<td>6
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/902.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/902/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/902/902_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/902_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/902_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/902_osm.7z">osm</a>
</td></tr>
<tr>
<td>903
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/903">Автодромы спортивные</a>
</td>
<td>Физическая культура и спорт
</td>
<td>18
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/903.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/903/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/903/903_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/903_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/903_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/903_osm.7z">osm</a>
</td></tr>
<tr>
<td>904
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/904">Площадки детские игровые</a>
</td>
<td>Отдых
</td>
<td>669
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/904.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/904/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/904/904_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/904_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/904_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/904_osm.7z">osm</a>
</td></tr>
<tr>
<td>905
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/905">Детские развивающие центры</a>
</td>
<td>Образование
</td>
<td>5
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/905.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/905/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/905/905_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/905_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/905_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/905_osm.7z">osm</a>
</td></tr>
<tr>
<td>906
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/906">Летние эстрады, сцены</a>
</td>
<td>Отдых
</td>
<td>11
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/906.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/906/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/906/906_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/906_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/906_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/906_osm.7z">osm</a>
</td></tr>
<tr>
<td>907
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/907">Лодочные станции</a>
</td>
<td>Отдых
</td>
<td>5
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/907.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/907/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/907/907_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/907_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/907_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/907_osm.7z">osm</a>
</td></tr>
<tr>
<td>908
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/908">Роллердромы, скейтпарки</a>
</td>
<td>Отдых
</td>
<td>19
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/908.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/908/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/908/908_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/908_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/908_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/908_osm.7z">osm</a>
</td></tr>
<tr>
<td>909
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/909">Места для летнего купания</a>
</td>
<td>Отдых
</td>
<td>8
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/909.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/909/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/909/909_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/909_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/909_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/909_osm.7z">osm</a>
</td></tr>
<tr>
<td>910
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/910">Мини-зоопарки</a>
</td>
<td>Отдых
</td>
<td>6
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/910.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/910/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/910/910_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/910_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/910_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/910_osm.7z">osm</a>
</td></tr>
<tr>
<td>911
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/911">Городки веревочные</a>
</td>
<td>Отдых
</td>
<td>3
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/911.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/911/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/911/911_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/911_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/911_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/911_osm.7z">osm</a>
</td></tr>
<tr>
<td>912
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/912">Площадки для пикника</a>
</td>
<td>Отдых
</td>
<td>9
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/912.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/912/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/912/912_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/912_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/912_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/912_osm.7z">osm</a>
</td></tr>
<tr>
<td>913
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/913">Площадки для настольных игр</a>
</td>
<td>Отдых
</td>
<td>31
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/913.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/913/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/913/913_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/913_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/913_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/913_osm.7z">osm</a>
</td></tr>
<tr>
<td>914
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/914">Автодромы аттракционные</a>
</td>
<td>Отдых
</td>
<td>4
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/914.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/914/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/914/914_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/914_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/914_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/914_osm.7z">osm</a>
</td></tr>
<tr>
<td>915
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/915">Автодромы детские учебные</a>
</td>
<td>Образование
</td>
<td>34
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/915.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/915/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/915/915_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/915_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/915_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/915_osm.7z">osm</a>
</td></tr>
<tr>
<td>916
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/916">Велопарковки</a>
</td>
<td>Физическая культура и спорт
</td>
<td>97
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/916.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/916/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/916/916_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/916_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/916_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/916_osm.7z">osm</a>
</td></tr>
<tr>
<td>917
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/917">Площадки для городошного спорта</a>
</td>
<td>Физическая культура и спорт
</td>
<td>1
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/917.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/917/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/917/917_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/917_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/917_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/917_osm.7z">osm</a>
</td></tr>
<tr>
<td>918
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/918">Станции проката велосипедов</a>
</td>
<td>Физическая культура и спорт
</td>
<td>78
</td>
<td bgcolor="LightGreen">+48
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/918.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/918/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/918/918_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/918_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/918_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/918_osm.7z">osm</a>
</td></tr>
<tr>
<td>919
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/919">Зоны отдыха у воды</a>
</td>
<td>Отдых
</td>
<td>16
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/919.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/919/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/919/919_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/919_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/919_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/919_osm.7z">osm</a>
</td></tr>
<tr>
<td>920
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/920">Пешеходные зоны</a>
</td>
<td>Улично-дорожная сеть
</td>
<td>16
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/920.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/920/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/920/920_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/920_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/920_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/920_osm.7z">osm</a>
</td></tr>
<tr>
<td>921
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/921">Гарантированный перечень услуг по погребению</a>
</td>
<td>Справочная информация
</td>
<td>12
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/921.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/921/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/921/921_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/921_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/921_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/921_osm.7z">osm</a>
</td></tr>
<tr>
<td>941
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/941">Реестр контрольных мероприятий (по выявленным нарушениям)</a>
</td>
<td>Справочная информация
</td>
<td>3118
</td>
<td bgcolor="LightGreen">+891
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/941.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/941/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/941/941_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/941_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/941_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/941_osm.7z">osm</a>
</td></tr>
<tr>
<td>961
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/961">Избирательные участки города Москвы</a>
</td>
<td>Выборы
</td>
<td>3597
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/961.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/961/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/961/961_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/961_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/961_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/961_osm.7z">osm</a>
</td></tr>
<tr>
<td>981
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/981">Фонтаны</a>
</td>
<td>Жилищно-коммунальное хозяйство
</td>
<td>37
</td>
<td>0
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/981.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/981/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/981/981_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/981_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/981_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/981_osm.7z">osm</a>
</td></tr>
<tr>
<td>1001
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/1001">Данные о выполнении заданий по мобилизации доходов</a>
</td>
<td>Справочная информация
</td>
<td>89
</td>
<td bgcolor="Yellow">
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1001.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/1001/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/1001/1001_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1001_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1001_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1001_osm.7z">osm</a>
</td></tr>
<tr>
<td>1002
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/1002">Структура доходов бюджета города Москвы</a>
</td>
<td>Справочная информация
</td>
<td>25
</td>
<td bgcolor="Yellow">
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1002.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/1002/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/1002/1002_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1002_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1002_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1002_osm.7z">osm</a>
</td></tr>
<tr>
<td>1022
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/1022">Нежилые помещения, зарегистрированные в собственность г. Москвы</a>
</td>
<td>Земля и имущество
</td>
<td>58119
</td>
<td bgcolor="Yellow">
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1022.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/1022/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/1022/1022_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1022_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1022_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1022_osm.7z">osm</a>
</td></tr>
<tr>
<td>1025
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/1025">Структура доходов бюджета города Москвы</a>
</td>
<td>Справочная информация
</td>
<td>25
</td>
<td bgcolor="Yellow">
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1025.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/1025/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/1025/1025_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1025_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1025_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1025_osm.7z">osm</a>
</td></tr>
<tr>
<td>1026
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/1026">Данные о выполнение заданий по мобилизации доходов</a>
</td>
<td>Справочная информация
</td>
<td>89
</td>
<td bgcolor="Yellow">
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1026.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/1026/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/1026/1026_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1026_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1026_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1026_osm.7z">osm</a>
</td></tr>
<tr>
<td>1033
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/1033">Парки</a>
</td>
<td>Досуг и отдых
</td>
<td>98
</td>
<td bgcolor="Yellow">
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1033.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/1033/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/1033/1033_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1033_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1033_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1033_osm.7z">osm</a>
</td></tr>
<tr>
<td>1034
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/1034">Реестр учреждений, осуществляющих управленческие функции</a>
</td>
<td>Выборы
</td>
<td>7
</td>
<td bgcolor="Yellow">
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1034.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/1034/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/1034/1034_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1034_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1034_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1034_osm.7z">osm</a>
</td></tr>
<tr>
<td>1043
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/1043">Перечень пунктов выдачи технических средств реабилитации</a>
</td>
<td>Справочная информация
</td>
<td>81
</td>
<td bgcolor="Yellow">
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1043.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/1043/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/1043/1043_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1043_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1043_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1043_osm.7z">osm</a>
</td></tr>
<tr>
<td>1044
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/1044">Учреждения социальной помощи для бездомных граждан</a>
</td>
<td>Социальная среда
</td>
<td>8
</td>
<td bgcolor="Yellow">
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1044.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/1044/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/1044/1044_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1044_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1044_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1044_osm.7z">osm</a>
</td></tr>
<tr>
<td>1046
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/1046">Ответственные балансодержатели межрельсового покрытия участков трамвайных путей</a>
</td>
<td>Дороги и транспорт
</td>
<td>253
</td>
<td bgcolor="Yellow">
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1046.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/1046/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/1046/1046_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1046_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1046_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1046_osm.7z">osm</a>
</td></tr>
<tr>
<td>1051
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/1051">Эвакуаторные спецстоянки</a>
</td>
<td>Дороги и транспорт
</td>
<td>12
</td>
<td bgcolor="Yellow">
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1051.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/1051/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/1051/1051_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1051_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1051_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1051_osm.7z">osm</a>
</td></tr>
<tr>
<td>1096
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/1096">Зарегистрированное население по районам города Москвы</a>
</td>
<td>Социальная среда
</td>
<td>125
</td>
<td bgcolor="Yellow">
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1096.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/1096/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/1096/1096_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1096_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1096_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1096_osm.7z">osm</a>
</td></tr>
<tr>
<td>1097
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/1097">Информация о проведенных проверках юридических лиц и индивидуальных предпринимателей и принятых мерах за отчетный период</a>
</td>
<td>Справочная информация
</td>
<td>530
</td>
<td bgcolor="Yellow">
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1097.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/1097/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/1097/1097_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1097_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1097_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1097_osm.7z">osm</a>
</td></tr>
<tr>
<td>1098
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/1098">Справочник мест приема экзаменов на получение удостоверения на право управления самоходной техникой</a>
</td>
<td>Справочная информация
</td>
<td>5
</td>
<td bgcolor="Yellow">
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1098.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/1098/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/1098/1098_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1098_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1098_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1098_osm.7z">osm</a>
</td></tr>
<tr>
<td>1101
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/1101">Доля города Москвы в хозяйственных обществах</a>
</td>
<td>Земля и имущество
</td>
<td>340
</td>
<td bgcolor="Yellow">
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1101.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/1101/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/1101/1101_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1101_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1101_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1101_osm.7z">osm</a>
</td></tr>
<tr>
<td>1102
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/1102">Рейтинг топ-100 должников арендной платы по договорам аренды на нежилые помещения</a>
</td>
<td>Выборы
</td>
<td>100
</td>
<td bgcolor="Yellow">
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1102.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/1102/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/1102/1102_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1102_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1102_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1102_osm.7z">osm</a>
</td></tr>
<tr>
<td>1106
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/1106">Земельные участки, выставляемые на торги, в разрезе этапов прохождения торгов</a>
</td>
<td>Земля и имущество
</td>
<td>68
</td>
<td bgcolor="Yellow">
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1106.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/1106/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/1106/1106_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1106_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1106_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1106_osm.7z">osm</a>
</td></tr>
<tr>
<td>1108
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/1108">Итоги проведения торгов на право заключения договоров по аренде объектов недвижимости</a>
</td>
<td>Земля и имущество
</td>
<td>88
</td>
<td bgcolor="Yellow">
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1108.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/1108/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/1108/1108_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1108_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1108_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1108_osm.7z">osm</a>
</td></tr>
<tr>
<td>1110
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/1110">Итоги проведения торгов по продаже пакетов акций</a>
</td>
<td>Предпринимательство
</td>
<td>10
</td>
<td bgcolor="Yellow">
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1110.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/1110/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/1110/1110_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1110_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1110_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1110_osm.7z">osm</a>
</td></tr>
<tr>
<td>1112
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/1112">Пакеты акций в собственности города Москвы</a>
</td>
<td>Выборы
</td>
<td>263
</td>
<td bgcolor="Yellow">
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1112.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/1112/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/1112/1112_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1112_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1112_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1112_osm.7z">osm</a>
</td></tr>
<tr>
<td>1113
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/1113">Перечень объектов на право заключения договоров аренды объектов недвижимости</a>
</td>
<td>Земля и имущество
</td>
<td>62
</td>
<td bgcolor="Yellow">
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1113.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/1113/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/1113/1113_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1113_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1113_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1113_osm.7z">osm</a>
</td></tr>
<tr>
<td>1114
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/1114">Перечень объектов по продаже пакетов акций</a>
</td>
<td>Справочная информация
</td>
<td>42
</td>
<td bgcolor="Yellow">
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1114.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/1114/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/1114/1114_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1114_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1114_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1114_osm.7z">osm</a>
</td></tr>
<tr>
<td>1124
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/1124">Тарифы на коммунальные услуги для населения города Москвы на 2006 год</a>
</td>
<td>Жилищно-коммунальное хозяйство
</td>
<td>40
</td>
<td bgcolor="Yellow">
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1124.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/1124/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/1124/1124_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1124_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1124_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1124_osm.7z">osm</a>
</td></tr>
<tr>
<td>1125
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/1125">Тарифы на коммунальные услуги для населения города Москвы на 2007 год</a>
</td>
<td>Жилищно-коммунальное хозяйство
</td>
<td>39
</td>
<td bgcolor="Yellow">
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1125.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/1125/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/1125/1125_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1125_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1125_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1125_osm.7z">osm</a>
</td></tr>
<tr>
<td>1126
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/1126">Тарифы на коммунальные услуги для населения города Москвы на 2008 год</a>
</td>
<td>Жилищно-коммунальное хозяйство
</td>
<td>46
</td>
<td bgcolor="Yellow">
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1126.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/1126/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/1126/1126_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1126_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1126_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1126_osm.7z">osm</a>
</td></tr>
<tr>
<td>1127
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/1127">Тарифы на коммунальные услуги для населения города Москвы на 2009 год</a>
</td>
<td>Жилищно-коммунальное хозяйство
</td>
<td>49
</td>
<td bgcolor="Yellow">
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1127.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/1127/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/1127/1127_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1127_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1127_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1127_osm.7z">osm</a>
</td></tr>
<tr>
<td>1128
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/1128">Тарифы на коммунальные услуги для населения города Москвы на 2010 год</a>
</td>
<td>Жилищно-коммунальное хозяйство
</td>
<td>48
</td>
<td bgcolor="Yellow">
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1128.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/1128/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/1128/1128_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1128_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1128_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1128_osm.7z">osm</a>
</td></tr>
<tr>
<td>1129
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/1129">Тарифы на коммунальные услуги для населения города Москвы на 2011 год</a>
</td>
<td>Жилищно-коммунальное хозяйство
</td>
<td>52
</td>
<td bgcolor="Yellow">
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1129.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/1129/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/1129/1129_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1129_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1129_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1129_osm.7z">osm</a>
</td></tr>
<tr>
<td>1130
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/1130">Тарифы на коммунальные услуги для населения города Москвы на 2012 год</a>
</td>
<td>Жилищно-коммунальное хозяйство
</td>
<td>69
</td>
<td bgcolor="Yellow">
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1130.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/1130/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/1130/1130_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1130_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1130_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1130_osm.7z">osm</a>
</td></tr>
<tr>
<td>1131
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/1131">Тарифы на коммунальные услуги для населения города Москвы на 2013 год</a>
</td>
<td>Жилищно-коммунальное хозяйство
</td>
<td>373
</td>
<td bgcolor="Yellow">
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1131.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/1131/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/1131/1131_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1131_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1131_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1131_osm.7z">osm</a>
</td></tr>
<tr>
<td>1147
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/1147">Электронная нотная библиотека города Москвы</a>
</td>
<td>Культура
</td>
<td>300
</td>
<td bgcolor="Yellow">
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1147.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/1147/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/1147/1147_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1147_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1147_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1147_osm.7z">osm</a>
</td></tr>
<tr>
<td>1148
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/1148">Фильмофонд «Московское кино»</a>
</td>
<td>Культура
</td>
<td>2623
</td>
<td bgcolor="Yellow">
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1148.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/1148/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/1148/1148_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1148_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1148_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1148_osm.7z">osm</a>
</td></tr>
<tr>
<td>1181
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/1181">Образовательные учреждения</a>
</td>
<td>Культура
</td>
<td>200
</td>
<td bgcolor="Yellow">
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1181.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/1181/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/1181/1181_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1181_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1181_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1181_osm.7z">osm</a>
</td></tr>
<tr>
<td>1191
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/1191">Реестр проектов планировок</a>
</td>
<td>Территориальное деление
</td>
<td>321
</td>
<td bgcolor="Yellow">
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1191.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/1191/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/1191/1191_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1191_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1191_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1191_osm.7z">osm</a>
</td></tr>
<tr>
<td>1193
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/1193">Ветеринарные учреждения</a>
</td>
<td>Справочная информация
</td>
<td>21
</td>
<td bgcolor="Yellow">
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1193.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/1193/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/1193/1193_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1193_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1193_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1193_osm.7z">osm</a>
</td></tr>
<tr>
<td>1201
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/1201">Прогнозируемый общий объем доходов бюджета города Москвы на 2013 года и плановый период 2014 и 2015 годов в соответствии с законом о бюджете города Москвы от 21.11.2012 г. № 59</a>
</td>
<td>Справочная информация
</td>
<td>1
</td>
<td bgcolor="Yellow">
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1201.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/1201/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/1201/1201_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1201_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1201_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1201_osm.7z">osm</a>
</td></tr>
<tr>
<td>1202
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/1202">Расходы бюджета города Москвы по финансовому обеспечению государственных программ, подпрограмм города Москвы на 2013 года и плановый период 2014 и 2015 годов в соответствии с законом о бюджете города Москвы от 21.11.2012 г. № 59 </a>
</td>
<td>Справочная информация
</td>
<td>106
</td>
<td bgcolor="Yellow">
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1202.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/1202/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/1202/1202_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1202_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1202_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1202_osm.7z">osm</a>
</td></tr>
<tr>
<td>1203
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/1203">Источники финансирования дефицита бюджета города Москвы на 2013 года и плановый период 2014 и 2015 годов в соответствии с законом о бюджете города Москвы от 21.11.2012 г. № 59</a>
</td>
<td>Справочная информация
</td>
<td>18
</td>
<td bgcolor="Yellow">
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1203.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/1203/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/1203/1203_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1203_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1203_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1203_osm.7z">osm</a>
</td></tr>
<tr>
<td>1204
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/1204">Прогнозируемый общий объем доходов бюджета города Москвы на 2013 года и плановый период 2014 и 2015 годов в соответствии с законом о внесении изменений в закон о бюджете города Москвы от 02.10.2013 г. № 52</a>
</td>
<td>Справочная информация
</td>
<td>5
</td>
<td bgcolor="Yellow">
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1204.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/1204/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/1204/1204_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1204_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1204_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1204_osm.7z">osm</a>
</td></tr>
<tr>
<td>1205
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/1205">Ведомственная структура расходов бюджета города Москвы на 2013 года и плановый период 2014 и 2015 годов в соответствии с законом о внесении изменений в закон о бюджете города Москвы от 02.10.2013 г. № 52 </a>
</td>
<td>Справочная информация
</td>
<td>7566
</td>
<td bgcolor="Yellow">
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1205.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/1205/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/1205/1205_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1205_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1205_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1205_osm.7z">osm</a>
</td></tr>
<tr>
<td>1206
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/1206">Расходы бюджета города Москвы по финансовому обеспечению государственных программ, подпрограмм города Москвы на 2013 года и плановый период 2014 и 2015 годов в соответствии с законом о внесении изменений в закон о бюджете города Москвы от 02.10.2013 г. № 52 </a>
</td>
<td>Справочная информация
</td>
<td>107
</td>
<td bgcolor="Yellow">
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1206.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/1206/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/1206/1206_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1206_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1206_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1206_osm.7z">osm</a>
</td></tr>
<tr>
<td>1207
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/1207">Источники финансирования дефицита бюджета города Москвы на 2013 года и плановый период 2014 и 2015 годов в соответствии с законом о внесении изменений в закон о бюджете города Москвы от 02.10.2013 г. № 52 </a>
</td>
<td>Справочная информация
</td>
<td>18
</td>
<td bgcolor="Yellow">
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1207.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/1207/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/1207/1207_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1207_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1207_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1207_osm.7z">osm</a>
</td></tr>
<tr>
<td>1208
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/1208">Ведомственная структура расходов бюджета города Москвы на 2013 года и плановый период 2014 и 2015 годов в соответствии с законом о бюджете города Москвы от 21.11.2012 г. № 59</a>
</td>
<td>Справочная информация
</td>
<td>7200
</td>
<td bgcolor="Yellow">
</td>
<td>нет
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1208.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/1208/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/1208/1208_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1208_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1208_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1208_osm.7z">osm</a>
</td></tr>
<tr>
<td>1224
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/1224">Реестр камер городского видеонаблюдения</a>
</td>
<td>Справочная информация
</td>
<td>24862
</td>
<td bgcolor="Yellow">
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1224.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/1224/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/1224/1224_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1224_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1224_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1224_osm.7z">osm</a>
</td></tr>
<tr>
<td>1231
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/1231">Открытые ледовые катки</a>
</td>
<td>Физическая культура и спорт
</td>
<td>1463
</td>
<td bgcolor="Yellow">
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1231.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/1231/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/1231/1231_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1231_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1231_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1231_osm.7z">osm</a>
</td></tr>
<tr>
<td>1232
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/1232">Ледовые поля (крытые)</a>
</td>
<td>Физическая культура и спорт
</td>
<td>45
</td>
<td bgcolor="Yellow">
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1232.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/1232/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/1232/1232_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1232_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1232_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1232_osm.7z">osm</a>
</td></tr>
<tr>
<td>1233
</td>
<td><a rel="nofollow" class="external text" href="http://data.mos.ru/datasets/1233">Лыжные трассы города Москвы</a>
</td>
<td>Физическая культура и спорт
</td>
<td>214
</td>
<td bgcolor="Yellow">
</td>
<td>да
</td>
<td>да
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1233.7z">csv</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/data/1233/archive/">csv</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/data/1233/1233_changes.log">log</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/mos.ru/1233_norm.7z">csv_norm</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1233_shp.7z">shp</a><br><a rel="nofollow" class="external text" href="/data/mos.ru/1233_osm.7z">osm</a>
</td></tr></tbody></table>

## <a id="Известные_проблемы_нормализации"></a>Известные проблемы нормализации

1\. Закавыченные строки с "разделителем" слепятся, например ([исходник](/data/mos.ru/20130611/529.7z), результат [529.csv #64](/data/mos.ru/20130611/529_norm.7z)):

```
 ;"www.tretyakovgallery.ru;tretyakov.ru"; -> ;www.tretyakovgallery.rutretyakov.ru;
```

2\. Пока не обрабатываются значения вида (пример [821.csv](/data/mos.ru/20130611/821_norm.7z))

```
 55.735571:37.616719,55.735571:37.61672,55.735572:37.616719
```

## <a id="Использованные_скрипты_и_сопутствующие_файлы,_процесс_обновления"></a>Использованные скрипты и сопутствующие файлы, процесс обновления

Язык - Python. Все скрипты можно взять на [Github](https://github.com/simgislab/datamosru).

По шагам:

1\. batch_download.py - Загружаем данные в папку data. Скрипт использует [http://gis-lab.info/data/mos.ru/data/\_listings/\_general.csv](/data/mos.ru/data/_listings/_general.csv) как источник кодов для ссылок:

```
 env\Scripts\python batch_download.py
```

2\. Архивируем всё для истории

```
 for %i in (*.csv) do C:/tools/7-Zip/7z.exe a -t7z -m0=lzma -mx=9 -mfb=64 -md=32m -ms=on %~ni.7z %i
```

и выгружаем на FTP в качестве исходников.

3\. batch_field_sanitizer_read.py - Экстрагируем названия полей из CSV файлов

```
 env\Scripts\python batch_field_sanitizer_read.py data\ fields.csv yes yes
```

- fields.csv - все названия полей данных
- yes - обновлять существующий файл замен имен полей
- yes - использовать транслит для новых полей

4\. Вручную редактируем файл fields.csv добавляя замены\
5\. batch_field_sanitizer_write.py - Нормализуем поля CSV файлов с данными, используя fields.csv

```
 env\Scripts\python batch_field_sanitizer_write.py data\ data-norm fields.csv
```

6\. batch_process.py - подготовщик данных, конвертация, и т.п. Использует GDAL/OGR, использует wgs84.prj.

```
 python batch_process.py
```

- wgs84.prj - файл описания результирующей нормализованной системы координат

7\. batch_table.py - Формируем таблицу в вики-формате (для этой страницы), использует [http://gis-lab.info/data/mos.ru/data/\_listings/\_general.csv](/data/mos.ru/data/_listings/_general.csv)

```
 env\Scripts\python batch_table.py > table.wiki
```
