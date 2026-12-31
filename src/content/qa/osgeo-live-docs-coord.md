---
title: 'Перевод документации OSGeo Live'
created: 2012-09-03
authors:
  - name: 'Александр Мурый'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=8430'
forumThread: 11527
---

Проект по переводу документации OSGeo-Live — координационная страница.

Проект завершен.

Координатор и переводчик: [amuriy](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=8430) Переводчики: [Максим Дубинин](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2), [bolotoved](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=7430), [ergo](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=13553), [Ariki](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=10486), [Bishop](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=8649), [Denis Rykov](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=6901), [yellow_sky](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=7776), [voltron](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=5325), [Aleksandr Dezhin](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=8983), [darsvid](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=13162), [Andrey Syrokomskiy](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=13542), [Geo-U-Piter](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=12872), [grozhentsov](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=12369), [HasT](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=8519), [Nadiia](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=12948), [novia](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=11062), [Pavel](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=8193), [kuzkok](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=10534).

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 О чём речь?](#О_чём_речь?)
- [2 С чем имеем дело](#С_чем_имеем_дело)
- [3 Схема работы](#Схема_работы)
  - [3.1 Что нужно?](#Что_нужно?)
  - [3.2 Как переводим?](#Как_переводим?)
    - [3.2.1 Главные правила](#Главные_правила)
    - [3.2.2 Повторяющиеся фрагменты](#Повторяющиеся_фрагменты)
    - [3.2.3 Найденные ошибки](#Найденные_ошибки)
  - [3.3 Действия](#Действия)
  - [3.4 На заметку](#На_заметку)
  - [3.5 Обновляемая онлайн-версия](#Обновляемая_онлайн-версия)
  - [3.6 Координационная таблица](#Координационная_таблица)

## <a id=".D0.9E_.D1.87.D1.91.D0.BC_.D1.80.D0.B5.D1.87.D1.8C.3F"></a><a id="О_чём_речь?"></a>О чём речь?

[OSGeo-Live](http://live.osgeo.org/en/index.html) — [LiveCD](http://ru.wikipedia.org/wiki/Live_CD) на базе Linux с большим набором открытых/свободных ГИС (в т.ч. веб), открытых геоданных и документацией. Используется в основном в образовательных или демонстрационных целях.

Пользовательская документация на диске распространяется под свободной лицензией (CC BY 3.0 и CC BY-SA 3.0), представлена в виде набора веб-страниц. К настоящему времени документация полностью или частично переведена с английского на 9 других языков включая испанский, французский, немецкий, китайский).

Цель проекта — перевод документации OSGeo-Live на русский язык. Такой перевод был бы полезен для популяризации открытых ГИС среди русскоязычных пользователей, ну или хотя бы просто для присутствия русского языка в ещё одном открытом проекте. Кстати, имена отважных переводчиков могут быть (при их желании, естественно) увековечены в специальном файлике **translators.csv** на диске в следующем релизе OSGeo-Live.

Обсуждение процесса перевода происходит [на специальной странице форума](https://gis-lab.info/forum/viewtopic.php?f=3&t=11527), если вы решите взять порцию работы, не забудьте рассказать [нам об этом](https://gis-lab.info/forum/viewtopic.php?f=3&t=11526).

## <a id=".D0.A1_.D1.87.D0.B5.D0.BC_.D0.B8.D0.BC.D0.B5.D0.B5.D0.BC_.D0.B4.D0.B5.D0.BB.D0.BE"></a><a id="С_чем_имеем_дело"></a>С чем имеем дело

В исходном виде документация OSGeo-Live представляет собой текстовые файлы с разметкой [reStructuredText](http://ru.wikipedia.org/wiki/ReStructuredText) в кодировках ASCII и UTF-8, которые затем конвертируются в html-страницы.

Пример разметки reStructuredText:

```
`OSGeo-Live <http://live.osgeo.org>`_ is a self-contained bootable DVD, USB thumb drive or Virtual
Machine based on `Xubuntu <http://www.xubuntu.org/>`_, that allows you to try a wide variety of open
source geospatial software without installing anything. It is composed
entirely of free software, allowing it to be freely distributed, duplicated
and passed around.

.. image:: ../images/screenshots/800x600/osgeolive_menu.png
  :scale: 70 %
  :alt: boot select
  :align: right

It provides pre-configured applications for a range of geospatial use cases,
including storage, publishing, viewing, analysis and manipulation of data. It
also contains sample datasets and documentation.

To try out the applications, simply:

#. Insert DVD or USB thumb drive in computer or virtual machine.
#. Reboot computer. (verify boot device order if necessary)
#. Press "Enter" to startup & login.
#. Select and run applications from the "Geospatial" menu.
```

Последняя (свежая) версия документации лежит [здесь](https://svn.osgeo.org/osgeo/livedvd/gisvm/trunk/doc/). Документы разбиты на тематические разделы: обзоры ПО (overview), "быстрые старты" для ПО (quickstart), стандарты (standards), "служебные" и информационные файлы — всего 141 rst-файл (60 rst-файлов в "обзорах", 61 в "быстрых стартах", 12 в "стандартах", 8 "служебных") и 1 txt-файл с приветствием при входе в систему. Для перевода были оставлены только значимые файлы (всего 15469 строк), весь текст перекодирован в UTF-8.

## <a id=".D0.A1.D1.85.D0.B5.D0.BC.D0.B0_.D1.80.D0.B0.D0.B1.D0.BE.D1.82.D1.8B"></a><a id="Схема_работы"></a>Схема работы

### <a id="Что_нужно?"></a>Что нужно?

Для участия в проекте понадобится:

- [регистрация](https://gis-lab.info/forum/ucp.php?mode=register) на форуме;
- текстовый редактор (желательно с нормальной поддержкой юникода), например [Notepad++](http://notepad-plus-plus.org/download/v6.1.6.html) для Windows;
- периодический выход в Интернет.

### <a id="Как_переводим?"></a>Как переводим?

#### <a id="Главные_правила"></a>Главные правила

Главная мысль состоит в том, чтобы переводить собственно текст, не трогая по возможности разметку документа. Для этого нужно соблюдать несколько несложных правил:

- НЕ переводятся имена файлов;
- оставляем пустые строки и строки, содержащие только знаки пунктуации, как есть;
- ВСЕ отступы в тексте должны сохраняться;
- НЕ переносим строки в списках;
- в тексте не трогаем знак нижнего подчеркивания (\_), "звёздочку" (\*), двойную "звёздочку" (\*\*), обратный апостроф (\`), двойной обратный апостроф (\`\`), двойное двоеточие (::), двойной обратный слеш (\\\\);
- НЕ переводится текст, заключённый между двумя знаками вертикальной черты (|текст|);
- НЕ переводятся строки, в которых есть слова с двумя двоеточиями (:текст:) типа

```

:scale: 80
```

, кроме строк с ":alt:", которые представляют собой подписи к рисункам:

```

:alt: Web services framework of OGC geoprocessing standards
```

- в строках, которые начинаются с двух точек (..), не переводится текст до двойных двоеточий, например,

"image" здесь

```
.. image:: ../../images/screenshots/800x600/saga_fullextent.png
```

или "tip" здесь

```
.. tip:: Open the file with a Desktop GIS like QGIS. And have a look.
```

- также НЕ переводятся: ссылки на рисунки (".. image::", ".. figure::"), ссылки на другие документы (:doc: и т.п.).

#### <a id="Повторяющиеся_фрагменты"></a>Повторяющиеся фрагменты

В текстах (особенно в разделе "Overview") имеются стандартные повторяющиеся фрагменты, например:

```

**Website:** http://mapproxy.org/

**Licence:** `Apache Software License 2.0 <http://www.apache.org/licenses/LICENSE-2.0.html>`_

**Software Version:** 1.4.0

**Supported Platforms:** Linux, Mac, Windows

**Support:** http://mapproxy.org/support.html

**Documentation:** <../../mapproxy/index.html>`_
```

Такие части надо переводить единообразно:

| Quickstart | Начало работы |
| --- | --- |
| Quickstart documentation | Введение |
| Details | Дополнительная информация |
| Core features | Базовые функции |
| Version | Версия |
| Website | Веб-сайт |
| Licence | Лицензия |
| Software Version | Версия ПО |
| Supported Platforms | Поддерживаемые платформы |
| Support | Поддержка |
| Documentation | Документация |
| API Interfaces | Интерфейсы API |
| Commercial Support | Коммерческая поддержка |
| Community Support | Поддержка сообщества |
| Community Website | Сайт сообщества |
| Programing language support | Поддержка языков программирования |
| Developers | Разработчики |
| What Next? | Что дальше? |
| Implemented Standards | Реализованные стандарты |

В текстах упоминается много **лицензий** (часто одна и та же по-разному), где-то со ссылкой на её официальный текст, где-то без. Логично было бы писать их аббревиатуру без расшифровки и давать таки ссылку на лицензию. Ниже в таблице дан перечень лицензий со ссылками.

**Предложение по названиям лицензий**:

| Исходно | Меняем на: | Ссылка |
| --- | --- | --- |
| AGPL | AGPL | <http://www.fsf.org/news/agplv3-pr> |
| Apache License, Version 2.0 | Apache, версия 2.0 | <http://www.apache.org/licenses/LICENSE-2.0> |
| BSD / BSD License / New BSD License / Simplified BSD license | BSD | <http://ru.wikipedia.org/wiki/BSD_License> |
| CeCILL | CeCILL | <http://www.cecill.info/licences.en.html> |
| custom | собственная | ссылка указана в тексте, оставляем её |
| GNU General Public License (GPL) version 2 | GPL версия 2 | <http://www.gnu.org/licenses/gpl-2.0.html> |
| GNU General Public License (GPL) version 3 | GPL версия 3 | <http://www.gnu.org/licenses/gpl.html> |
| GPL | GPL | <http://www.gnu.org/licenses/gpl.html> |
| GNU Lesser General Public License (LGPL) (version 2, 2.1, 3.0) | LGPL | <http://www.gnu.org/copyleft/lesser.html> |
| MIT / MIT License / MIT x/11 | MIT | <http://opensource.org/licenses/mit-license.php> |
| MIT based license / MIT-style license | основанная на MIT | ссылка указана в тексте, оставляем её |
| X/MIT style Open Source license | в стиле X/MIT | ссылка указана в тексте, оставляем её |
| MPLv1.1 | MPL версия 1.1 | <http://www.mozilla.org/MPL/1.1/> |

#### <a id="Найденные_ошибки"></a>Найденные ошибки

Если вы нашли фактическую (смысловую) ошибку в исходных текстах -- просьба отметить это на специальной странице в вики.

**Пожелание**: русский текст желательно оставлять в кодировке UTF-8!

### <a id="Действия"></a>Действия

1. Скачиваете [zip-архив](/images/wiki/osgeo-live-docs-coord/OSGeo-Live_RU_translate.zip "OSGeo-Live RU translate.zip") с доками.
2. Выбираете (никем не занятые) файлы для перевода.
3. Сообщаете о желании перевести что-то в [специальной теме](https://gis-lab.info/forum/viewtopic.php?f=3&t=11526&p=71535#p71479) на форуме; ваше имя появится в таблице на координационной странице напротив выбранных файлов (можно добавиться и самостоятельно).
4. Переводите (желательно соблюдать правила, перечисленные выше).
5. Выкладываете переведённые файлы в той же теме на форуме или присылаете в личном сообщении [координатору](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=8430).
6. При желании повторяете действия 2-6.

NOTE: сдать выполненные переводы желательно **НЕ ПОЗДНЕЕ 1 ноября**! Это связано с подготовкой к конференции "[Открытые ГИС - 2012](http://gisconf.ru/ru/)".

### <a id="На_заметку"></a>На заметку

Для проверки reST-разметки можно использовать онлайн-редактор <http://rst.ninjs.org/>

Редактор может выдавать такого рода ошибки, если встречает неизвестные ему служебные конструкции разметки:

```
   System Message: ERROR/3 (<string>, line 61); backlink
   Unknown interpreted text role "kbd".
```

На такие ошибки (типа "System Message:") **не надо обращать внимание**.

### <a id="Обновляемая_онлайн-версия"></a>Обновляемая онлайн-версия

**Онлайн-версия** переведённой документации лежит [здесь](/docs/osgeo/ru/). Будет обновляться по мере перевода.

### <a id="Координационная_таблица"></a>Координационная таблица

<span style="background-color:Yellow">Жёлтым</span> цветом отмечены файлы, находящиеся в переводе (занятые), <span style="background-color:Salmon">красным</span> цветом — переведённые файлы, <span style="background-color:LightGreen">зелёным</span> — переведённые и отредактированные.

Всего: 142 файла, в работе: 0, переведено: 142, готово: 142, свободно: 0.

<table class="wikitable" border="1" width="60%" style="text-align: center">
<tbody><tr>
<th class="head">Файл
</th>
<th class="head">Переводчик
</th></tr>
<tr style="background-color:LightGreen">
<td>contact.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8430">amuriy</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>copyright.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8430">amuriy</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>disclaimer.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8430">amuriy</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>download.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8430">amuriy</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>index.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8430">amuriy</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>presentation.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8430">amuriy</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>sponsors_osgeo.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8430">amuriy</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>sponsors.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8430">amuriy</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>welcome_message.txt
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8430">amuriy</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/52nSOS_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=2">Максим Дубинин</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/52nWPS_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=2">Максим Дубинин</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/52nWSS_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=2">Максим Дубинин</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/atlasstyler_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=2">Максим Дубинин</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/deegree_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=2">Максим Дубинин</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/eoxserver_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=7430">bolotoved</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/gdal_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=7430">bolotoved</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/geokettle_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=7430">bolotoved</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/geomajas_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=7430">bolotoved</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/geomoose_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=7430">bolotoved</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/geonetwork_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=13553">ergo</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/geopublisher_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=10486">Ariki</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/geoserver_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=10486">Ariki</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/geos_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=10486">Ariki</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/geotools_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8649">Bishop</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/gmt_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8430">amuriy</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/gpsdrive_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=13553">ergo</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/gpsprune_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=13553">ergo</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/grass_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8430">amuriy</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/gvsig_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8430">amuriy</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/kosmo_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8430">amuriy</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/liblas_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=13553">ergo</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/mapbender_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8649">Bishop</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/mapfish_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=6901">Denis Rykov</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/mapguide_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=10486">Ariki</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/mapnik_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=10486">Ariki</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/mapproxy_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=7776">yellow_sky</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/mapserver_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=10486">Ariki</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/maptiler_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=10486">Ariki</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/mapwindow_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=10486">Ariki</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/marble_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=7776">yellow_sky</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/mb-system_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8430">amuriy</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/metacrs_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=13553">ergo</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/naturalearth_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8430">amuriy</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/nc_dataset_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8430">amuriy</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/opencpn_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8430">amuriy</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/openjump_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8430">amuriy</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/openlayers_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8430">amuriy</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/osgearth_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=5325">voltron</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/osm_dataset_overview.rst
</td>
<td>Aleksandr Dezhin
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/osm_overview.rst
</td>
<td>Aleksandr Dezhin
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/ossim_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=5325">voltron</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/otb_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=5325">voltron</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8430">amuriy</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/pgrouting_overview.rst
</td>
<td>Aleksandr Dezhin
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/postgis_overview.rst
</td>
<td>Aleksandr Dezhin
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/pycsw_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=5325">voltron</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/qgis_mapserver_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=7776">yellow_sky</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/qgis_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=5325">voltron</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/rasdaman_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=13553">ergo</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/R_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8430">amuriy</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/saga_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=13162">darsvid</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/sahana_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=13553">ergo</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/spatialite_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=5325">voltron</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/tinyows_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=6901">Denis Rykov</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/udig_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8649">Bishop</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/ushahidi_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=6901">Denis Rykov</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/viking_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=6901">Denis Rykov</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/zoo-project_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8649">Bishop</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>overview/zygrib_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=13553">ergo</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/52nSOS_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=2">Максим Дубинин</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/52nWPS_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=2">Максим Дубинин</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/52nWSS_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=2">Максим Дубинин</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/atlasstyler_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=13542">Andrey Syrokomskiy</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/deegree_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=2">Максим Дубинин</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/eoxserver_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8430">amuriy</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/gdal_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8430">amuriy</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/geokettle_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=12872">Geo-U-Piter</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/geomajas_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=13553">ergo</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/geomoose_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=12872">Geo-U-Piter</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/geonetwork_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=13553">ergo</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/geopublisher_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=13542">Andrey Syrokomskiy</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/geoserver_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=12369">grozhentsov</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/gmt_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8430">amuriy</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/gpsdrive_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=13553">ergo</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/gpsprune_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=13553">ergo</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/grass_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8430">amuriy</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/gvsig_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8519">HasT</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/internationalisation_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8430">amuriy</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/kosmo_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=12948">Nadiia</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/liblas_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=13553">ergo</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/mapbender_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8649">Bishop</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/mapfish_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=6901">Denis Rykov</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/mapguide_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=6901">Denis Rykov</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/mapnik_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=6901">Denis Rykov</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/mapproxy_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=7776">yellow_sky</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/mapserver_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=6901">Denis Rykov</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/maptiler_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=6901">Denis Rykov</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/mapwindow_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8649">Bishop</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/marble_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=7776">yellow_sky</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/mb-system_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8430">amuriy</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/opencpn_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8430">amuriy</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/openjump_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=12948">Nadiia</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/openlayers_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=6901">Denis Rykov</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/osgearth_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=5325">voltron</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/osgeolive_install_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=13542">Andrey Syrokomskiy</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/osgeolive_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=13542">Andrey Syrokomskiy</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/osm_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=11062">novia</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/ossim_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=5325">voltron</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/otb_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=5325">voltron</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/pgrouting_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=6901">Denis Rykov</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/postgis_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=12948">Nadiia</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/pycsw_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=5325">voltron</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/qgis_mapserver_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=7776">yellow_sky</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/qgis_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=5325">voltron</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=13542">Andrey Syrokomskiy</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/rasdaman_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=13553">ergo</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/R_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=2">Максим Дубинин</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/saga_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=13162">darsvid</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/sahana_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=13553">ergo</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/spatialite_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=5325">voltron</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/tinyows_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=6901">Denis Rykov</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/udig_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8649">Bishop</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/usb_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8430">amuriy</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/ushahidi_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=6901">Denis Rykov</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/viking_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8193">Pavel</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/virtualbox_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8193">Pavel</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/virtualization_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8193">Pavel</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/vmware_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8193">Pavel</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/zoo-project_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8649">Bishop</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>quickstart/zygrib_quickstart.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=13553">ergo</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>standards/csw_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8430">amuriy</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>standards/fe_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8430">amuriy</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>standards/gml_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=6901">Denis Rykov</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>standards/kml_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=10534">kuzkok</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>standards/sensorml_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8649">Bishop</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>standards/sld_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=6901">Denis Rykov</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>standards/sos_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8649">Bishop</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>standards/standards.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=8430">amuriy</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>standards/wcs_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=10534">kuzkok</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>standards/wfs_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=10534">kuzkok</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>standards/wms_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=10534">kuzkok</a>
</td></tr>
<tr style="background-color:LightGreen">
<td>standards/wps_overview.rst
</td>
<td><a rel="nofollow" class="external text" href="https://gis-lab.info/forum/memberlist.php?mode=viewprofile&#x26;u=10534">kuzkok</a>
</td></tr></tbody></table>
