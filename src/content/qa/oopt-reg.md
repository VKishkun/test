---
title: 'Создание открытого слоя геоданных по ООПТ регионального значения'
created: 2016-12-05
authors:
  - name: 'Игорь Лебедь'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=9386'
forumThread: 22542
---

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Цели и задачи проекта](#Цели_и_задачи_проекта)
- [2 Лицензия](#Лицензия)
- [3 Участники](#Участники)
- [4 Описание данных](#Описание_данных)
- [5 Цитирование](#Цитирование)
- [6 Источники данных об ООПТ регионального и местного значения](#Источники_данных_об_ООПТ_регионального_и_местного_значения)
- [7 Результаты:](#Результаты:)
  - [7.1 Формат: geopackage](#Формат:_geopackage)
  - [7.2 Кодировка UTF-8](#Кодировка_UTF-8)
  - [7.3 Проекция EPSG=4326](#Проекция_EPSG=4326)
  - [7.4 Слой геоданных:](#Слой_геоданных:)
- [8 Координационная таблица](#Координационная_таблица)

## <a id="Цели_и_задачи_проекта"></a>Цели и задачи проекта

Эти геоданные появились в результате коллективного проекта на GIS-Lab.info.

**Цель проекта**: создать и опубликовать сводный набор открытых геоданных по особо охраняемым природным территориям (ООПТ) регионального и местного значения на основе информации из официальных источников (прежде всего - региональных и муниципальных нормативно-правовых актов об ООПТ), доступный для просмотра и работы с ним в настольных ГИС-приложениях, например, в QGIS.

**Зачем**: созданный слой открытых данных будет общедоступен, и сможет быть использован в различных картографических проектах, связанных с охраной природы и вопросами ООПТ. Мы полагаем, что эта работа поможет как авторам природоохранных проектов, так и государственным и прочим организациям, в том числе, научным, скоординировать свои действия и не путаться при работе с геоданными по региональным ООПТ.

## <a id="Лицензия"></a>Лицензия

Данные распространяются под лицензией [CC-BY](https://creativecommons.org/licenses/by/3.0/deed.ru).

Основные мотивы:

1\) данные являются общественным достоянием;

2\) данные должны нести ссылку на источник (правоустанавливающий документ);

3\) поощряется изменение (читай: уточнение со ссылкой на более точные или обновлённые данные) и расширение набора данных;

4\) на странице проекта должна сохраняться предыдущая версия набора данных;

5\) данные распространяются свободно;

6\) свободное распространение данных не может быть ограничено;

7\) производные работы должны нести ссылку на исходный набор данных.

## <a id="Участники"></a>Участники

[Рябцев](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=16624), [Ostran2004](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=11713), [Александр Деловеров](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=9242), [Kandey](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=12511), [Дмитрий Сарычев](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=18491), [Константин Силкин](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=12627), [Пётр Пустота](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=18478), [Игорь Лебедь](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=9386), [Дубинин М.Ю.](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2), [aaleksey](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=8174), [Алексей Медведев](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=17928), Поспелов И.Н., Киселев Р.В., Яницкая Т.О., Бочектуев С.Ц., Цыбикова Е.Б.

Надеемся, список будет пополняться!

## <a id="Описание_данных"></a>Описание данных

Исходные данные представляют собой структурированную базу данных в виде **geopackage** (прочие форматы будут обсуждаться после, возможно, PostGIS) по региональным ООПТ, обязательно содержащие ссылки на нормативно-правовые акты региональных и федеральных властей, в которых опубликованы утвержденные этими органами координаты региональных ООПТ. Предлагается вносить все региональные и местные ООПТ, как действующие, так и имеющие статус "упразднённых" или "перспективных", при этом статус прописывать в соответствующее атрибутивное поле.

Два уровня данных:

1\) ссылки нет (или текстовое описание типа "по границе лесного квартала до ручья у канавы вдоль тропинки...") - данные не утверждены, так как нет официально опубликованных границ лесных кварталов

2\) ссылка на PDF, опубликованного НПА - такие данные считаются законченными в рамках проекта, (или если есть текстовое описание типа "по границе лесного квартала до ручья у канавы вдоль тропинки...", а также документы, где утверждена граница лесного квартала, канавы, тропинки и проч., тогда в виде дополнительной ссылки на эти документы) как вариант пока можно считать утверждёнными РООПТ, поставленные на кадастровый учёт, тогда здесь кроме ссылки нужно писать кадастровый номер или ссылку на кадастровую выписку или КПТ (как появятся примеры, появится наверно и отдельное поле).

Вопросы публикации, API, WMS, интеграции с другими ресурсами важны, но не являются первоочередными. Данные будут представлены в виде общего слоя геоданных по России, в перспективе — выборки по уровню данных и по регионам. Планируется размещение слоя в базе данных с публикацией веб-сервиса (при сохранении доступности для свободного скачивания основного набора данных) для добавления информации о самом ООПТ (текст, фото, список видов).

## <a id="Цитирование"></a>Цитирование

В связи с [реорганизацией](http://www.consultant.ru/cons/rtfcache/EXP655703_0_20170424_171401_54457.rtf) некоторых ООПТ из федеральных в региональные частично использованы материалы [проекта открытых данных по границам ООПТ федерального подчинения](/qa/oopt/).

## <a id="Источники_данных_об_ООПТ_регионального_и_местного_значения"></a>Источники данных об ООПТ регионального и местного значения

[Данные ГКО](https://docs.google.com/spreadsheets/d/1PWYaRcC_4Bis75HSvGYhruCSEMueUHUERdQhxa3qEUg/edit?usp=sharing)

[ФГИС терпланирования](http://fgis.economy.gov.ru/fgis/Strategis.FGISTestPageFGIS.aspx)

[Карты ВСЕГЕИ: Актуализированные ГИС-пакеты оперативной геологической информации (ГИС-Атлас "Недра России"), в том числе карты РООПТ в формате pdf](http://atlaspacket.vsegei.ru/#ee33ab9b021a457231)

[НПА об образовании ООПТ](https://yadi.sk/d/U_xosIHB7qeE7g)

<table class="wikitable sortable">
<tbody><tr>
<th>№
</th>
<th>Субъект
</th>
<th>Дата актуализации информации перечня
</th>
<th>Основной источник
</th>
<th>Дата проверки
</th></tr>
<tr>
<td>01
</td>
<td>Республика Адыгея
</td>
<td>20171206
</td>
<td><a rel="nofollow" class="external text" href="http://www.adygheya.ru/ministers/departments/upravlenie-po-okhrane-okruzhayushchey-sredy-i-prirodnym-resursam/informatsi/kadast/">1</a>
</td>
<td>20191221
</td></tr>
<tr>
<td>02
</td>
<td>Республика Башкортостан
</td>
<td>20140319
</td>
<td><a rel="nofollow" class="external text" href="https://ecology.bashkortostan.ru/documents/active/21405/">1</a>
</td>
<td>20191221
</td></tr>
<tr>
<td>03
</td>
<td>Республика Бурятия
</td>
<td>20180101
</td>
<td><a rel="nofollow" class="external text" href="http://old.egov-buryatia.ru/index.php?id=490">1</a>
<p><a rel="nofollow" class="external text" href="https://egov-buryatia.ru/upload/iblock/981/981e8b71e8be4b9ba71a651b8baf761d.pdf">2</a>
</p>
</td>
<td>20191221
</td></tr>
<tr>
<td>04
</td>
<td>Республика Алтай
</td>
<td>20220101
</td>
<td><a rel="nofollow" class="external text" href="https://old.mpr-ra.ru/docs/123/PerechenOOPT2021.pdf">pdf</a>
</td>
<td>20240602
</td></tr>
<tr>
<td>05
</td>
<td>Республика Дагестан
</td>
<td>20190101
</td>
<td><a rel="nofollow" class="external text" href="http://mprdag.ru/osobo-okhranyaemye-prirodnye-territorii-oopt">1</a> <a rel="nofollow" class="external text" href="http://mprdag.ru/otdel-osobo-okhranyaemykh-prirodnykh-territoriy-">2</a>
</td>
<td>20201025
</td></tr>
<tr>
<td>06
</td>
<td>Республика Ингушетия
</td>
<td>
</td>
<td><a rel="nofollow" class="external free" href="https://www.minprirodyri.ru/">https://www.minprirodyri.ru/</a>
</td>
<td>20201025
</td></tr>
<tr>
<td>07
</td>
<td>Кабардино-Балкарская Республика
</td>
<td>
</td>
<td><a rel="nofollow" class="external text" href="http://pravitelstvo.kbr.ru/oigv/minprirod/oopt/gku_direktsiya_osobo_okhranyaemykh_prirodnykh_territoriy.php">1</a>
<p><a rel="nofollow" class="external text" href="https://pravitelstvo.kbr.ru/oigv/minprirod/deyatelnost/v_oblasti_osobo_okhranyaemykh_prirodnykh_territoriy.php">2</a>
</p>
</td>
<td>20201025
</td></tr>
<tr>
<td>08
</td>
<td>Республика Калмыкия
</td>
<td>20180101
</td>
<td><a rel="nofollow" class="external text" href="http://www.kalmpriroda.ru/upravlenie/osobo-okhranyaemye-prirodnye-territorii-oopt-respubliki-kalmykiya/">1</a>
</td>
<td>20191221
</td></tr>
<tr>
<td>09
</td>
<td>Карачаево-Черкесская Республика
</td>
<td>20180101
</td>
<td><a rel="nofollow" class="external text" href="http://www.donlib-online.dspl.ru/Data/%D0%A0%D0%B5%D1%81%D1%83%D1%80%D1%81%D1%8B/%D0%AD%D0%BB%D0%B5%D0%BA%D1%82%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B5%20%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5%20%D0%B8%D0%B7%D0%B4%D0%B0%D0%BD%D0%B8%D1%8F/2009/%D0%9A%D0%B0%D0%B1%D0%B0%D1%80%D0%B4%D0%B8%D0%BD%D0%BE-%D0%91%D0%B0%D0%BB%D0%BA%D0%B0%D1%80%20%D0%A7%D0%B5%D1%80%D0%BA%D0%B5%D1%81%20%D0%9E%D1%81%D0%B5%D1%82%D0%B8%D1%8F%20%D0%A1%D0%BF%D0%B8%D1%81%D0%BE%D0%BA.pdf">1</a>
<p><a rel="nofollow" class="external text" href="http://www.okrsredkchr.ru/index/tekushhaja_dejatelnost/0-4">2</a>
<a rel="nofollow" class="external text" href="http://www.okrsredkchr.ru/js/reestr_oopt_kchr_na_01.11.2018_g..xls">3</a>
</p>
</td>
<td>20191221
</td></tr>
<tr>
<td>10
</td>
<td>Республика Карелия
</td>
<td>20180101
</td>
<td><a rel="nofollow" class="external text" href="https://oopt-rk.ru/oopt-aari-ru/">1</a>
<p><a rel="nofollow" class="external text" href="https://oopt-rk.ru/assets/page-files/1/31/PERECHEN-OOPT-2018-dlya-opublikovaniya.doc">2</a>
<a rel="nofollow" class="external text" href="http://www.gov.karelia.ru/Power/Committee/Forest/Docum/pr140117.pdf">3</a>
</p>
</td>
<td>20191222
</td></tr>
<tr>
<td>11
</td>
<td>Республика Коми
</td>
<td>20200326
</td>
<td><a rel="nofollow" class="external free" href="http://mpr.rkomi.ru/page/4669/">http://mpr.rkomi.ru/page/4669/</a>
</td>
<td>20200421
</td></tr>
<tr>
<td>12
</td>
<td>Марий Эл
</td>
<td>20200115
</td>
<td><a rel="nofollow" class="external text" href="http://mari-el.gov.ru/minles/Pages/%D0%9E%D1%81%D0%BE%D0%B1%D0%BE-%D0%BE%D1%85%D1%80%D0%B0%D0%BD%D1%8F%D0%B5%D0%BC%D1%8B%D0%B5-%D0%BF%D1%80%D0%B8%D1%80%D0%BE%D0%B4%D0%BD%D1%8B%D0%B5-%D1%82%D0%B5%D1%80%D1%80%D0%B8%D1%82%D0%BE%D1%80%D0%B8%D0%B8.aspx">1</a>
</td>
<td>20200421
</td></tr>
<tr>
<td>13
</td>
<td>Республика Мордовия
</td>
<td>20090928
</td>
<td><a rel="nofollow" class="external text" href="https://e-mordovia.ru/upload/iblock/141/%D0%9F%D0%BE%D1%81%D1%82%D0%B0%D0%BD%D0%BE%D0%B2%D0%BB%D0%B5%D0%BD%D0%B8%D0%B5%20%D0%9F%D1%80%D0%B0%D0%B2%D0%B8%D1%82%D0%B5%D0%BB%D1%8C%D1%81%D1%82%D0%B2%D0%B0%20%D0%A0%D0%B5%D1%81%D0%BF%D1%83%D0%B1%D0%BB%D0%B8%D0%BA%D0%B8%20%D0%9C%D0%BE%D1%80%D0%B4%D0%BE%D0%B2%D0%B8%D1%8F%20%D0%BE%D1%82%2028%20%D1%81%D0%B5%D0%BD%D1%82%D1%8F%D0%B1%D1%8F%202009%20%D0%B3.%20%E2%84%96%20406.doc">1</a>
<p><a rel="nofollow" class="external text" href="http://geo13.ru/reestr/categorylist/13">2</a>
</p>
</td>
<td>20201109
</td></tr>
<tr>
<td>14
</td>
<td>Республика Саха (Якутия)
</td>
<td>20180701
</td>
<td><a rel="nofollow" class="external free" href="https://minpriroda.sakha.gov.ru/osobo-ohranjaemye-prirodnye-territorii">https://minpriroda.sakha.gov.ru/osobo-ohranjaemye-prirodnye-territorii</a>
</td>
<td>20201109
</td></tr>
<tr>
<td>15
</td>
<td>Республика Северная Осетия - Алания
</td>
<td>
</td>
<td><a rel="nofollow" class="external text" href="http://www.donlib-online.dspl.ru/Data/%D0%A0%D0%B5%D1%81%D1%83%D1%80%D1%81%D1%8B/%D0%AD%D0%BB%D0%B5%D0%BA%D1%82%D1%80%D0%BE%D0%BD%D0%BD%D1%8B%D0%B5%20%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5%20%D0%B8%D0%B7%D0%B4%D0%B0%D0%BD%D0%B8%D1%8F/2009/%D0%9A%D0%B0%D0%B1%D0%B0%D1%80%D0%B4%D0%B8%D0%BD%D0%BE-%D0%91%D0%B0%D0%BB%D0%BA%D0%B0%D1%80%20%D0%A7%D0%B5%D1%80%D0%BA%D0%B5%D1%81%20%D0%9E%D1%81%D0%B5%D1%82%D0%B8%D1%8F%20%D0%A1%D0%BF%D0%B8%D1%81%D0%BE%D0%BA.pdf">1</a>
<p><a rel="nofollow" class="external text" href="http://mpr.alania.gov.ru/activity/wateruse">2</a>
</p>
</td>
<td>20201109
</td></tr>
<tr>
<td>16
</td>
<td>Республика Татарстан
</td>
<td>20190318
</td>
<td><a rel="nofollow" class="external free" href="https://ojm.tatarstan.ru/oopt-reestr-perechen.htm">https://ojm.tatarstan.ru/oopt-reestr-perechen.htm</a>
</td>
<td>20201109
</td></tr>
<tr>
<td>17
</td>
<td>Республика Тыва
</td>
<td>20181231
</td>
<td><a rel="nofollow" class="external text" href="https://mpr.rtyva.ru/topic/538/">1</a>
</td>
<td>20210116
</td></tr>
<tr>
<td>18
</td>
<td>Удмуртская Республика
</td>
<td>20200724
</td>
<td><a rel="nofollow" class="external text" href="http://www.minpriroda-udm.ru/deyatelnost/2018-04-24-14-12-54/2018-04-28-07-47-49.html">1</a>
</td>
<td>20210116
</td></tr>
<tr>
<td>19
</td>
<td>Республика Хакасия
</td>
<td>20200101
</td>
<td><a rel="nofollow" class="external text" href="https://r-19.ru/upload/iblock/8f4/Prikaz-_2.pdf">1</a>, <a rel="nofollow" class="external text" href="https://r-19.ru/authorities/ministry-of-industry-and-natural-resources-of-the-republic-of-khakassia/conservation-of-wildlife-and-the-environment/docs/3360/53326.html">2</a>
</td>
<td>20210116
</td></tr>
<tr>
<td>20
</td>
<td>Чеченская Республика
</td>
<td>20200101
</td>
<td><a rel="nofollow" class="external text" href="http://mpr-chr.ru/%D0%B4%D0%B5%D1%8F%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D1%81%D1%82%D1%8C/ooptchr/%D0%BE%D1%81%D0%BE%D0%B1%D0%BE-%D0%BE%D1%85%D1%80%D0%B0%D0%BD%D1%8F%D0%B5%D0%BC%D1%8B%D0%B5-%D0%BF%D1%80%D0%B8%D1%80%D0%BE%D0%B4%D0%BD%D1%8B%D0%B5-%D1%82%D0%B5%D1%80%D1%80%D0%B8%D1%82%D0%BE%D1%80%D0%B8%D0%B8/2607-%D0%BF%D1%80%D0%B8%D0%BA%D0%B0%D0%B7-%D0%BC%D0%B8%D0%BD%D0%BF%D1%80%D0%B8%D1%80%D0%BE%D0%B4%D1%8B-%D1%87%D1%80-%D0%BE%D1%82-17-01-2020-%E2%84%9611-%C2%AB%D0%BE%D0%B1-%D1%83%D1%82%D0%B2%D0%B5%D1%80%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B8-%D0%BF%D0%B5%D1%80%D0%B5%D1%87%D0%BD%D1%8F-%D0%BE%D1%81%D0%BE%D0%B1%D0%BE-%D0%BE%D1%85%D1%80%D0%B0%D0%BD%D1%8F%D0%B5%D0%BC%D1%8B%D1%85-%D0%BF%D1%80%D0%B8%D1%80%D0%BE%D0%B4%D0%BD%D1%8B%D1%85-%D1%82%D0%B5%D1%80%D1%80%D0%B8%D1%82%D0%BE%D1%80%D0%B8%D0%B9-%D1%80%D0%B5%D0%B3%D0%B8%D0%BE%D0%BD%D0%B0%D0%BB%D1%8C%D0%BD%D0%BE%D0%B3%D0%BE-%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D1%8F-%D1%87%D0%B5%D1%87%D0%B5%D0%BD%D1%81%D0%BA%D0%BE%D0%B9-%D1%80%D0%B5%D1%81%D0%BF%D1%83%D0%B1%D0%BB%D0%B8%D0%BA%D0%B8-%D0%BF%D0%BE-%D1%81%D0%BE%D1%81%D1%82%D0%BE%D1%8F%D0%BD%D0%B8%D1%8E-%D0%BD%D0%B0-1-%D1%8F%D0%BD%D0%B2%D0%B0%D1%80%D1%8F-2020-%D0%B3%D0%BE%D0%B4%D0%B0%C2%BB.html">1</a> <a rel="nofollow" class="external text" href="http://mpr-chr.ru/ooptchr/%D0%BE%D1%81%D0%BE%D0%B1%D0%BE-%D0%BE%D1%85%D1%80%D0%B0%D0%BD%D1%8F%D0%B5%D0%BC%D1%8B%D0%B5-%D0%BF%D1%80%D0%B8%D1%80%D0%BE%D0%B4%D0%BD%D1%8B%D0%B5-%D1%82%D0%B5%D1%80%D1%80%D0%B8%D1%82%D0%BE%D1%80%D0%B8%D0%B8/1481-%D0%BF%D0%B5%D1%80%D0%B5%D1%87%D0%B5%D0%BD%D1%8C-%D0%BE%D0%BE%D0%BF%D1%82-%D0%BF%D0%BE-%D1%81%D0%BE%D1%81%D1%82%D0%BE%D1%8F%D0%BD%D0%B8%D1%8E-01-01-2017.html">2</a>
</td>
<td>20201025
</td></tr>
<tr>
<td>21
</td>
<td>Чувашская Республика
</td>
<td>20200114
</td>
<td><a rel="nofollow" class="external text" href="http://minpriroda.cap.ru/action/activity/osobo-ohranyaemie-prirodnie-territorii-chuvashskoj/perechenj-osobo-ohranyaemih-prirodnih-territorij-r">1</a> <a rel="nofollow" class="external text" href="http://gov.cap.ru/sitemap.aspx?gov_id=4&#x26;amp;prev=77009&#x26;amp;id=145630">2</a>
</td>
<td>20201025
</td></tr>
<tr>
<td>22
</td>
<td>Алтайский край
</td>
<td>20201010
</td>
<td><a rel="nofollow" class="external free" href="http://altaipriroda.ru/directions/prirodnye_resursy/oopt/ooptAK/">http://altaipriroda.ru/directions/prirodnye_resursy/oopt/ooptAK/</a>
</td>
<td>20201025
</td></tr>
<tr>
<td>23
</td>
<td>Краснодарский край
</td>
<td>20200120
</td>
<td><a rel="nofollow" class="external text" href="http://www.mprkk.ru/prirodnyie-resursyi-i-ohrana-okruzhayuschej-sredyi/osobo-ohranyaemyie-prirodnyie-territorii/osobo-ohranyaemye-prirodnye-territorii/ob-osobo-ohranyaemyh-prirodnyh-territoriyah-krasnodarskogo-kraya/">1</a> <a rel="nofollow" class="external text" href="http://www.mprkk.ru/prirodnyie-resursyi-i-ohrana-okruzhayuschej-sredyi/osobo-ohranyaemyie-prirodnyie-territorii/osobo-ohranyaemye-prirodnye-territorii/karta-oopt-regionalnogo-znacheniya/">2</a>
</td>
<td>20201025
</td></tr>
<tr>
<td>24
</td>
<td>Красноярский край
</td>
<td>20200101
</td>
<td><a rel="nofollow" class="external text" href="http://www.doopt.ru/?id=5">1</a>
</td>
<td>20210116
</td></tr>
<tr>
<td>25
</td>
<td>Приморский край
</td>
<td>20191231
</td>
<td><a rel="nofollow" class="external text" href="http://www.primorsky.ru/authorities/executive-agencies/departments/environment/ecological-expertise-of-the-regional-level/the-regional-cadastre-of-wastes-of-production-and-consumption.php">1</a>, <a rel="nofollow" class="external text" href="http://www.primoopt.ru/wildlife/all">2</a>
</td>
<td>20210116
</td></tr>
<tr>
<td>26
</td>
<td>Ставропольский край
</td>
<td>20200120
</td>
<td><a rel="nofollow" class="external text" href="http://www.mpr26.ru/opendata/2636045265-perechenoopt.html">1</a>
</td>
<td>20210116
</td></tr>
<tr>
<td>27
</td>
<td>Хабаровский край
</td>
<td>20200101
</td>
<td><a rel="nofollow" class="external text" href="https://mpr.khabkrai.ru/Deyatelnost/Ekologiya/87">1</a>
</td>
<td>20210116
</td></tr>
<tr>
<td>28
</td>
<td>Амурская область
</td>
<td>20200929
</td>
<td><a rel="nofollow" class="external text" href="http://amuroopt.ru/pamyatniki-prirodyi/">1</a>, <a rel="nofollow" class="external text" href="http://amuroopt.ru/oopt/">2</a>
</td>
<td>20210116
</td></tr>
<tr>
<td>29
</td>
<td>Архангельская область
</td>
<td>20210318
</td>
<td><a rel="nofollow" class="external text" href="https://opendata.dvinaland.ru/dataset/2901200111_oopt?link=table">csv</a>
</td>
<td>20240602
</td></tr>
<tr>
<td>30
</td>
<td>Астраханская область
</td>
<td>20210113
</td>
<td><a rel="nofollow" class="external text" href="https://nat.astrobl.ru/stranica-sayta/regionalnye-oopt">1</a>
</td>
<td>20210116
</td></tr>
<tr>
<td>31
</td>
<td>Белгородская область
</td>
<td>20200910
</td>
<td><a rel="nofollow" class="external text" href="https://beluprles.ru/dokumenty/osobo-ohranyaemye-prirodnye-territorii/">1</a>
</td>
<td>20210116
</td></tr>
<tr>
<td>32
</td>
<td>Брянская область
</td>
<td>20230101
</td>
<td><a rel="nofollow" class="external text" href="http://www.kpl32.ru/?page=289">1(20230101)</a>
<p><a rel="nofollow" class="external text" href="https://kpl32.ru/savefile.php?fileid=526&#x26;amp;filetype=3">2(20230101)</a>
</p>
</td>
<td>20230815
</td></tr>
<tr>
<td>33
</td>
<td>Владимирская область
</td>
<td>20150929
</td>
<td><a rel="nofollow" class="external text" href="http://edoopt.ru/zakazniki-2/">1</a>
<p><a rel="nofollow" class="external text" href="http://edoopt.ru/cadastre/">2</a>
</p>
</td>
<td>20240602
</td></tr>
<tr>
<td>34
</td>
<td>Волгоградская область
</td>
<td>20190110
</td>
<td><a rel="nofollow" class="external text" href="http://oblkompriroda.volgograd.ru/other/protected/">1</a>, <a rel="nofollow" class="external text" href="http://docs.cntd.ru/document/550317915">2</a>
</td>
<td>20191110
</td></tr>
<tr>
<td>35
</td>
<td>Вологодская область
</td>
<td>20240129
</td>
<td><a rel="nofollow" class="external text" href="https://dpr.gov35.ru/dokumenty/detail.php?ELEMENT_ID=121443">xls</a>
<p><a rel="nofollow" class="external text" href="https://dpr.gov35.ru/dokumenty/normativnye-pravovye-akty/inye-normativnye-pravovye-akty/">html</a>
</p>
</td>
<td>20240602
</td></tr>
<tr>
<td>36
</td>
<td>Воронежская область
</td>
<td>20240207
</td>
<td><a rel="nofollow" class="external text" href="https://orlovskoe-r20.gosweb.gosuslugi.ru/netcat_files/46/469/Perechen_obektov.pdf">pdf</a>
<p><a rel="nofollow" class="external text" href="https://voronezh-city.ru/communications/announcement/detail/48098/">г._Воронеж</a>
</p>
</td>
<td>20240602
</td></tr>
<tr>
<td>37
</td>
<td>Ивановская область
</td>
<td>20240101
</td>
<td><a rel="nofollow" class="external text" href="https://eco.ivanovoobl.ru/upload/medialibrary/7a1/93wkxcqe1rvxzzebjso4l66bz8k3wygr/Перечни%20ООПТ%20регионального%20и%20местного%20значения%20Ивановской%20области%20(по%20состоянию%20на%2001.01.2024).xls">xls</a>
</td>
<td>20240602
</td></tr>
<tr>
<td>38
</td>
<td>Иркутская область
</td>
<td>20220811
</td>
<td><a rel="nofollow" class="external text" href="http://irkobl.ru/sites/baikal/monitoring/kadastr/oopt/">html</a>
<p><a rel="nofollow" class="external text" href="https://www.ogirk.ru/pravo/wp-content/uploads/2022/10/66-42-мпр-от-11-августа-2022.pdf">pdf</a>
</p>
</td>
<td>20240602
</td></tr>
<tr>
<td>39
</td>
<td>Калининградская область
</td>
<td>20210118
</td>
<td><a rel="nofollow" class="external free" href="https://docs.cntd.ru/document/574630490">https://docs.cntd.ru/document/574630490</a>
</td>
<td>20230815
</td></tr>
<tr>
<td>40
</td>
<td>Калужская область
</td>
<td>20180101
</td>
<td><a rel="nofollow" class="external free" href="http://admoblkaluga.ru/sub/ecology/OxranaOC/Osobo_oxrayaenie/">http://admoblkaluga.ru/sub/ecology/OxranaOC/Osobo_oxrayaenie/</a>
</td>
<td>20181223
</td></tr>
<tr>
<td>41
</td>
<td>Камчатский край
</td>
<td>20240109
</td>
<td><a rel="nofollow" class="external text" href="https://minprir.kamgov.ru/document/file/download?id=148234">xls</a>
<p><a rel="nofollow" class="external text" href="https://www.kamgov.ru/minprir/prirodoohrannaa-deatelnost-na-osobo-ohranaemyh-prirodnyh-territoriah">2</a>
<a rel="nofollow" class="external text" href="http://www.kscnet.ru/ivs/bibl/sotrudn/yar/persp2011/prl3.pdf">3</a>
</p>
</td>
<td>20240602
</td></tr>
<tr>
<td>42
</td>
<td>Кемеровская область
</td>
<td>20180117
</td>
<td><a rel="nofollow" class="external free" href="http://depoozm.ru/index.php?id_doc=181">http://depoozm.ru/index.php?id_doc=181</a>
</td>
<td>20180607
</td></tr>
<tr>
<td>43
</td>
<td>Кировская область
</td>
<td>20171208
</td>
<td><a rel="nofollow" class="external text" href="https://www.kirovreg.ru/econom/prres/zakaznik/">1</a>, <a rel="nofollow" class="external text" href="http://priroda.kirovreg.ru/ecology/okhrana-territoriy-i-vidov/oopt-regionalnogo-znacheniya/%D0%A1%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D1%8F%20%D0%BE%D0%B1%20%D0%9E%D0%9E%D0%9F%D0%A2%20%D0%9A%D0%B8%D1%80%D0%BE%D0%B2%D1%81%D0%BA%D0%BE%D0%B9%20%D0%BE%D0%B1%D0%BB%202017.xls">2</a>
</td>
<td>20181223
</td></tr>
<tr>
<td>44
</td>
<td>Костромская область
</td>
<td>20170601
</td>
<td><a rel="nofollow" class="external text" href="http://www.adm44.ru/i/u/oopt01.06.20171.pdf">1</a>, <a rel="nofollow" class="external text" href="http://www.adm44.ru/i/u/OOPT.doc">2</a>, <a rel="nofollow" class="external text" href="http://docs.pravo.ru/document/view/12018258/">3</a>
</td>
<td>20181223
</td></tr>
<tr>
<td>45
</td>
<td>Курганская область
</td>
<td>20210111
</td>
<td><a rel="nofollow" class="external text" href="http://www.priroda.kurganobl.ru/4243.html">1</a>
</td>
<td>20210116
</td></tr>
<tr>
<td>46
</td>
<td>Курская область
</td>
<td>20200101
</td>
<td><a rel="nofollow" class="external text" href="https://www.ecolog46.ru/красная-книга/особо-охраняемые-природные-территор/">1</a>, <a rel="nofollow" class="external text" href="http://adm.rkursk.ru/index.php?id=372&#x26;amp;mat_id=63955">2</a>
</td>
<td>20210116
</td></tr>
<tr>
<td>47
</td>
<td>Ленинградская область
</td>
<td>20200101
</td>
<td><a rel="nofollow" class="external text" href="https://nature.lenobl.ru/ru/deiatelnost/organizaciya-i-funkcionirovanie-osobo-ohranyaemyh-prirodnyh-territorij/perechen-osobo-ohranyaemyh-prirodnyh-territorij-oopt-regionalnogo-i-20/">1</a>, <a rel="nofollow" class="external text" href="http://www.ooptlo.ru/">2</a>
</td>
<td>20210116
</td></tr>
<tr>
<td>48
</td>
<td>Липецкая область
</td>
<td>20200116
</td>
<td><a rel="nofollow" class="external text" href="http://ekolip.ru/reports/RegisterOOPT/">1</a>, <a rel="nofollow" class="external text" href="http://lipetskcity.ru/oopt_mestnogo_znachenija/">2</a>
</td>
<td>20200116
</td></tr>
<tr>
<td>49
</td>
<td>Магаданская область
</td>
<td>20170927
</td>
<td><a rel="nofollow" class="external text" href="https://ohotnadzor.49gov.ru/activities/main_activities/protected_areas/">1</a>
<p><a rel="nofollow" class="external text" href="https://magadangorod.ru/common/upload/15/editor/file/Magadanskiy_Gorodskoy_park2018.pdf">2</a>
</p>
</td>
<td>20210204
</td></tr>
<tr>
<td>50
</td>
<td>Московская область
</td>
<td>20200312
</td>
<td><a rel="nofollow" class="external text" href="http://aisecology.ru/ooptcadaster.html?id=35">1</a>
<p><a rel="nofollow" class="external text" href="http://mep.mosreg.ru/dokumenty">2</a>
<a rel="nofollow" class="external text" href="http://aisecology.ru/index_oopt.html">3</a>
</p>
</td>
<td>20210116
</td></tr>
<tr>
<td>51
</td>
<td>Мурманская область
</td>
<td>20210101
</td>
<td><a rel="nofollow" class="external free" href="https://mpr.gov-murman.ru/activities/napravleniya/okhrana-okruzhayushchey-sredy/09.oopt/">https://mpr.gov-murman.ru/activities/napravleniya/okhrana-okruzhayushchey-sredy/09.oopt/</a>
</td>
<td>20210204
</td></tr>
<tr>
<td>52
</td>
<td>Нижегородская область
</td>
<td>20201008
</td>
<td><a rel="nofollow" class="external free" href="http://mineco-nn.ru/osobo-okhranyaemye-prirodnye-territorii-oopt/">http://mineco-nn.ru/osobo-okhranyaemye-prirodnye-territorii-oopt/</a>
</td>
<td>20210116
</td></tr>
<tr>
<td>53
</td>
<td>Новгородская область
</td>
<td>20200101
</td>
<td><a rel="nofollow" class="external free" href="http://leskom.nov.ru/pamyatnik/perechen_oopt">http://leskom.nov.ru/pamyatnik/perechen_oopt</a>
</td>
<td>20201224
</td></tr>
<tr>
<td>54
</td>
<td>Новосибирская область
</td>
<td>20200117
</td>
<td><a rel="nofollow" class="external free" href="http://mpr.nso.ru/page/2668">http://mpr.nso.ru/page/2668</a>
</td>
<td>20201224
</td></tr>
<tr>
<td>55
</td>
<td>Омская область
</td>
<td>20180401
</td>
<td><a rel="nofollow" class="external text" href="http://mpr.omskportal.ru/ru/RegionalPublicAuthorities/executivelist/MPR/otraslevaya-informaciya/Ypravleniya/Ecobezopasnost/organizaciya-prirodnih-teritoriy.html">1</a>, <a rel="nofollow" class="external text" href="http://oldmpr.omskportal.ru//ru/RegionalPublicAuthorities/executivelist/MPR/pravaya-kolonka/ohrana-givotnogo-mira.html">2</a>, <a rel="nofollow" class="external text" href="http://omsktfi.ru/priroda/unikalnye-prirodnye-ob-ekty/okhranyaemye-prirodnye-territorii/35-01102011.html">3</a>
</td>
<td>20200504
</td></tr>
<tr>
<td>56
</td>
<td>Оренбургская область
</td>
<td>20190101
</td>
<td><a rel="nofollow" class="external text" href="http://mpr.orb.ru/ecology/102/121/?special_version=Y&#x26;amp;print_page=Y">1</a>, <a rel="nofollow" class="external text" href="https://mpr.orb.ru/upload/medialibrary/d14/d14ef0e83e49b3b2c90473461daf5636.xlsx">2</a>
</td>
<td>20200504
</td></tr>
<tr>
<td>57
</td>
<td>Орловская область
</td>
<td>20190121
</td>
<td><a rel="nofollow" class="external text" href="https://orel-region.ru/index.php?head=6&#x26;amp;part=73&#x26;amp;unit=491&#x26;amp;op=8&#x26;amp;in=15&#x26;amp;sheet=4">1</a>
</td>
<td>20200504
</td></tr>
<tr>
<td>58
</td>
<td>Пензенская область
</td>
<td>20190101
</td>
<td><a rel="nofollow" class="external free" href="http://minleshoz.pnzreg.ru/osnovnye-napravleniya/prirodnye-resursy-i-normirovanie/osobo-okhranyaemye-prirodnye-territorii-penzenskoy-oblasti/index.php">http://minleshoz.pnzreg.ru/osnovnye-napravleniya/prirodnye-resursy-i-normirovanie/osobo-okhranyaemye-prirodnye-territorii-penzenskoy-oblasti/index.php</a>
</td>
<td>20191110
</td></tr>
<tr>
<td>59
</td>
<td>Пермский край
</td>
<td>20190116
</td>
<td><a rel="nofollow" class="external free" href="http://www.permecology.ru/оопт/">http://www.permecology.ru/оопт/</a>
</td>
<td>20191110
</td></tr>
<tr>
<td>60
</td>
<td>Псковская область
</td>
<td>20050627
</td>
<td><a rel="nofollow" class="external text" href="http://priroda.pskov.ru/vidy-deyatelnosti/vidy-deyatelnosti/ohrana-okruzhayushchey-sredy/oopt-pskovskoy-oblasti/spisok-osobo-ohranyaemyh-prirodnyh-territoriy">1</a>, <a rel="nofollow" class="external text" href="http://www.pskov.ru/region/resursy/prirodoohrana">2</a>
</td>
<td>20191110
</td></tr>
<tr>
<td>61
</td>
<td>Ростовская область
</td>
<td>20180101
</td>
<td><a rel="nofollow" class="external text" href="http://old.donland.ru/O-regione/Priroda/OOPT/?pageid=77086">1</a>, <a rel="nofollow" class="external text" href="http://minstroy.donland.ru/Default.aspx?pageid=77086">2</a>, <a rel="nofollow" class="external text" href="http://ecodon.dspl.ru/docs/ecofiles/oopt/Перечень%20ООПТ%20РО%20по%20состоянию%20на%2001.01.2016.pdf">3</a>
</td>
<td>20191110
</td></tr>
<tr>
<td>62
</td>
<td>Рязанская область
</td>
<td>20060419
</td>
<td><a rel="nofollow" class="external free" href="https://minprirody.ryazangov.ru/docx/OOPT_oz_RO.pdf">https://minprirody.ryazangov.ru/docx/OOPT_oz_RO.pdf</a>
</td>
<td>20191110
</td></tr>
<tr>
<td>63
</td>
<td>Самарская область
</td>
<td>20181231
</td>
<td><a rel="nofollow" class="external free" href="http://www.priroda.samregion.ru/environmental_protection/kadastr/">http://www.priroda.samregion.ru/environmental_protection/kadastr/</a>
</td>
<td>20191110
</td></tr>
<tr>
<td>64
</td>
<td>Саратовская область
</td>
<td>20071101
</td>
<td><a rel="nofollow" class="external free" href="http://www.minforest.saratov.gov.ru/informations/?ELEMENT_ID=1639">http://www.minforest.saratov.gov.ru/informations/?ELEMENT_ID=1639</a>
</td>
<td>20191110
</td></tr>
<tr>
<td>65
</td>
<td>Сахалинская область
</td>
<td>20190101
</td>
<td><a rel="nofollow" class="external text" href="http://les.sakhalin.gov.ru/dejatelnost/osobo-okhranjaemye-prirodnye-territorii/perechen-deistvujushchikh-osobo-okhranjaemykh-prirodnykh-territorii-regionalnogo-znachenija-sakhalinskoi-oblasti-na-01012017-god/">20190101</a>
</td>
<td>20191110
</td></tr>
<tr>
<td>66
</td>
<td>Свердловская область
</td>
<td>20170117
</td>
<td><a rel="nofollow" class="external text" href="http://mprso.midural.ru/article/show/id/1093">1</a>, <a rel="nofollow" class="external text" href="http://docs.cntd.ru/document/801104370">2</a>, <a rel="nofollow" class="external text" href="https://mprso.midural.ru/article/show/id/1079">3</a>
</td>
<td>20191110
</td></tr>
<tr>
<td>67
</td>
<td>Смоленская область
</td>
<td>20190101
</td>
<td><a rel="nofollow" class="external text" href="https://prirod.admin-smolensk.ru/podvedomstvennye-organizacii/oopt/perechen-dejstvuyuschih-oopt-regionalnogo-znacheniya/">20190101</a>
</td>
<td>20191110
</td></tr>
<tr>
<td>68
</td>
<td>Тамбовская область
</td>
<td>20220101
</td>
<td><a rel="nofollow" class="external text" href="https://opr.tmbreg.ru/files/TOGAU/OOPT/OOPTInfo.xls">1</a>
</td>
<td>20230815
</td></tr>
<tr>
<td>69
</td>
<td>Тверская область
</td>
<td>20170116
</td>
<td><a rel="nofollow" class="external free" href="http://www.mpr-tver.ru/deyatelnost-iogv/osobo-okhranyaemye-prirodnye-territorii/">http://www.mpr-tver.ru/deyatelnost-iogv/osobo-okhranyaemye-prirodnye-territorii/</a>
</td>
<td>20191110
</td></tr>
<tr>
<td>70
</td>
<td>Томская область
</td>
<td>20181231
</td>
<td><a rel="nofollow" class="external text" href="https://depnature.tomsk.gov.ru/documents/front/view/id/44575">20181231</a>, <a rel="nofollow" class="external text" href="http://green.tsu.ru/oopt/">2</a>
</td>
<td>20191110
</td></tr>
<tr>
<td>71
</td>
<td>Тульская область
</td>
<td>20150601
</td>
<td><a rel="nofollow" class="external text" href="https://www.opendata71.ru/opendata/7107096442-protectedareas/table">1</a>, <a rel="nofollow" class="external text" href="https://data.gov.ru/opendata/7107096442-protectedareas">2</a>
</td>
<td>20191110
</td></tr>
<tr>
<td>72
</td>
<td>Тюменская область
</td>
<td>20190101
</td>
<td><a rel="nofollow" class="external text" href="https://admtyumen.ru/ogv_ru/about/ecology/nation_territory/more.htm?id=11606899@cmsArticle">20190101</a>
</td>
<td>20191110
</td></tr>
<tr>
<td>73
</td>
<td>Ульяновская область
</td>
<td>
</td>
<td><a rel="nofollow" class="external free" href="http://www.mpr73.ru/secure_prisoner/">http://www.mpr73.ru/secure_prisoner/</a>
</td>
<td>20191110
</td></tr>
<tr>
<td>74
</td>
<td>Челябинская область
</td>
<td>
</td>
<td><a rel="nofollow" class="external text" href="http://www.mineco174.ru/htmlpages/Show/Osobooxranyaemyeprirodnyeterri">1</a>
</td>
<td>20191110
</td></tr>
<tr>
<td>75
</td>
<td>Забайкальский край
</td>
<td>20161231
</td>
<td><a rel="nofollow" class="external text" href="http://zabaikaloopt.ru/gku-direkciya-oopt-zabajkalskogo/oopt/spisok-oopt-regionalnogo-znacheniya/">1</a>
</td>
<td>20191110
</td></tr>
<tr>
<td>76
</td>
<td>Ярославская область
</td>
<td>
</td>
<td><a rel="nofollow" class="external free" href="http://www.yarregion.ru/depts/doosp/Pages/Koord_granitc_OOPT.aspx">http://www.yarregion.ru/depts/doosp/Pages/Koord_granitc_OOPT.aspx</a>
</td>
<td>20191110
</td></tr>
<tr>
<td>77
</td>
<td>Москва
</td>
<td>20120822
</td>
<td><a rel="nofollow" class="external text" href="http://mosopen.ru/document/37_zk_2005-07-06">1</a>, <a rel="nofollow" class="external text" href="http://www.dpioos.ru/eco/ru/oopt">2</a>, <a rel="nofollow" class="external text" href="http://www.dpioos.ru/eco/ru/oozt">3</a>
</td>
<td>20191110
</td></tr>
<tr>
<td>78
</td>
<td>Санкт-Петербург
</td>
<td>
</td>
<td><a rel="nofollow" class="external free" href="http://oopt.spb.ru/info/legislation/">http://oopt.spb.ru/info/legislation/</a>
</td>
<td>20191110
</td></tr>
<tr>
<td>79
</td>
<td>Еврейская автономная область
</td>
<td>20190111
</td>
<td><a rel="nofollow" class="external text" href="http://www.eao.ru/isp-vlast/upravlenie-po-okhrane-i-ispolzovaniyu-obektov-zhivotnogo-mira-pravitelstva-eao/inaya-informatsiya--2/osobo-okhranyaemye-prirodnye-territorii--1/">20190111</a>
</td>
<td>20191110
</td></tr>
<tr>
<td>83
</td>
<td>Ненецкий автономный округ
</td>
<td>
</td>
<td><a rel="nofollow" class="external free" href="https://www.info83.ru/o-nao/oopt">https://www.info83.ru/o-nao/oopt</a>
</td>
<td>20191110
</td></tr>
<tr>
<td>86
</td>
<td>Ханты-Мансийский автономный округ
</td>
<td>
</td>
<td><a rel="nofollow" class="external text" href="https://ugraoopt.admhmao.ru/oopt-avtonomnogo-okruga/oopt-regionalnogo-znacheniya/">20191110</a>
</td>
<td>20191110
</td></tr>
<tr>
<td>87
</td>
<td>Чукотский автономный округ
</td>
<td>20201231
</td>
<td><a rel="nofollow" class="external text" href="http://чукотка.рф/vlast/organy-vlasti/komitet-prirod-resurs-i-eko/perechen-oopt-reg-i-mest-znach-rasp-na-ter-chao/">1</a>
<p><a rel="nofollow" class="external text" href="http://docs.pravo.ru/document/view/19380519/98202809/">2</a>
<a rel="nofollow" class="external text" href="http://чукотка.рф/power/administrative_setting/Dep_prom_trans_ZHKH/protection-wildlife/">3</a>
</p>
</td>
<td>20210204
</td></tr>
<tr>
<td>89
</td>
<td>Ямало-Ненецкий автономный округ
</td>
<td>
</td>
<td><a rel="nofollow" class="external free" href="http://www.obr-yanao.ru/oopt.html">http://www.obr-yanao.ru/oopt.html</a>
</td>
<td>20210204
</td></tr>
<tr>
<td>90
</td>
<td>Республика Крым
</td>
<td>
</td>
<td><a rel="nofollow" class="external free" href="https://оопт-крым.рф/oopt-rk-2/">https://оопт-крым.рф/oopt-rk-2/</a>
</td>
<td>20230815
</td></tr>
<tr>
<td>91
</td>
<td>Севастополь
</td>
<td>20151208
</td>
<td><a rel="nofollow" class="external text" href="http://ecosev.ru/deyatelnost/osobo-okhranyaemye-prirodnye-territorii-sevastopolya/346-obshchie-svedeniya">1</a>
</td>
<td>20210204
</td></tr>
</tbody></table>

## <a id=".D0.A0.D0.B5.D0.B7.D1.83.D0.BB.D1.8C.D1.82.D0.B0.D1.82.D1.8B:"></a><a id="Результаты:"></a>Результаты:

### <a id=".D0.A4.D0.BE.D1.80.D0.BC.D0.B0.D1.82:_geopackage"></a><a id="Формат:_geopackage"></a>Формат: geopackage

### <a id="Кодировка_UTF-8"></a>Кодировка UTF-8

### <a id="Проекция_EPSG=4326"></a>Проекция EPSG=4326

### <a id=".D0.A1.D0.BB.D0.BE.D0.B9_.D0.B3.D0.B5.D0.BE.D0.B4.D0.B0.D0.BD.D0.BD.D1.8B.D1.85:"></a><a id="Слой_геоданных:"></a>Слой геоданных:

(последний актуальный по дате и времени обновления)

[**Скачать 20230522**](https://cloud.mail.ru/public/yrd7/4RAmWRC89)

Добавляете (merge) объекты в файл geopackage, **добавляете** архив (не удаляйте предыдущий, добавляйте ниже, пока для безопасности надо хранить историю правок), старайтесь найти и заполнить информацию по всем полям таблицы атрибутов файла geopackage, они прописаны в проект-вики.

<i>**Описание полей:**</i>

| Название поля | тип и количество знаков | описание | пример |
| --- | --- | --- | --- |
| Id | N,10,0 | Идентификатор | 2004 |
| Name_rus | C,254 | Русское название | Урочище Ольхи |
| Name_engl | C,254 | Английское название | Alders Landscape |
| Category | C,254 | Категория | Памятник природы |
| Importance | C,254 | Значение | Региональное |
| Profil | C,100 | Профиль | Комплексный, ландшафтный |
| Region | C,50 | Субъект РФ | Воронежская область |
| Rayon | C,50 | Муниципальное образование в составе субъекта | Новохопёрский |
| Tek_status | C,50 | Текущий статус | Действующий на 01.09.2014 |
| Data_sozd | C,50 | Дата создания ООПТ | 28.05.1998 |
| SQW_HA | N,19,11 | Площадь, га | 2 |
| Care_objec | C,254 | Объект охраны | Природные комплексы хвойно-широколиственных лесов |
| Descriptio | C,254 | Описание | Хорошо сохранившийся малонарушенный ландшафт |
| Link_o_doc | C,254 | Ссылки на документы без координат | <http://oopt.aari.ru/oopt/%D0%A3%D1%80%D0%BE%D1%87%D0%B8%D1%89%D0%B5-%D0%9E%D0%BB%D1%8C%D1%85%D0%B8> |
| Dop_INF | C,254 | Дополнительная информация | Л.Х. регламент Новохопёрского лесничества |
| Vedomstvo | C,254 | Ответственная организация | Департамент природных ресурсов и экологии Воронежской области |
| Internatio | C,254 | Международный статус | нет |
| IUCN | C,50 | IUCN | нет |
| Place | C,254 | Описание местоположения | В пойме реки Елань, Новохопёрское лесничество |
| **Bordstatus** | C,254 | ссылка на официальный документ, если нет (или заполнено текстовым описанием), данные неутверждённые, если поле не заполнено, данные считаются неутверждёнными, большая просьба приводить только ссылки на официальные документы, иначе - текст,- или оставлять пустым! | <https://yadi.sk/i/01OMNxYYkgP2K> |
| kadnum | C,254 | Кадастровый номер земельного участка согласно росреестру | 36:17:7000021:28 |
| Gislabuser | C,254 | Участник ГИС-ЛАБ, внесший информацию | Пётр Пустота |
| HHHHMMYY | N,8,0 | Дата внесения информации | 20151201 |

Желательно отметиться и в координационной таблице. Вписываем имя участника проекта напротив объекта в атрибутах шейп-файла и имя участника проекта в координационной таблице.

## <a id="Координационная_таблица"></a>Координационная таблица

<table class="wikitable sortable">
<tbody><tr>
<th>№</th>
<th>регион (зелёные завершены)</th>
<th>добавил участник</th>
<th>дата</th>
<th>оцифровано ООПТ по субъекту (зелёные завершены)
</th></tr>
<tr>
<td>01</td>
<td>Республика Адыгея</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=9386">Игорь Лебедь</a></td>
<td>20211110</td>
<td>2
</td></tr>
<tr>
<td>03</td>
<td>Республика Бурятия</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8174">aaleksey</a>, <a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=9386">Игорь Лебедь</a></td>
<td>20200130</td>
<td>134
</td></tr>
<tr>
<td>04</td>
<td style="background-color:lightgreen">Республика Алтай</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8174">aaleksey</a></td>
<td>20210114</td>
<td style="background-color:lightgreen">73
</td></tr>
<tr>
<td>11</td>
<td>Республика Коми</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=18478">Пётр Пустота</a></td>
<td>20151206</td>
<td>120
</td></tr>
<tr>
<td>14</td>
<td style="background-color:lightgreen">Республика Саха - Якутия</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8174">aaleksey</a></td>
<td>20230522</td>
<td style="background-color:lightgreen">272
</td></tr>
<tr>
<td>17</td>
<td style="background-color:lightgreen">Республика Тыва</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8174">aaleksey</a></td>
<td>20210116</td>
<td style="background-color:lightgreen">43
</td></tr>
<tr>
<td>19</td>
<td style="background-color:lightgreen">Республика Хакасия</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8174">aaleksey</a></td>
<td>20180613</td>
<td style="background-color:lightgreen">21
</td></tr>
<tr>
<td>22</td>
<td>Алтайский край</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8174">aaleksey</a></td>
<td>20230316</td>
<td>126
</td></tr>
<tr>
<td>23</td>
<td>Краснодарский край</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=9386">Игорь Лебедь</a></td>
<td>20170423</td>
<td>39
</td></tr>
<tr>
<td>24</td>
<td style="background-color:lightgreen">Красноярский край</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8174">aaleksey</a></td>
<td>20201224</td>
<td style="background-color:lightgreen">114
</td></tr>
<tr>
<td>27</td>
<td>Хабаровский край</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=11713">Ostran2004</a></td>
<td>20151125</td>
<td>15
</td></tr>
<tr>
<td>28</td>
<td>Амурская область</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=9386">Игорь Лебедь</a></td>
<td>20200203</td>
<td>33
</td></tr>
<tr>
<td>29</td>
<td>Архангельская область</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=18478">Пётр Пустота</a>, Алексей Медведев</td>
<td>20191110</td>
<td>17
</td></tr>
<tr>
<td>35</td>
<td>Вологодская область</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=18478">Пётр Пустота</a></td>
<td>20151206</td>
<td>19
</td></tr>
<tr>
<td>36</td>
<td>Воронежская область</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=9386">Игорь Лебедь</a>, <a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=12627">Константин Силкин</a></td>
<td>20230312</td>
<td>196
</td></tr>
<tr>
<td>38</td>
<td style="background-color:lightgreen">Иркутская область</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=9242">Александр Деловеров</a>, <a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=12511">Kandey</a>, <a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=2">Дубинин М.Ю.</a>, <a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=9386">Игорь Лебедь</a></td>
<td>20170626</td>
<td style="background-color:lightgreen">96
</td></tr>
<tr>
<td>41</td>
<td>Камчатский край</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8174">aaleksey</a></td>
<td>20230309</td>
<td>87
</td></tr>
<tr>
<td>42</td>
<td>Кемеровская область</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8174">aaleksey</a></td>
<td>20230309</td>
<td>29
</td></tr>
<tr>
<td>46</td>
<td>Курская область</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=9386">Игорь Лебедь</a></td>
<td>20170518</td>
<td>19
</td></tr>
<tr>
<td>47</td>
<td>Ленинградская область</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=12511">Kandey</a></td>
<td>20170523</td>
<td>49
</td></tr>
<tr>
<td>48</td>
<td>Липецкая область</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=18491">Дмитрий Сарычев</a></td>
<td>20151231</td>
<td>142
</td></tr>
<tr>
<td>50</td>
<td>Московская область</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=18478">Пётр Пустота</a></td>
<td>20151206</td>
<td>4
</td></tr>
<tr>
<td>53</td>
<td>Новгородская область</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=16624">Рябцев</a></td>
<td>20151201</td>
<td>3
</td></tr>
<tr>
<td>54</td>
<td style="background-color:lightgreen">Новосибирская область</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8174">aaleksey</a></td>
<td>20210116</td>
<td style="background-color:lightgreen">79
</td></tr>
<tr>
<td>55</td>
<td>Омская область</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=9386">Игорь Лебедь</a></td>
<td>20200206</td>
<td>2
</td></tr>
<tr>
<td>66</td>
<td>Свердловская область</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=18478">Пётр Пустота</a></td>
<td>20151206</td>
<td>2
</td></tr>
<tr>
<td>67</td>
<td>Смоленская область</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=7534">bim2010</a></td>
<td>20170527</td>
<td>0
</td></tr>
<tr>
<td>69</td>
<td>Тверская область</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=18493">Андрей Наумкин</a></td>
<td>20211015</td>
<td>74
</td></tr>
<tr>
<td>70</td>
<td>Томская область</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8174">aaleksey</a></td>
<td>20230309</td>
<td>193
</td></tr>
<tr>
<td>76</td>
<td>Ярославская область</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=18478">Пётр Пустота</a></td>
<td>20151206</td>
<td>5
</td></tr>
<tr>
<td>77</td>
<td>Москва</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=12511">Kandey</a>, <a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=9386">Игорь Лебедь</a></td>
<td>20170829</td>
<td>123
</td></tr>
<tr>
<td>79</td>
<td style="background-color:lightgreen">Еврейская автономная область</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8174">aaleksey</a></td>
<td>20211110</td>
<td style="background-color:lightgreen">42
</td></tr>
<tr>
<td>86</td>
<td>Ханты-Мансийский автономный округ</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=9386">Игорь Лебедь</a></td>
<td>20201106</td>
<td>8
</td></tr>
<tr>
<td>87</td>
<td>Чукотский автономный округ</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8174">aaleksey</a></td>
<td>20210204</td>
<td>27
</td></tr>
<tr>
<td>89</td>
<td style="background-color:lightgreen">Ямало-Ненецкий автономный округ</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=18478">Пётр Пустота</a>, <a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=9386">Игорь Лебедь</a>, <a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=2">Дубинин М.Ю.</a>, Поспелов И.Н., Киселев Р.В., Яницкая Т.О., Бочектуев С.Ц., Цыбикова Е.Б.</td>
<td>20170524</td>
<td style="background-color:lightgreen">12
</td></tr></tbody></table>

Координатор - [Игорь Лебедь](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=9386).

Вопросы по почте: gis-engineer@mail.ru

Обсуждение проекта на форуме — [здесь](https://gis-lab.info/forum/viewtopic.php?f=50&t=20243).

Обсуждение ссылок на некоторые источники данных об ООПТ регионального значения на форуме — [здесь](https://gis-lab.info/forum/viewtopic.php?f=58&t=16354).
