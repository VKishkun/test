---
title: 'Данные OpenStreetMap по регионам РФ в форматах shape и OSM XML'
ann: 'Здесь можно скачать данные на любой регион РФ в различных форматах'
forumThread: 4135
related:
  - title: 'OpenStreetMap'
    href: 'http://osm.org'
  - title: 'Карты для приборов Garmin'
    href: '/data/mp/'
  - title: 'Готовые проекты QGIS на базе данных OSM по странам и регионам'
    href: '/qa/osm-qgis-projects/'
crumbs:
  - title: 'Проекты'
    href: '/projects/'
---

## Описание данных

Данные наборы представляет собой совокупность слоёв в формате shape и OSM XML, созданных на основе данных проекта [OpenStreetMap](http://www.openstreetmap.org/) и разбитых в соответствии с административным делением Российской Федерации и по странам. Условие попадания данных в определенный слой см. в разделе [Описание слоёв](#descript).

**Внимание:** обновление данных в рамках данного проекта прекращено.\
Регулярно обновляемые данные в форматах OSM XML, PBF, ESRI Shape, Mapinfo и многих други форматах доступны тут <https://data.nextgis.com>.\
Ссылки на этой странице работать не будут.

Границы субъектов РФ - [VMap0](/qa/vmap0/) + 20 км зона вокруг. Используется ключ [completeways=yes](http://wiki.openstreetmap.org/wiki/Osmosis/Detailed_Usage)сохраняющий целостность выходящих за границы обрезки объектов.

Для обрезки используются файлы обрезки POLY ([скачать](/qa/osm-poly/)). Карты готовые к использованию в приборах Garmin на основе этих вырезок можно скачать [здесь](/data/mp/). Универсальный идентификатор полигонального объекта в OSM, если он есть, отрицателен, если полигон собран из отношения.

Альтернативные источники: [Geofabrik](http://download.geofabrik.de/osm/europe/) (Беларусь, Украина, Казахстан), [CloudMade](http://downloads.cloudmade.com/) (все страны). Отличаются от представленных здесь более редким (еженедельным) обновлением, упрощенной атрибутивной информацией, отсутствием режима completeways, отсутствием некоторых слоев в shape-файлах.

Перед использование данных в своих проектах, рекомендуем внимательно ознакомиться с лицензией данных OSM: [CC-BY-SA](http://creativecommons.org/licenses/by-sa/2.0/legalcode)и тем, как [необходимо цитировать](http://wiki.openstreetmap.org/wiki/Legal_FAQ#I_would_like_to_use_OpenStreetMap_maps._How_should_I_credit_you.3F) эти данные.

В полный комплект входит [готовый проект для QGIS](/qa/osm-qgis-projects/) по региону с настроенными слоями и условными обозначениями.

## Получение данных

| Регион | Полный набор (shp) | Слои (shp) |
| --- | --- | --- |
| **Страны целиком** |  |  |
| Российская Федерация | [скачать](/data/osm/russia/russia.7z) | [список](/data/osm/russia) |
| <a href="/data/osm/belarus.osm.bz2"></a> Беларусь | [скачать](/data/osm/belarus/belarus.7z) | [список](/data/osm/belarus/) |
| <a href="/data/osm/belarus.osm.bz2"></a>Казахстан | [скачать](/data/osm/kazakhstan/kazakhstan.7z) | [список](/data/osm/kazakhstan/) |
| <a href="/data/osm/belarus.osm.bz2"></a>Киргизия | [скачать](/data/osm/kyrgyzstan/kyrgyzstan.7z) | [список](/data/osm/kyrgyzstan/) |
| <a href="/data/osm/belarus.osm.bz2"></a>Таджикистан | [скачать](/data/osm/tajikistan/tajikistan.7z) | [список](/data/osm/tajikistan/) |
| <a href="/data/osm/belarus.osm.bz2"></a>Узбекистан | [скачать](/data/osm/uzbekistan/uzbekistan.7z) | [список](/data/osm/uzbekistan/) |
| Грузия | [скачать](/data/osm/georgia/georgia.7z) | [список](/data/osm/georgia/) |
| Армения | [скачать](/data/osm/armenia/armenia.7z) | [список](/data/osm/armenia/) |
| Азербайджан | [скачать](/data/osm/azerbaijan/azerbaijan.7z) | [список](/data/osm/azerbaijan/) |
| Украина | [скачать](/data/osm/ukraine/ukraine.7z) | [список](/data/osm/ukraine/) |
| <a href="/data/osm/belarus.osm.bz2"></a>Туркменистан | [скачать](/data/osm/turkmenistan/turkmenistan.7z) | [список](/data/osm/turkmenistan/) |
| **Субъекты РФ** |  |  |
| Алтайский край | [скачать](/data/osm/altayskiy/altayskiy.7z) | [список](/data/osm/altayskiy) |
| Амурская область | [скачать](/data/osm/amur/amur.7z) | [список](/data/osm/amur) |
| Архангельская область | [скачать](/data/osm/arkhan/arkhan.7z) | [список](/data/osm/arkhan) |
| Астраханская область | [скачать](/data/osm/astrakhan/astrakhan.7z) | [список](/data/osm/astrakhan/) |
| Белгородская область | [скачать](/data/osm/belgorod/belgorod.7z) | [список](/data/osm/belgorod/) |
| Брянская область | [скачать](/data/osm/bryansk/bryansk.7z) | [список](/data/osm/bryansk) |
| Владимирская область | [скачать](/data/osm/vladimir/vladimir.7z) | [список](/data/osm/vladimir) |
| Волгоградская область | [скачать](/data/osm/volgograd/volgograd.7z) | [список](/data/osm/volgograd) |
| Вологодская область | [скачать](/data/osm/vologda/vologda.7z) | [список](/data/osm/vologda) |
| Воронежская область | [скачать](/data/osm/voronezh/voronezh.7z) | [список](/data/osm/voronezh) |
| Еврейская автономная область | [скачать](/data/osm/evrey/evrey.7z) | [список](/data/osm/evrey) |
| Забайкалький край | [скачать](/data/osm/zabaikal/zabaikal.7z) | [список](/data/osm/zabaikal) |
| Ивановская область | [скачать](/data/osm/ivanov/ivanov.7z) | [список](/data/osm/ivanov) |
| Иркутская область | [скачать](/data/osm/irkutsk/irkutsk.7z) | [список](/data/osm/irkutsk) |
| Кабардино-Балкарская Республика | [скачать](/data/osm/kabardin/kabardin.7z) | [список](/data/osm/kabardin) |
| Калининградская область | [скачать](/data/osm/kalinin/kalinin.7z) | [список](/data/osm/kalinin) |
| Калужская область | [скачать](/data/osm/kaluzh/kaluzh.7z) | [список](/data/osm/kaluzh) |
| Камчатский край | [скачать](/data/osm/kamch/kamch.7z) | [список](/data/osm/kamch) |
| Карачаево-Черкесская Республика | [скачать](/data/osm/karach/karach.7z) | [список](/data/osm/karach) |
| Кемеровская область | [скачать](/data/osm/kemerovo/kemerovo.7z) | [список](/data/osm/kemerovo) |
| Кировская область | [скачать](/data/osm/kirov/kirov.7z) | [список](/data/osm/kirov) |
| Костромская область | [скачать](/data/osm/kostrom/kostrom.7z) | [список](/data/osm/kostrom/) |
| Краснодарский край | [скачать](/data/osm/krasnodar/krasnodar.7z) | [список](/data/osm/krasnodar) |
| Красноярский край | [скачать](/data/osm/krasnoyarsk/krasnoyarsk.7z) | [список](/data/osm/krasnoyarsk) |
| Курганская область | [скачать](/data/osm/kurgan/kurgan.7z) | [список](/data/osm/kurgan) |
| Курская область | [скачать](/data/osm/kursk/kursk.7z) | [список](/data/osm/kursk) |
| Ленинградская область | [скачать](/data/osm/leningrad/leningrad.7z) | [список](/data/osm/leningrad) |
| Санкт-Петербург | [скачать](/data/osm/stpeter/stpeter.7z) | [список](/data/osm/stpeter) |
| Липецкая область | [скачать](/data/osm/lipetsk/lipetsk.7z) | [список](/data/osm/lipetsk) |
| Магаданская область | [скачать](/data/osm/magadan/magadan.7z) | [список](/data/osm/magadan) |
| Московская область | [скачать](/data/osm/mosobl/mosobl.7z) | [список](/data/osm/mosobl) |
| Москва | [скачать](/data/osm/moscow/moscow.7z) | [список](/data/osm/moscow) |
| Мурманская область | [скачать](/data/osm/murmansk/murmansk.7z) | [список](/data/osm/murmansk) |
| Ненецкий автономный округ | [скачать](/data/osm/nenec/nenec.7z) | [список](/data/osm/nenec) |
| Нижегородская область | [скачать](/data/osm/nizhegorod/nizhegorod.7z) | [список](/data/osm/nizhegorod) |
| Новгородская область | [скачать](/data/osm/novgorod/novgorod.7z) | [список](/data/osm/novgorod) |
| Новосибирская область | [скачать](/data/osm/novosib/novosib.7z) | [список](/data/osm/novosib) |
| Омская область | [скачать](/data/osm/omsk/omsk.7z) | [список](/data/osm/omsk) |
| Оренбургская область | [скачать](/data/osm/orenburg/orenburg.7z) | [список](/data/osm/orenburg) |
| Орловская область | [скачать](/data/osm/orlovsk/orlovsk.7z) | [список](/data/osm/orlovsk) |
| Пензенская область | [скачать](/data/osm/penz/penz.7z) | [список](/data/osm/penz) |
| Пермский край | [скачать](/data/osm/perm/perm.7z) | [список](/data/osm/perm) |
| Приморский край | [скачать](/data/osm/prim/prim.7z) | [список](/data/osm/prim) |
| Псковская область | [скачать](/data/osm/pskov/pskov.7z) | [список](/data/osm/pskov) |
| Республика Адыгея | [скачать](/data/osm/adygeya/adygeya.7z) | [список](/data/osm/adygeya) |
| Республика Алтай | [скачать](/data/osm/altay/altay.7z) | [список](/data/osm/altay) |
| Республика Башкортостан | [скачать](/data/osm/bashkir/bashkir.7z) | [список](/data/osm/bashkir) |
| Республика Бурятия | [скачать](/data/osm/buryat/buryat.7z) | [список](/data/osm/buryat) |
| Республика Дагестан | [скачать](/data/osm/dagestan/dagestan.7z) | [список](/data/osm/dagestan) |
| Республика Ингушетия | [скачать](/data/osm/ingush/ingush.7z) | [список](/data/osm/ingush) |
| Республика Калмыкия | [скачать](/data/osm/kalmyk/kalmyk.7z) | [список](/data/osm/kalmyk) |
| Республика Карелия | [скачать](/data/osm/karel/karel.7z) | [список](/data/osm/karel) |
| Республика Коми | [скачать](/data/osm/komi/komi.7z) | [список](/data/osm/komi) |
| Республика Марий Эл | [скачать](/data/osm/mariyel/mariyel.7z) | [список](/data/osm/mariyel) |
| Республика Мордовия | [скачать](/data/osm/mordov/mordov.7z) | [список](/data/osm/mordov) |
| Республика Саха (Якутия) | [скачать](/data/osm/yakut/yakut.7z) | [список](/data/osm/yakut) |
| Республика Северная Осетия - Алания | [скачать](/data/osm/osetiya/osetiya.7z) | [список](/data/osm/osetiya) |
| Республика Татарстан | [скачать](/data/osm/tatar/tatar.7z) | [список](/data/osm/tatar) |
| Республика Тыва | [скачать](/data/osm/tyva/tyva.7z) | [список](/data/osm/tyva) |
| Республика Хакасия | [скачать](/data/osm/khakas/khakas.7z) | [список](/data/osm/khakas) |
| Ростовская область | [скачать](/data/osm/rostov/rostov.7z) | [список](/data/osm/rostov) |
| Рязанская область | [скачать](/data/osm/ryazan/ryazan.7z) | [список](/data/osm/ryazan) |
| Самарская область | [скачать](/data/osm/samar/samar.7z) | [список](/data/osm/samar) |
| Саратовская область | [скачать](/data/osm/saratov/saratov.7z) | [список](/data/osm/saratov) |
| Сахалинская область | [скачать](/data/osm/sakhalin/sakhalin.7z) | [список](/data/osm/sakhalin) |
| Свердловская область | [скачать](/data/osm/sverdl/sverdl.7z) | [список](/data/osm/sverdl) |
| Смоленская область | [скачать](/data/osm/smol/smol.7z) | [список](/data/osm/smol) |
| Ставропольский край | [скачать](/data/osm/stavrop/stavrop.7z) | [список](/data/osm/stavrop) |
| Тамбовская область | [скачать](/data/osm/tambov/tambov.7z) | [список](/data/osm/tambov) |
| Тверская область | [скачать](/data/osm/tver/tver.7z) | [список](/data/osm/tver) |
| Томская область | [скачать](/data/osm/tomsk/tomsk.7z) | [список](/data/osm/tomsk) |
| Тульская область | [скачать](/data/osm/tul/tul.7z) | [список](/data/osm/tul) |
| Тюменская область | [скачать](/data/osm/tumen/tumen.7z) | [список](/data/osm/tumen) |
| Удмуртская Республика | [скачать](/data/osm/udmurt/udmurt.7z) | [список](/data/osm/udmurt) |
| Ульяновская область | [скачать](/data/osm/ulyan/ulyan.7z) | [список](/data/osm/ulyan) |
| Хабаровский край | [скачать](/data/osm/khabar/khabar.7z) | [список](/data/osm/khabar) |
| Ханты-Мансийский автономный округ | [скачать](/data/osm/khanty/khanty.7z) | [список](/data/osm/khanty) |
| Челябинская область | [скачать](/data/osm/chel/chel.7z) | [список](/data/osm/chel) |
| Чеченская Республика | [скачать](/data/osm/chechen/chechen.7z) | [список](/data/osm/chechen) |
| Чувашская Республика | [скачать](/data/osm/chuvash/chuvash.7z) | [список](/data/osm/chuvash) |
| Чукотский автономный округ | [скачать](/data/osm/chukot/chukot.7z) | [список](/data/osm/chukot) |
| Ямало-Ненецкий автономный округ | [скачать](/data/osm/yamal/yamal.7z) | [список](/data/osm/yamal) |
| Ярославская область | [скачать](/data/osm/yarosl/yarosl.7z) | [список](/data/osm/yarosl) |

### PostGIS

Подключить все слои можно из базы данных PostGIS: сервер: gis-lab.info, БД: osm, имя/пароль: guest/guest ([подробнее](/qa/openbase/)).

## <a id="layers"></a>Слои

На текущий момент данные в формате shape разбиты на 20 слоёв. Каждый слой создается согласно своему условию и содержит объекты определённого типа (см. описание слоёв ниже). В случае, если для региона тот или иной слой не содержит ни одного объекта, удовлетворяющего заданным условиям, то shape-файл не создается, если для выбранного региона нет определенного слоя, это означает, что на данный момент времени эти данные отсутствуют в OSM.

Полное описание текущей структуры импорта БД из OSM XML см. файл `default.style` (по прежнему адресу файл недоступен)

## <a id="descript"></a>Описание слоёв

**Административные границы**

- Тип слоя: *полигональный*
- Префикс: *-admin-a*
- Поля OSM: *osm_id*, *name*,*admin_level*,*border_type,source*
- Условие выбора: *boundary='administrative'*

**Административные границы**

- Тип слоя: *линейный*
- Префикс: *-admin-l*
- Поля OSM: *osm_id*, *name*,*admin_level*,*border_type*,*source*
- Условие выбора: *boundary='administrative'*

**Автобусные остановки**

- Тип слоя: *точечный*
- Префикс: *-bus_stop-p*
- Поля OSM: *osm_id*, *name*,*source*
- Условие выбора: *highway='bus_stop'*

**Береговая линия (линии)**

- Тип слоя: *линейный*
- Префикс: *-coastline-l*
- Поля OSM: *osm_id*, *name*, *source*
- Условие выбора: *natural='coastline'*

**Береговая линия** **(полигоны)**

- Тип слоя: *полигональный*
- Префикс: *-coastline-a*
- Поля OSM: *osm_id*, *name,source*
- Условие выбора: *natural='coastline'*

**Водные объекты**

- Тип слоя: *полигональный*
- Префикс: *-water-a*
- Поля OSM: *osm_id, name*, *waterway,landuse,source*
- Условие выбора: *waterway\<\>''* или natural='water'

**Города (точки)**

- Тип слоя: *точечный*

- Префикс: *-city-p*
- Поля OSM: *osm_id, name, place, addr:street, addr:postcode, cladr:code, cladr:name, cladr:suffix, addr:country, addr:region, addr:district,source*
- Условие выбора: *place='city'* или *place='town'* или *place='village'* или *place='hamlet'* или *place='locality'*

**Города (полигоны)**

- Тип слоя: *полигональный*
- Префикс: *-city-a*
- Поля OSM: *osm_id, name, place, addr:street, addr:postcode, cladr:code, cladr:name, cladr:suffix, addr:country, addr:region, addr:district, source*
- Условие выбора: *place='city'* или *place='town'* или *place='village'* или *place='hamlet'* или *place='locality'*

**Дороги**

- Тип слоя: *линейный*
- Префикс: *-roads-l*
- Поля OSM: *name*, *highway*, *oneway*, *railway*, *ref*, *addr:street*, *addr:postcode*, *cladr:code*, *cladr:name*, *cladr:suffix*, *addr:country*, *addr:region*, *addr:district,source*
- Условие выбора: *highway\<\>''*

**Железная дорога**

- Тип слоя: *линейный*
- Префикс: *-railway-l*
- Поля OSM: *osm_id, name, railway, source*
- Условие выбора: *railway\<\>''*

**Здания**

- Тип слоя: *полигональный*
- Префикс: *-buildings-a*
- Поля OSM: *osm_id, addr:street, addr:housenumber, amenity, landuse, name, addr:postcode, cladr:code, cladr:name, cladr:suffix, addr:country, addr:region, addr:district,source*
- Условие выбора: *building\<\>''*

**Землепользование (полигоны)**

- Тип слоя: *полигональный*
- Префикс: *-landuse-a*
- Поля OSM: *osm_id, name,landuse,source*
- Условие выбора: *landuse\<\>''*

**Леса**

- Тип слоя: *полигональный*
- Префикс: *-forest-a*
- Поля OSM: *osm_id, name,source*
- Условие выбора: *landuse='forest'* или *natural='wood'*

**Остановки**

- Тип слоя: *точечный*
- Префикс: *-stops-p*
- Поля OSM: *osm_id,name,railway,highway,aeroway,source,name:ru,alt_name,alt_name:ru"*
- Условие выбора: *railway='station'* или *railway='tram_stop'* или *railway='halt'* или *aeroway='aerodrome'* или *aeroway='helipad'* или *highway='bus_stop'*

**Пожары**

- Тип слоя: *полигональный*
- Префикс: *-fire-a*
- Поля OSM: *osm_id*,*landuse,source,burnt*
- Условие выбора: *burnt\<\>''*

**Развлечения (точки)**

- Тип слоя: *точечный*
- Префикс: *-entertainment-p*
- Поля OSM: *osm_id*, *name,tourism,leisure,sport,source*
- Условие выбора: *tourism\<\>''* или *leisure\<\>''* или *sport\<\>''*

**Развлечения (линии)**

- Тип слоя: *линейный*
- Префикс: *-entertainment-l*
- Поля OSM: *osm_id,name,tourism,leisure,sport,source*
- Условие выбора: *tourism\<\>''* или *leisure\<\>''* или *sport\<\>''*

**Развлечения (полигоны)**

- Тип слоя: *полигональный*
- Префикс: *-entertainment-a*
- Поля OSM: *osm_id, name*
- Условие выбора: *tourism\<\>''* или *leisure\<\>''* или *sport\<\>''*

**Реки**

- Тип слоя: *линейный*
- Префикс: *-rivers-l*
- Поля OSM: *osm_id, name, source*
- Условие выбора: *waterway='river'* или *waterway='stream'* или *natural='water'*

**POI**

- Тип слоя: *точечный*
- Префикс: *-poi-p*
- Поля OSM: *osm_id*, *amenity*, *highway*, *name*, *addr:street*, *addr:postcode*, *cladr:code*, *cladr:name*, *cladr:suffix*, *addr:country*, *addr:region*, *addr:district*,*source*
- Условие выбора: *весь точечный набор данных OSM*
