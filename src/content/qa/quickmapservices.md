---
title: 'QuickMapServices - быстрая работа с базовыми картами в QGIS'
ann: 'Описание инструмента для быстрой работы с подложками в QGIS.'
created: 2015-01-30
authors:
  - name: 'Максим Дубинин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2'
forumThread: 18464
---

Этот инструмент может применяться для быстрого добавления базовой карты (т.н. подложки) в проект QGIS.

Растровая картографическая подложка часто выступает в качестве первого слоя, добавляемого для работы в проект. Подложка может быть представлена в виде различных интернет-сервисов: TMS, WMS, WMTS, ESRI ArcGIS Service или просто в виде тайлов XYZ.

В настольных ГИС существуют различные средства добавления подложек.

В QGIS, например, есть и собственные провайдеры данных и сторонние расширения для доступа к этим сервисам. WMS и WMTS протоколы реализованы в ядре QGIS. Доступ к TMS сервисам и тайлам XYZ можно организовать используя GDAL WMS Driver. В этом случае нужно подготавливать специальный XML-файл с описанием для GDAL. Это не удобно, так как запомнить адреса сложно, а процесс их ввода каждый раз при смене рабочего места или проекта отнимает достаточно много времени, их надо где-то хранить и т.д.

Существующие расширения для оптимизации работы нас не устроили и мы сделали [QuickMapServices](http://plugins.qgis.org/plugins/quick_map_services/) — расширение, которое позволяет быстро и удобно работать с различными источниками данных, реализованных в виде интернет-сервисов.

<table bgcolor="Lightblue">
<tbody><tr>
<td>Создано в
</td>
<td><a href="http://nextgis.ru" rel="nofollow"><img alt="Nextgis.png" src="/images/wiki/_shared/Nextgis.png" decoding="async" width="100" height="33"></a>
</td>
<td>Веб ГИС для вашей организации по доступной цене
</td></tr></tbody></table>

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Установка](#Установка)
- [2 Исходный код](#Исходный_код)
- [3 Работа с расширением](#Работа_с_расширением)
- [4 Почему QuickMapServices](#Почему_QuickMapServices)
- [5 Настройки](#Настройки)
  - [5.1 Общие настройки](#Общие_настройки)
  - [5.2 Настройки подложки](#Настройки_подложки)
- [6 Дополнительные сервисы](#Дополнительные_сервисы)
- [7 Добавление новых сервисов](#Добавление_новых_сервисов)
  - [7.1 Добавление в поисковую базу (рекомендуется)](<#Добавление_в_поисковую_базу_(рекомендуется)>)
  - [7.2 Добавление в дерево сервисов](#Добавление_в_дерево_сервисов)
  - [7.3 Дополнительные параметры](#Дополнительные_параметры)
  - [7.4 Куда отправлять готовые описания сервисов](#Куда_отправлять_готовые_описания_сервисов)
- [8 Известные ограничения](#Известные_ограничения)
- [9 Контакты](#Контакты)
- [10 Ссылки по теме](#Ссылки_по_теме)

## <a id="Установка"></a>Установка

Расширение доступно из [официального репозитория](http://plugins.qgis.org/plugins/quick_map_services/).

Установка модулей QGIS описана в [отдельной статье](/qa/qgis-install-plugin/).

QuickMapServices находится в разработке и протестирован с QGIS 2.6 и выше.

## <a id="Исходный_код"></a>Исходный код

Исходный код модуля ([репозиторий](https://github.com/nextgis/quickmapservices) на Github) можно получить выполнив команду:

```
git clone git@github.com:nextgis/quickmapservices.git
```

## <a id="Работа_с_расширением"></a>Работа с расширением

После установки расширения в панели инструментов "Интернет" появятся кнопки расширения. Так же появится группа QuickMapServices в одноименном меню.

[![Кнопки добавляемые модулем QuickMapServices](/images/wiki/quickmapservices/QMS-in-QGIS.jpg)](/images/wiki/quickmapservices/QMS-in-QGIS.jpg "Кнопки добавляемые модулем QuickMapServices")

Кнопки можно расположить и на другой, возможно более удобной панели - Управление слоями (изменение панели по умолчанию производится в настройках модуля).

Первая кнопка является контейнером для дерева различных источников данных. Вторая кнопка включает панель поиска.

<div class="thumb tnone"><div class="thumbinner" style="width:153px;"><a href="/images/wiki/quickmapservices/Qms-contrib-4.png" class="image"><img alt="" src="/images/wiki/quickmapservices/Qms-contrib-4.png" decoding="async" width="151" height="248" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/quickmapservices/Qms-contrib-4.png" class="internal" title="Увеличить"></a></div>Меню выбора подложки</div></div></div>

При выборе одной из них, карта автоматически подключается в проект в качестве слоя. Слой подключается в конец списка слоёв.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/quickmapservices/Quickmapservices-02.png" class="image"><img alt="" src="/images/wiki/quickmapservices/Quickmapservices-02.png" decoding="async" width="700" height="451" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/quickmapservices/Quickmapservices-02.png" class="internal" title="Увеличить"></a></div>Базовая картографическая основа и слой кадастрового деления с Публичной кадастровой карты</div></div></div>

Настройки сервисов хранятся отдельно от самого модуля и при удалении-обновлении модуля они не удаляются.

## <a id="Почему_QuickMapServices"></a>Почему QuickMapServices

Для удобной работы с подложками на данный момент существует несколько модулей расширения QGIS: OpenLayers plugin, Tile Map Scale Plugin, TileLayer. QuickMapServices наследует преимущества этих модулей и одновременно исправляет их недостатки:

- Использует нативную управляемую реализацию доступа к данным (в отличие от OpenLayers Plugin)
- Имеет готовый список адресов сервисов и умеет добавлять подложки в один клик (как OpenLayers Plugin, но у последнего скачивание данных фактически происходит через браузер webkit, что не оптимально).
- Не испытывает проблем с масштабированием надписей на нестандартных масштабах (как Tile Map Scale Plugin, последний использует универсальный драйвер GDAL, что приводит к проблемам с качеством отображения и печати на нестандартных масштабных уровнях в QGIS).
- Использует реализацию доступа к тайлам со сглаживанием на нестандартных масштабных уровнях, что решает проблему отображения подписей на нестандартных масштабных уровнях (как TileLayer Plugin, но последний не имеет удобного способа добавлять готовые подложки).
- Cписок сервисов может легко расширяться путем добавления простых ini файлов.

Если вы используете NextGIS QGIS Future, то вы так же сможете загружать слои опубликованные в ArcGIS Server, например слои с Электронного Атласа Москвы или слой ЗОУИТ (Зоны с особыми условиями использования территории) с Публичной кадастровой карты.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/quickmapservices/Quickmapservices-03.png" class="image"><img alt="" src="/images/wiki/quickmapservices/Quickmapservices-03.png" decoding="async" width="700" height="451" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/quickmapservices/Quickmapservices-03.png" class="internal" title="Увеличить"></a></div>Базовая картографическая основа MapSurfer и слой ЗОУТ (информация в панели справа - через плагин Identify+)</div></div></div>

## <a id="Настройки"></a>Настройки

### <a id="Общие_настройки"></a>Общие настройки

Окно общих настроек можно вызвать из меню расширения. Что можно настроить:

- Показывать управление подложками из панели "Управление слоями" - по умолчанию управление подложками добавляется в панель "Веб" и ее часто «теряют»;
- Включать перепроецирование при добавлении тайлового слоя (если опция включена, то в проекте автоматически включается перепроецирование в систему координат EPSG: 3857 Pseudo Mercator);
- Показывать информацию в панели сообщений (по умолчанию они показываются во всплывающей панели, что не всегда удобно).

<div class="thumb tnone"><div class="thumbinner" style="width:421px;"><a href="/images/wiki/quickmapservices/Qms-contrib-01.png" class="image"><img alt="" src="/images/wiki/quickmapservices/Qms-contrib-01.png" decoding="async" width="419" height="358" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/quickmapservices/Qms-contrib-01.png" class="internal" title="Увеличить"></a></div>Общие настройки</div></div></div>

И параметры загрузки тайлов:

- Максимальное количество соединений для скачивания тайлов;
- Срок хранения кэша тайлов;
- Таймаут загрузки тайлов.

<div class="thumb tnone"><div class="thumbinner" style="width:421px;"><a href="/images/wiki/quickmapservices/Qms-contrib-01.png" class="image"><img alt="" src="/images/wiki/quickmapservices/Qms-contrib-01.png" decoding="async" width="419" height="358" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/quickmapservices/Qms-contrib-01.png" class="internal" title="Увеличить"></a></div>Настройки получения тайлов</div></div></div>

### <a id="Настройки_подложки"></a>Настройки подложки

Так как подложка добавленная через QuickMapServices является особым видом слоя, её окно настроек отличается от стандартного окна настроек слоя.

Через настройки подложки можно:

- Включить-выключить сглаживание
- Перевести подложку в оттенки серого
- Настроить яркость, контраст, прозрачность
- Включить пока копирайтов

<div class="thumb tnone"><div class="thumbinner" style="width:448px;"><a href="/images/wiki/quickmapservices/Qms-basemap-settings.png" class="image"><img alt="" src="/images/wiki/quickmapservices/Qms-basemap-settings.png" decoding="async" width="446" height="455" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/quickmapservices/Qms-basemap-settings.png" class="internal" title="Увеличить"></a></div>Настройки подложки</div></div></div>

## <a id="Дополнительные_сервисы"></a>Дополнительные сервисы

Наверняка у вас есть набор подложек (сервисов) которые вы постоянно используете и вы хотели бы иметь их в плагине причем так, чтобы они устанавливались автоматически вместе с ним самим.

В QuickMapServices есть два хранилища для подложек: базовое и дополнительное. Подложки из базового набора устанавливаются и включаются вместе с модулем расширения. В последней версии модуля появилась возможность так же подключать дополнительные подложки. Просто зайдите в настройках во вкладку Дополнительные сервисы и нажмите «Получить дополнительные источники данных».

<div class="thumb tnone"><div class="thumbinner" style="width:421px;"><a href="/images/wiki/quickmapservices/Qms-contrib-03.png" class="image"><img alt="" src="/images/wiki/quickmapservices/Qms-contrib-03.png" decoding="async" width="419" height="358" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/quickmapservices/Qms-contrib-03.png" class="internal" title="Увеличить"></a></div>Загрузка дополнительных сервисов</div></div></div>

Расширенный набор сервисов может выглядеть так:

<div class="thumb tnone"><div class="thumbinner" style="width:154px;"><a href="/images/wiki/quickmapservices/Qms-contrib-5.png" class="image"><img alt="" src="/images/wiki/quickmapservices/Qms-contrib-5.png" decoding="async" width="152" height="436" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/quickmapservices/Qms-contrib-5.png" class="internal" title="Увеличить"></a></div>Полный список сервисов</div></div></div>

## <a id="Добавление_новых_сервисов"></a>Добавление новых сервисов

### <a id="Добавление_в_поисковую_базу_(рекомендуется)"></a>Добавление в поисковую базу (рекомендуется)

1. [Зарегистрируйтесь](https://my.nextgis.com/signup) или [войдите](https://qms.nextgis.com/login/)
2. Нажмите «[Добавить сервис](https://qms.nextgis.com/create)», чтобы создать источник в формате TMS, WMS, WFS или GeoJSON

Сервис будет добавлен в базу и доступен через поиск сервисов.

### <a id="Добавление_в_дерево_сервисов"></a>Добавление в дерево сервисов

Для добавления сервиса в дерево сервисов нужны два файла, используйте примеры:

1. Иконка в формате SVG ([пример](https://github.com/nextgis/quickmapservices/blob/master/src/data_sources/osm_mapnik/osm.svg))
2. Файл описания сервиса metadata.ini ([пример](https://github.com/nextgis/quickmapservices/blob/master/src/data_sources/osm_mapnik/metadata.ini)):

```
[general]
id = osm_mapnik
type = TMS
is_contrib = False
[ui]
group = osm
alias = OSM Mapnik style
icon = osm.svg
[license]
name = CC-BY-SA 2.0
link = http://creativecommons.org/licenses/by-sa/2.0/
copyright_text =© OpenStreetMap contributors, CC-BY-SA
copyright_link = https://www.openstreetmap.org/copyright
terms_of_use = http://wiki.openstreetmap.org/wiki/Tile_usage_policy
[tms]
url = http://tile.openstreetmap.org/{z}/{x}/{y}.png
zmax = 19
```

### <a id="Дополнительные_параметры"></a>Дополнительные параметры

Могут понадобится также следующие параметры:

- yOriginTop для слоёв TMS — когда координаты Y растут с юга на север, а не наоборот ([пример - Кадастра Украины](https://github.com/nextgis/quickmapservices_contrib/blob/master/data_sources/ukr_cadastre_topo/metadata.ini))
- quadkeys в url ([пример - Bing](https://github.com/nextgis/quickmapservices_contrib/blob/master/data_sources/bing_map/metadata.ini))
- epsg_crs_id - код проекции в базе EPSG, например: epsg_crs_id=3857
- postgis_crs_id - код проекции в соответствии с кодами таблицы spatial_reference в postgis, например: postgis_crs_id=3857
- custom_proj - описание системы координат в формате proj4, например: custom_proj = +proj=merc +a=6378137 +b=6356752 +lat_ts=0.0 +lon_0=0.0 +x_0=0.0 +y_0=0 +k=1.0 +units=m +nadgrids=@null +wktext +no_defs
- layers - перечень показываемых слоёв если источник - сервер WMS и там их несколько (пример - [ПКК](https://github.com/nextgis/quickmapservices/blob/master/src/data_sources/rosreestr_cadastre_wms/metadata.ini)), например: layers = 1,2,3,5,6

Что касается проекций, эти настройки только декларируют систему координат источника, но не влияют на сетку тайлов.

### <a id="Куда_отправлять_готовые_описания_сервисов"></a>Куда отправлять готовые описания сервисов

После того как метаданные и иконка подготовлены их нужно отправить авторам модуля одним из перечисленных способов (в порядке предпочтительности):

- Если у вас есть аккаунт на Github - пул реквестом к нашему [репозиторию](https://github.com/nextgis/quickmapservices_contrib). Важно: мы ни в коем случае не проверяем и не несем ответственности за содержимое отправляемых в этот репозиторий пользователями описаний сервисов.
- Если нет аккаунта - завести аккаунт и сделать пул реквест
- Если нет аккаунта, нет желания заводить аккаунт, не знаете что такое пул реквест и нет желания выяснять то можно так же:
  - Приложить файлы к [теме обсуждения модуля](https://gis-lab.info/forum/viewtopic.php?f=27&t=18464) на форуме GIS-Lab
  - Просто отправить по [почте](http://nextgis.ru/contact/)

Полная версия руководства по добавлению сервисов ([на английском](https://github.com/nextgis/quickmapservices/wiki/Adding-data-source)).

Мы можем перенести сервисы из дополнительных в базовый, так, чтобы они сразу включались с QuickMapServices. Но для этого сервис должен отвечать нескольким условиям: его лицензионная чистота не должна вызывать сомнений и он должен быть правильно описан.

## <a id="Известные_ограничения"></a>Известные ограничения

QuickMapServices умеет работать через прокси-сервер, но имеет некоторые ограничения:

- При использовании HTTP прокси-сервера на уровне ОС должны быть заданы необходимые [переменные окружения](http://trac.osgeo.org/gdal/wiki/ConfigOptions#GDALOGRHTTPoptions), обеспечивающие корректную работу утилит GDAL, используемых при работе QuickMapServices. Если используется прокси-сервер без аутентификации, то достаточно задать только переменную GDAL_HTTP_PROXY. В ОС Windows это выглядит так:

```
SET GDAL_HTTP_PROXY = host:port
```

- Сервисы на базе ArcGIS Server MapServices через модуль можно загружать только в [NextGIS QGIS](http://nextgis.ru/nextgis-qgis/)

## <a id="Контакты"></a>Контакты

Если вы нашли ошибку или у вас есть предложения по улучшению расширения — воспользуйтесь [багтрекером](https://github.com/nextgis/quickmapservices/issues). Кроме того, вопросы по использованию расширения можно задать авторам [напрямую](http://nextgis.ru/contact/).

## <a id="Ссылки_по_теме"></a>Ссылки по теме

- [Установка модулей расширения в QGIS](/qa/qgis-install-plugin/)
- [Документация по QGIS](/docs/qgis/)
