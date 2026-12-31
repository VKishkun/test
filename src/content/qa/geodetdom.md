---
title: 'Открытый слой геоданных по детским учреждениям (детским домам)'
ann: 'Описание слоя данных.'
created: 2013-04-30
authors:
  - name: 'Максим Дубинин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2'
forumThread: 12594
---

Эти геоданные появились в результате [коллективного проекта](/qa/geodetdom-coord/) на GIS-Lab.info.

Цель проекта: создать набор географически привязанных данных по детским учреждениям.

Зачем: созданный слой открытых данных будет общедоступен и сможет быть использован в различных картографических проектах связанных с проблемой. Мы надеемся эта работа поможет авторам таких проектов сэкономить время на создание геоинформации и потратить освободившееся на другие задачи.

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Участники проекта](#Участники_проекта)
- [2 Описание данных](#Описание_данных)
- [3 Лицензия на данные](#Лицензия_на_данные)
- [4 Обновление данных](#Обновление_данных)
- [5 Варианты использования](#Варианты_использования)
- [6 Результаты](#Результаты)
- [7 Программный код](#Программный_код)

## <a id="Участники_проекта"></a>Участники проекта

Геокодирование и исправление данных было выполнено следующими участниками проекта (в скобках количество обработанных регионов, участники приведены в порядке появления в [координационной таблице](/qa/geodetdom-coord/)):

[Максим Дубинин](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2) (30), [Denis Rykov](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=6901) (1), [yellow_sky](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=7776) (1), [Petruxin](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=11252) (10), [Георгий Потапов](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=6663) (3), [igg](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=6700) (6), [laechoppe](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=14218) (2), [nvt](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=14650) (4), [xen87](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=7814) (1), [Александр Мурый](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=8430) (5), [DruzhA](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=13547) (4), [Sadless74](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=8000) (2), [grozhentsov](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=12369) (1), Shurik (1), [Evgenia](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=7392) (1), [Pavel](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=8193) (1), [dab](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=12002) (1), [bim2010](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=7534) (1), [Hornbeam](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=11386) (2), [KolesovDmitry](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=6597) (1), [Филиппов Владислав](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=349) (1), [donmisha](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=10639) (1), [o7oxa](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=12730) (1).

## <a id="Описание_данных"></a>Описание данных

Исходные данные представляют собой структурированную базу данных по детским учреждениям (детдомам и т.п.) взятую с сайта Фонда помощи детям "ДетскиеДомики" (справочник [Детские учреждения](http://www.detskiedomiki.ru/guide/child/)). База прошла процедуру предварительного геокодирования по данным OpenStreetMap (геокодер [OpenStreetMap.ru](http://openstreetmap.ru), фронтенд [RU-Geocoder](/qa/rugeocoder/)), в результате которого, для 5080 объектов:

- геокодировано до дома: 1068
- геокодировано до улицы: 1447
- геокодировано до наспункта: 1971
- геокодировано до района: 498
- геокодировано до субъекта: 96

Далее все объекты были проверены вручную, после этого распределение точности привязки окончательных материалов составила:

- геокодировано до дома: 1528 (+460)
- геокодировано до улицы: 1605 (+158)
- геокодировано до наспункта: 1882(-89)
- геокодировано до района: 65 (-433)
- геокодировано до субъекта: 0 (-96)

## <a id="Лицензия_на_данные"></a>Лицензия на данные

Это открытый набор геоданных и он распространяется без каких-либо ограничений. При использовании данных, ссылайтесь на [Detskiedomiki.ru](http://www.detskiedomiki.ru) и, если вы используете геоданные, по возможности, на [GIS-Lab.info](/). Лицензия CC-BY.

Предлагаемое цитирование:

<pre> Геоданные по детским учреждениям © <a rel="nofollow" class="external text" href="http://www.detskiedomiki.ru">Detskiedomiki.ru</a>, <a rel="nofollow" class="external text" href="/">GIS-Lab.info</a>, участники <a rel="nofollow" class="external text" href="http://osm.org">OpenStreetMap</a>.
</pre>

## <a id="Обновление_данных"></a>Обновление данных

Данные будут обновляться по мере поступления сообщений об ошибках. Режим обновления пока не отработан. Если вы хотите внести свой вклад в уточнение данных, у вас есть следующие возможности:

1. Сообщить о необходимом исправлении по [электронной почте](/contacts/).
2. Сообщить о необходимом исправлении в [специальной теме форума](https://gis-lab.info/forum/viewtopic.php?t=12594).
3. Внести исправление в вики-таблицу конкретного региона. Ссылки на эти таблицы можно найти в таблице результатов. Мы отслеживаем изменения и увидим вашу правку. Если реакции на нее не последовало, вы можете также напомнить о ней в форуме.

Не забывайте указывать ID точки, если вы исправили координаты или создали новую точку - пожалуйста, указывайте новые координаты.

## <a id="Варианты_использования"></a>Варианты использования

Данные могут быть использованы различными способами. В качестве возможных примеров:

1. Найти ближайший к вам детский дом (пример [веб-карты](http://gis-lab.info:8001/geodetdom/default/domiki_map))
2. Разместить на своем сайте интерактивную карту детских домов
3. Создать веб или мобильное приложение для:
   - Публикации на карте детских потребностей (игрушки, книжки, одежда, лекарства, Дед Мороз на Новый Год и проч.)
   - Поиска детей потенциальными родителями-усыновителями и опекунами
   - Интерактивного обновления и наполнения базы данных по детским домам с целью создания единого и актуального набора
4. Проводить статистический анализ данных и делать выборки по различным параметрам (для всей РФ, отдельных субъектов и районов)

Если вы хотите предварить в жизнь один из предложенных вариантов или развивать свой с помощью этих данных, но у вас возникают те или иные трудности, [напишите нам](/contacts/), мы обязательно вместе что-нибудь придумаем.

## <a id="Результаты"></a>Результаты

Результаты проекта в нескольких форматах представлены в таблице ниже.

- Код - код региона, при нажатии переводит на таблицу комментариев для данного региона, где указана точность геокодирования и сопутствующая информация.
- ESRI Shape - формат для использования в ГИС системах, имеет ограничение на длину атрибутивных полей (максимально 255 символов)
- OSM XML - формат для использования в JOSM (редактор OpenStreetMap)
- CSV - табличный формат (для РФ целиком также приводится ODS, из которого генерируется этот CSV).

<table class="wikitable" border="1" width="100%">
<tbody><tr>
<th>Код
</th>
<th>Регион
</th>
<th>Количество объектов
</th>
<th>ESRI Shape
</th>
<th>OSM XML
</th>
<th>CSV
</th></tr>
<tr>
<td>РФ
</td>
<td>Россия целиком
</td>
<td>5080
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-RU_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-RU_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-RU_csv.zip">CSV</a>, <a rel="nofollow" class="external text" href="/data/detdom/RU-RU_ods.zip">ODS</a>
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
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Адыгея_Республика" title="Координационная страница проекта по созданию слоя детских учреждений">RU-AD</a>
</td>
<td>Адыгея Республика
</td>
<td>9
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-AD_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-AD_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-AD_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Алтай_Республика" title="Координационная страница проекта по созданию слоя детских учреждений">RU-AL</a>
</td>
<td>Алтай Республика
</td>
<td>10
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-AL_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-AL_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-AL_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Алтайский_край" title="Координационная страница проекта по созданию слоя детских учреждений">RU-ALT</a>
</td>
<td>Алтайский край
</td>
<td>93
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-ALT_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-ALT_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-ALT_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Амурская_область" title="Координационная страница проекта по созданию слоя детских учреждений">RU-AMU</a>
</td>
<td>Амурская область
</td>
<td>42
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-AMU_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-AMU_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-AMU_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Архангельская_область" title="Координационная страница проекта по созданию слоя детских учреждений">RU-ARK</a>
</td>
<td>Архангельская область
</td>
<td>94
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-ARK_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-ARK_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-ARK_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Астраханская_область" title="Координационная страница проекта по созданию слоя детских учреждений">RU-AST</a>
</td>
<td>Астраханская область
</td>
<td>38
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-AST_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-AST_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-AST_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Башкортостан_Республика" title="Координационная страница проекта по созданию слоя детских учреждений">RU-BA</a>
</td>
<td>Башкортостан Республика
</td>
<td>104
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-BA_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-BA_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-BA_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Белгородская_область" title="Координационная страница проекта по созданию слоя детских учреждений">RU-BEL</a>
</td>
<td>Белгородская область
</td>
<td>38
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-BEL_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-BEL_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-BEL_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Брянская_область" title="Координационная страница проекта по созданию слоя детских учреждений">RU-BRY</a>
</td>
<td>Брянская область
</td>
<td>51
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-BRY_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-BRY_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-BRY_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Бурятия_Республика" title="Координационная страница проекта по созданию слоя детских учреждений">RU-BU</a>
</td>
<td>Бурятия Республика
</td>
<td>52
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-BU_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-BU_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-BU_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Владимирская_область" title="Координационная страница проекта по созданию слоя детских учреждений">RU-VLA</a>
</td>
<td>Владимирская область
</td>
<td>78
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-VLA_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-VLA_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-VLA_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Волгоградская_область" title="Координационная страница проекта по созданию слоя детских учреждений">RU-VGG</a>
</td>
<td>Волгоградская область
</td>
<td>87
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-VGG_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-VGG_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-VGG_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Вологодская_область" title="Координационная страница проекта по созданию слоя детских учреждений">RU-VLG</a>
</td>
<td>Вологодская область
</td>
<td>81
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-VLG_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-VLG_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-VLG_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Воронежская_область" title="Координационная страница проекта по созданию слоя детских учреждений">RU-VOR</a>
</td>
<td>Воронежская область
</td>
<td>68
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-VOR_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-VOR_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-VOR_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Дагестан_Республика" title="Координационная страница проекта по созданию слоя детских учреждений">RU-DA</a>
</td>
<td>Дагестан Республика
</td>
<td>34
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-DA_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-DA_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-DA_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Еврейская_автономная_область" title="Координационная страница проекта по созданию слоя детских учреждений">RU-YEV</a>
</td>
<td>Еврейская автономная область
</td>
<td>6
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-YEV_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-YEV_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-YEV_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Забайкальский_край" title="Координационная страница проекта по созданию слоя детских учреждений">RU-ZAB</a>
</td>
<td>Забайкальский край
</td>
<td>36
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-ZAB_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-ZAB_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-ZAB_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Ивановская_область" title="Координационная страница проекта по созданию слоя детских учреждений">RU-IVA</a>
</td>
<td>Ивановская область
</td>
<td>57
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-IVA_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-IVA_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-IVA_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Ингушетия_Республика" title="Координационная страница проекта по созданию слоя детских учреждений">RU-IN</a>
</td>
<td>Ингушетия Республика
</td>
<td>8
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-IN_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-IN_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-IN_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Иркутская_область" title="Координационная страница проекта по созданию слоя детских учреждений">RU-IRK</a>
</td>
<td>Иркутская область
</td>
<td>125
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-IRK_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-IRK_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-IRK_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Кабардино-Балкария_Республика" title="Координационная страница проекта по созданию слоя детских учреждений">RU-KB</a>
</td>
<td>Кабардино-Балкария Республика
</td>
<td>20
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KB_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KB_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KB_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Калининградская_область" title="Координационная страница проекта по созданию слоя детских учреждений">RU-KGD</a>
</td>
<td>Калининградская область
</td>
<td>59
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KGD_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KGD_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KGD_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Калмыкия_Республика" title="Координационная страница проекта по созданию слоя детских учреждений">RU-KL</a>
</td>
<td>Калмыкия Республика
</td>
<td>14
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KL_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KL_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KL_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Калужская_область" title="Координационная страница проекта по созданию слоя детских учреждений">RU-KLU</a>
</td>
<td>Калужская область
</td>
<td>68
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KLU_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KLU_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KLU_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Камчатский_край" title="Координационная страница проекта по созданию слоя детских учреждений">RU-KAM</a>
</td>
<td>Камчатский край
</td>
<td>23
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KAM_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KAM_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KAM_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Карачаево-Черкессия_Республика" title="Координационная страница проекта по созданию слоя детских учреждений">RU-KC</a>
</td>
<td>Карачаево-Черкессия Республика
</td>
<td>8
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KC_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KC_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KC_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Карелия_Республика" title="Координационная страница проекта по созданию слоя детских учреждений">RU-KR</a>
</td>
<td>Карелия Республика
</td>
<td>50
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KR_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KR_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KR_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Кемеровская_область" title="Координационная страница проекта по созданию слоя детских учреждений">RU-KEM</a>
</td>
<td>Кемеровская область
</td>
<td>177
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KEM_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KEM_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KEM_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Кировская_область" title="Координационная страница проекта по созданию слоя детских учреждений">RU-KIR</a>
</td>
<td>Кировская область
</td>
<td>63
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KIR_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KIR_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KIR_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Коми_Республика" title="Координационная страница проекта по созданию слоя детских учреждений">RU-KO</a>
</td>
<td>Коми Республика
</td>
<td>69
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KO_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KO_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KO_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Костромская_область" title="Координационная страница проекта по созданию слоя детских учреждений">RU-KOS</a>
</td>
<td>Костромская область
</td>
<td>32
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KOS_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KOS_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KOS_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Краснодарский_край" title="Координационная страница проекта по созданию слоя детских учреждений">RU-KDA</a>
</td>
<td>Краснодарский край
</td>
<td>123
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KDA_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KDA_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KDA_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Красноярский_край" title="Координационная страница проекта по созданию слоя детских учреждений">RU-KYA</a>
</td>
<td>Красноярский край
</td>
<td>161
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KYA_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KYA_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KYA_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Курганская_область" title="Координационная страница проекта по созданию слоя детских учреждений">RU-KGN</a>
</td>
<td>Курганская область
</td>
<td>43
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KGN_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KGN_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KGN_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Курская_область" title="Координационная страница проекта по созданию слоя детских учреждений">RU-KRS</a>
</td>
<td>Курская область
</td>
<td>28
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KRS_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KRS_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KRS_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Ленинградская_область" title="Координационная страница проекта по созданию слоя детских учреждений">RU-LEN</a>
</td>
<td>Ленинградская область
</td>
<td>89
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-LEN_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-LEN_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-LEN_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Липецкая_область" title="Координационная страница проекта по созданию слоя детских учреждений">RU-LIP</a>
</td>
<td>Липецкая область
</td>
<td>15
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-LIP_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-LIP_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-LIP_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Магаданская_область" title="Координационная страница проекта по созданию слоя детских учреждений">RU-MAG</a>
</td>
<td>Магаданская область
</td>
<td>14
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-MAG_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-MAG_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-MAG_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Марий_Эл_Республика" title="Координационная страница проекта по созданию слоя детских учреждений">RU-ME</a>
</td>
<td>Марий Эл Республика
</td>
<td>26
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-ME_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-ME_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-ME_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Мордовия_Республика" title="Координационная страница проекта по созданию слоя детских учреждений">RU-MO</a>
</td>
<td>Мордовия Республика
</td>
<td>25
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-MO_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-MO_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-MO_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Москва" title="Координационная страница проекта по созданию слоя детских учреждений">RU-MOW</a>
</td>
<td>Москва
</td>
<td>136
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-MOW_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-MOW_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-MOW_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Московская_область" title="Координационная страница проекта по созданию слоя детских учреждений">RU-MOS</a>
</td>
<td>Московская область
</td>
<td>232
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-MOS_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-MOS_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-MOS_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Мурманская_область" title="Координационная страница проекта по созданию слоя детских учреждений">RU-MUR</a>
</td>
<td>Мурманская область
</td>
<td>56
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-MUR_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-MUR_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-MUR_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Нижегородская_область" title="Координационная страница проекта по созданию слоя детских учреждений">RU-NIZ</a>
</td>
<td>Нижегородская область
</td>
<td>129
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-NIZ_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-NIZ_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-NIZ_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Новгородская_область" title="Координационная страница проекта по созданию слоя детских учреждений">RU-NGR</a>
</td>
<td>Новгородская область
</td>
<td>50
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-NGR_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-NGR_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-NGR_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Новосибирская_область" title="Координационная страница проекта по созданию слоя детских учреждений">RU-NVS</a>
</td>
<td>Новосибирская область
</td>
<td>87
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-NVS_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-NVS_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-NVS_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Омская_область" title="Координационная страница проекта по созданию слоя детских учреждений">RU-OMS</a>
</td>
<td>Омская область
</td>
<td>74
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-OMS_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-OMS_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-OMS_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Оренбургская_область" title="Координационная страница проекта по созданию слоя детских учреждений">RU-ORE</a>
</td>
<td>Оренбургская область
</td>
<td>73
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-ORE_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-ORE_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-ORE_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Орловская_область" title="Координационная страница проекта по созданию слоя детских учреждений">RU-ORL</a>
</td>
<td>Орловская область
</td>
<td>41
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-ORL_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-ORL_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-ORL_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Пензенская_область" title="Координационная страница проекта по созданию слоя детских учреждений">RU-PNZ</a>
</td>
<td>Пензенская область
</td>
<td>36
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-PNZ_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-PNZ_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-PNZ_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Пермский_край" title="Координационная страница проекта по созданию слоя детских учреждений">RU-PER</a>
</td>
<td>Пермский край
</td>
<td>166
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-PER_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-PER_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-PER_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Приморский_край" title="Координационная страница проекта по созданию слоя детских учреждений">RU-PRI</a>
</td>
<td>Приморский край
</td>
<td>87
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-PRI_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-PRI_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-PRI_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Псковская_область" title="Координационная страница проекта по созданию слоя детских учреждений">RU-PSK</a>
</td>
<td>Псковская область
</td>
<td>50
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-PSK_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-PSK_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-PSK_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Ростовская_область" title="Координационная страница проекта по созданию слоя детских учреждений">RU-ROS</a>
</td>
<td>Ростовская область
</td>
<td>129
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-ROS_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-ROS_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-ROS_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Рязанская_область" title="Координационная страница проекта по созданию слоя детских учреждений">RU-RYA</a>
</td>
<td>Рязанская область
</td>
<td>36
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-RYA_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-RYA_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-RYA_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Самарская_область" title="Координационная страница проекта по созданию слоя детских учреждений">RU-SAM</a>
</td>
<td>Самарская область
</td>
<td>65
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-SAM_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-SAM_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-SAM_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Санкт-Петербург" title="Координационная страница проекта по созданию слоя детских учреждений">RU-SPE</a>
</td>
<td>Санкт-Петербург
</td>
<td>95
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-SPE_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-SPE_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-SPE_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Саратовская_область" title="Координационная страница проекта по созданию слоя детских учреждений">RU-SAR</a>
</td>
<td>Саратовская область
</td>
<td>73
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-SAR_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-SAR_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-SAR_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Саха-Якутия_Республика" title="Координационная страница проекта по созданию слоя детских учреждений">RU-SA</a>
</td>
<td>Саха-Якутия Республика
</td>
<td>38
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-SA_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-SA_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-SA_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Сахалинская_область" title="Координационная страница проекта по созданию слоя детских учреждений">RU-SAK</a>
</td>
<td>Сахалинская область
</td>
<td>30
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-SAK_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-SAK_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-SAK_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Свердловская_область" title="Координационная страница проекта по созданию слоя детских учреждений">RU-SVE</a>
</td>
<td>Свердловская область
</td>
<td>191
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-SVE_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-SVE_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-SVE_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Северная_Осетия-Алания_Республика" title="Координационная страница проекта по созданию слоя детских учреждений">RU-SE</a>
</td>
<td>Северная Осетия-Алания Республика
</td>
<td>11
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-SE_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-SE_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-SE_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Смоленская_область" title="Координационная страница проекта по созданию слоя детских учреждений">RU-SMO</a>
</td>
<td>Смоленская область
</td>
<td>37
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-SMO_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-SMO_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-SMO_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Ставропольский_край" title="Координационная страница проекта по созданию слоя детских учреждений">RU-STA</a>
</td>
<td>Ставропольский край
</td>
<td>61
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-STA_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-STA_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-STA_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Тамбовская_область" title="Координационная страница проекта по созданию слоя детских учреждений">RU-TAM</a>
</td>
<td>Тамбовская область
</td>
<td>46
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-TAM_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-TAM_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-TAM_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Татарстан_Республика" title="Координационная страница проекта по созданию слоя детских учреждений">RU-TA</a>
</td>
<td>Татарстан Республика
</td>
<td>75
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-TA_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-TA_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-TA_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Тверская_область" title="Координационная страница проекта по созданию слоя детских учреждений">RU-TVE</a>
</td>
<td>Тверская область
</td>
<td>71
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-TVE_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-TVE_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-TVE_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Томская_область" title="Координационная страница проекта по созданию слоя детских учреждений">RU-TOM</a>
</td>
<td>Томская область
</td>
<td>45
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-TOM_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-TOM_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-TOM_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Тульская_область" title="Координационная страница проекта по созданию слоя детских учреждений">RU-TUL</a>
</td>
<td>Тульская область
</td>
<td>62
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-TUL_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-TUL_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-TUL_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Тыва_(Тува)_Республика" title="Координационная страница проекта по созданию слоя детских учреждений">RU-TY</a>
</td>
<td>Тыва (Тува) Республика
</td>
<td>20
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-TY_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-TY_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-TY_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Тюменская_область" title="Координационная страница проекта по созданию слоя детских учреждений">RU-TYU</a>
</td>
<td>Тюменская область
</td>
<td>93
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-TYU_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-TYU_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-TYU_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Удмуртия_Республика" title="Координационная страница проекта по созданию слоя детских учреждений">RU-UD</a>
</td>
<td>Удмуртия Республика
</td>
<td>61
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-UD_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-UD_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-UD_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Ульяновская_область" title="Координационная страница проекта по созданию слоя детских учреждений">RU-ULY</a>
</td>
<td>Ульяновская область
</td>
<td>43
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-ULY_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-ULY_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-ULY_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Хабаровский_край" title="Координационная страница проекта по созданию слоя детских учреждений">RU-KHA</a>
</td>
<td>Хабаровский край
</td>
<td>80
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KHA_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KHA_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KHA_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Хакасия_Республика" title="Координационная страница проекта по созданию слоя детских учреждений">RU-KK</a>
</td>
<td>Хакасия Республика
</td>
<td>37
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KK_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KK_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-KK_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Челябинская_область" title="Координационная страница проекта по созданию слоя детских учреждений">RU-CHE</a>
</td>
<td>Челябинская область
</td>
<td>105
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-CHE_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-CHE_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-CHE_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Чечня_Республика" title="Координационная страница проекта по созданию слоя детских учреждений">RU-CE</a>
</td>
<td>Чечня Республика
</td>
<td>10
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-CE_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-CE_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-CE_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Чувашия_Республика" title="Координационная страница проекта по созданию слоя детских учреждений">RU-CU</a>
</td>
<td>Чувашия Республика
</td>
<td>37
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-CU_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-CU_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-CU_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Чукотский_авт._округ" title="Координационная страница проекта по созданию слоя детских учреждений">RU-CHU</a>
</td>
<td>Чукотский авт. округ
</td>
<td>14
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-CHU_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-CHU_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-CHU_csv.zip">скачать</a>
</td></tr>
<tr>
<td><a href="/qa/geodetdom-coord/#Ярославская_область" title="Координационная страница проекта по созданию слоя детских учреждений">RU-YAR</a>
</td>
<td>Ярославская область
</td>
<td>80
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-YAR_shp.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-YAR_osm.zip">скачать</a>
</td>
<td><a rel="nofollow" class="external text" href="/data/detdom/RU-YAR_csv.zip">скачать</a>
</td></tr></tbody></table>

## <a id="Программный_код"></a>Программный код

В рамках проекта был разработан ряд скриптов для импорта, экспорта данных, подготовки таблиц и т.д. Все они доступны на [Github](https://github.com/simgislab/detdom).
