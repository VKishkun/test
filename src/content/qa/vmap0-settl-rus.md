---
title: 'Русскоязычная база данных по названиям населенных пунктов на основе данных VMap0'
ann: 'Описание набора данных и сами данные для скачивания'
created: 2009-05-27
authors:
  - name: 'Максим Дубинин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2'
forumThread: 3370
---

Это страница результатов [коллективного проекта](/projects/vmap0-trans/populated-coord/) по переводу названий населенных пунктов на основе данных VMap0.

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 О проекте](#О_проекте)
- [2 Авторы перевода](#Авторы_перевода)
- [3 Исходные и проверочные данные](#Исходные_и_проверочные_данные)
- [4 Участие](#Участие)
- [5 Результаты](#Результаты)
  - [5.1 PostGIS](#PostGIS)
- [6 Структура данных](#Структура_данных)

## <a id="О_проекте"></a>О проекте

Цель проекта: создание полностью открытой базы данных по населенным пунктам.

Принцип реализации проекта:

1. Использование только открытых источников. Данные не копируются с других карт и баз данных использующих закрытые источники (например geonames), википедии, в той части где указаны другие источники-карты, готовые подобные слои других, как правило коммерческих, организаций и т.п. ([подробнее](/projects/vmap0-trans/faq/))

Основные этапы проекта:

1. Автоматическая транслитерация с латиницы на русский язык
2. Автоматическое сравнение результата транслитерации с проверочной БД (КЛАДР), если полного совпадения нет, индикация и предложение ближайших похожих.
3. Ручная доводка результатов по блокам, проверка и исправление с использованием проверочных БД
4. Добавление полей из БД КЛАДР и дополнительных полей.

## <a id="Авторы_перевода"></a>Авторы перевода

[Игорь Глушков](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=6700), [Максим Дубинин](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2), [Александра Егорова](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=7451), [Анна Костикова](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=31), [Евгений Никулин](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=7776), [Игорь Поспелов](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=3) (координация), [Денис Рыков](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=6901), [Максим Филобок](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=7706), [Артём Попов](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=7246) (artfwo)

## <a id="Исходные_и_проверочные_данные"></a>Исходные и проверочные данные

В качестве исходных используются два слоя VMap0 на территорию РФ:

- pop-build-a, 6783 пунктов
- pop-miscellaneous-population-p, 4695 пунктов

Базы shape-файлов находятся в кодировке UTF8.

Для проверки информации использовалась [база КЛАДР](http://www.gnivc.ru/downloads/kladr.aspx)и \[cadaster-results.html материалы\] кадастровой оценки земель населенных пунктов.

Подробнее с процессом создания базы можно ознакомиться на [координационной странице](/projects/vmap0-trans/populated-coord/) и списке [ЧаВо](/projects/vmap0-trans/faq/). Генерация региональных покрытий из общего производится [скриптом на питоне](/programs/python/sortbyregions.zip).

## <a id="Участие"></a>Участие

Если вы можете исправить или указать на ошибку в результатах проекта, пожалуйста, выберите один из регионов из результатов и сообщите о предлагаемых исправлениях или пришлите сами исправления. Не забудьте включить идентификатор объекта из поля NewID.

## <a id="Результаты"></a>Результаты

| Регион | Дата | Shape | OSM XML |
| --- | --- | --- | --- |
| Все | 21.07.2009 | [скачать](/data/vmap0-settl-rus/population-gislab.7z) | [скачать](/data/vmap0-settl-rus/population-gislab-osm.7z) |
| Адыгея | 28.06.2009 | [скачать](/data/vmap0-settl-rus/adygeya.7z) | [скачать](/data/vmap0-settl-rus/adygeya-osm.7z) |
| Алтай | 28.06.2009 | [скачать](/data/vmap0-settl-rus/altay.7z) | [скачать](/data/vmap0-settl-rus/altay-osm.7z) |
| Алтайский | 28.06.2009 | [скачать](/data/vmap0-settl-rus/altayskiy.7z) | [скачать](/data/vmap0-settl-rus/altayskiy-osm.7z) |
| Амурская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/amur.7z) | [скачать](/data/vmap0-settl-rus/amur-osm.7z) |
| Архангельская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/arkhan.7z) | [скачать](/data/vmap0-settl-rus/arkhan-osm.7z) |
| Астраханская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/astrakhan.7z) | [скачать](/data/vmap0-settl-rus/astrakhan-osm.7z) |
| Башкортостан | 28.06.2009 | [скачать](/data/vmap0-settl-rus/bashkir.7z) | [скачать](/data/vmap0-settl-rus/bashkir-osm.7z) |
| Белгородская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/belgorod.7z) | [скачать](/data/vmap0-settl-rus/belgorod-osm.7z) |
| Брянская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/bryansk.7z) | [скачать](/data/vmap0-settl-rus/bryansk-osm.7z) |
| Бурятия | 28.06.2009 | [скачать](/data/vmap0-settl-rus/buryat.7z) | [скачать](/data/vmap0-settl-rus/buryat-osm.7z) |
| Владимирская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/vladimir.7z) | [скачать](/data/vmap0-settl-rus/vladimir-osm.7z) |
| Волгоградская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/volgograd.7z) | [скачать](/data/vmap0-settl-rus/volgograd-osm.7z) |
| Вологодская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/vologda.7z) | [скачать](/data/vmap0-settl-rus/vologda-osm.7z) |
| Воронежская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/voronezh.7z) | [скачать](/data/vmap0-settl-rus/voronezh-osm.7z) |
| Дагестан | 28.06.2009 | [скачать](/data/vmap0-settl-rus/dagestan.7z) | [скачать](/data/vmap0-settl-rus/dagestan-osm.7z) |
| Еврейская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/evrey.7z) | [скачать](/data/vmap0-settl-rus/evrey-osm.7z) |
| Забайкальский | 28.06.2009 | [скачать](/data/vmap0-settl-rus/aginsk.7z)[<br> скачать](/data/vmap0-settl-rus/chita.7z) | [скачать](/data/vmap0-settl-rus/aginsk-osm.7z)[<br> скачать](/data/vmap0-settl-rus/chita-osm.7z) |
| Ивановская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/ivanov.7z) | [скачать](/data/vmap0-settl-rus/ivanov-osm.7z) |
| Ингушетия | 28.06.2009 | [скачать](/data/vmap0-settl-rus/ingush.7z) | [скачать](/data/vmap0-settl-rus/ingush-osm.7z) |
| Иркутская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/irkutsk.7z)<br>[скачать](/data/vmap0-settl-rus/ustordyn.7z) | [скачать](/data/vmap0-settl-rus/irkutsk-osm.7z)<br>[скачать](/data/vmap0-settl-rus/ustordyn-osm.7z) |
| Кабардино-Балкарская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/kabardin.7z) | [скачать](/data/vmap0-settl-rus/kabardin-osm.7z) |
| Калининградская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/kalinin.7z) | [скачать](/data/vmap0-settl-rus/kalinin-osm.7z) |
| Калмыкия | 21.07.2009 | [скачать](/data/vmap0-settl-rus/kalmyk.7z) | [скачать](/data/vmap0-settl-rus/kalmyk-osm.7z) |
| Калужская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/kaluzh.7z) | [скачать](/data/vmap0-settl-rus/kaluzh-osm.7z) |
| Камчатский | 28.06.2009 | [скачать](/data/vmap0-settl-rus/kamch.7z) | [скачать](/data/vmap0-settl-rus/kamch-osm.7z) |
| Карачаево-Черкесская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/karach.7z) | [скачать](/data/vmap0-settl-rus/karach-osm.7z) |
| Карелия | 28.06.2009 | [скачать](/data/vmap0-settl-rus/karel.7z) | [скачать](/data/vmap0-settl-rus/karel-osm.7z) |
| Кемеровская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/kemerovo.7z) | [скачать](/data/vmap0-settl-rus/kemerovo-osm.7z) |
| Кировская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/kirov.7z) | [скачать](/data/vmap0-settl-rus/kirov-osm.7z) |
| Коми | 28.06.2009 | [скачать](/data/vmap0-settl-rus/komi.7z) | [скачать](/data/vmap0-settl-rus/komi-osm.7z) |
| Костромская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/kostrom.7z) | [скачать](/data/vmap0-settl-rus/kostrom-osm.7z) |
| Краснодарский | 28.06.2009 | [скачать](/data/vmap0-settl-rus/krasnodar.7z) | [скачать](/data/vmap0-settl-rus/krasnodar-osm.7z) |
| Красноярский | 28.06.2009 | [скачать](/data/vmap0-settl-rus/krasnoyarsk.7z) | [скачать](/data/vmap0-settl-rus/krasnoyarsk-osm.7z) |
| Курганская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/kurgan.7z) | [скачать](/data/vmap0-settl-rus/kurgan-osm.7z) |
| Курская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/kursk.7z) | [скачать](/data/vmap0-settl-rus/kursk-osm.7z) |
| Ленинградская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/leningrad.7z) | [скачать](/data/vmap0-settl-rus/leningrad-osm.7z) |
| Липецкая | 28.06.2009 | [скачать](/data/vmap0-settl-rus/lipetsk.7z) | [скачать](/data/vmap0-settl-rus/lipetsk-osm.7z) |
| Магаданская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/magadan.7z) | [скачать](/data/vmap0-settl-rus/magadan-osm.7z) |
| Марий-Эл | 28.06.2009 | [скачать](/data/vmap0-settl-rus/mariyel.7z) | [скачать](/data/vmap0-settl-rus/mariyel-osm.7z) |
| Москва | 28.06.2009 | [скачать](/data/vmap0-settl-rus/moscow.7z) | [скачать](/data/vmap0-settl-rus/moscow-osm.7z) |
| Московская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/mosobl.7z) | [скачать](/data/vmap0-settl-rus/mosobl-osm.7z) |
| Мордовия | 28.06.2009 | [скачать](/data/vmap0-settl-rus/mordov.7z) | [скачать](/data/vmap0-settl-rus/mordov-osm.7z) |
| Мурманская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/murmansk.7z) | [скачать](/data/vmap0-settl-rus/murmansk-osm.7z) |
| Ненецкий | 28.06.2009 | [скачать](/data/vmap0-settl-rus/nenec.7z) | [скачать](/data/vmap0-settl-rus/nenec-osm.7z) |
| Нижегородская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/nizhegorod.7z) | [скачать](/data/vmap0-settl-rus/nizhegorod-osm.7z) |
| Новгородская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/novgorod.7z) | [скачать](/data/vmap0-settl-rus/novgorod-osm.7z) |
| Новосибирская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/novosib.7z) | [скачать](/data/vmap0-settl-rus/novosib-osm.7z) |
| Омская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/omsk.7z) | [скачать](/data/vmap0-settl-rus/omsk-osm.7z) |
| Оренбургская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/orenburg.7z) | [скачать](/data/vmap0-settl-rus/orenburg-osm.7z) |
| Орловская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/orlovsk.7z) | [скачать](/data/vmap0-settl-rus/orlovsk-osm.7z) |
| Пензенская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/penz.7z) | [скачать](/data/vmap0-settl-rus/penz-osm.7z) |
| Пермский | 28.06.2009 | [скачать](/data/vmap0-settl-rus/perm.7z) | [скачать](/data/vmap0-settl-rus/perm-osm.7z) |
| Приморский | 28.06.2009 | [скачать](/data/vmap0-settl-rus/prim.7z) | [скачать](/data/vmap0-settl-rus/prim-osm.7z) |
| Псковская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/pskov.7z) | [скачать](/data/vmap0-settl-rus/pskov-osm.7z) |
| Ростовская | 28.06.2009 | [ссылка](/data/vmap0-settl-rus/rostov.7z) | [ссылка](/data/vmap0-settl-rus/rostov-osm.7z) |
| Рязанская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/ryazan.7z) | [скачать](/data/vmap0-settl-rus/ryazan-osm.7z) |
| Самарская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/samar.7z) | [скачать](/data/vmap0-settl-rus/samar-osm.7z) |
| Санкт-Петербург | 28.06.2009 | [скачать](/data/vmap0-settl-rus/st_peterburg.7z) | [скачать](/data/vmap0-settl-rus/st_peterburg-osm.7z) |
| Саратовская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/saratov.7z) | [скачать](/data/vmap0-settl-rus/saratov-osm.7z) |
| Саха (Якутия) | 28.06.2009 | [скачать](/data/vmap0-settl-rus/yakut.7z) | [скачать](/data/vmap0-settl-rus/yakut-osm.7z) |
| Сахалинская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/sakhalin.7z) | [скачать](/data/vmap0-settl-rus/sakhalin-osm.7z) |
| Свердловская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/sverdl.7z) | [скачать](/data/vmap0-settl-rus/sverdl-osm.7z) |
| Северная Осетия - Алания | 28.06.2009 | [скачать](/data/vmap0-settl-rus/osetiya.7z) | [скачать](/data/vmap0-settl-rus/osetiya-osm.7z) |
| Смоленская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/smol.7z) | [скачать](/data/vmap0-settl-rus/smol-osm.7z) |
| Ставропольский | 28.06.2009 | [скачать](/data/vmap0-settl-rus/stavrop.7z) | [скачать](/data/vmap0-settl-rus/stavrop-osm.7z) |
| Тамбовская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/tambov.7z) | [скачать](/data/vmap0-settl-rus/tambov-osm.7z) |
| Тверская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/tver.7z) | [скачать](/data/vmap0-settl-rus/tver-osm.7z) |
| Татарстан | 28.06.2009 | [скачать](/data/vmap0-settl-rus/tatar.7z) | [скачать](/data/vmap0-settl-rus/tatar-osm.7z) |
| Томская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/tomsk.7z) | [скачать](/data/vmap0-settl-rus/tomsk-osm.7z) |
| Тульская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/tul.7z) | [скачать](/data/vmap0-settl-rus/tul-osm.7z) |
| Тыва (Тува) | 28.06.2009 | [скачать](/data/vmap0-settl-rus/tyva.7z) | [скачать](/data/vmap0-settl-rus/tyva-osm.7z) |
| Тюменская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/tumen.7z) | [скачать](/data/vmap0-settl-rus/tumen-osm.7z) |
| Удмуртская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/udmurt.7z) | [скачать](/data/vmap0-settl-rus/udmurt-osm.7z) |
| Ульяновская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/ulyan.7z) | [скачать](/data/vmap0-settl-rus/ulyan-osm.7z) |
| Хабаровский | 28.06.2009 | [скачать](/data/vmap0-settl-rus/khabar.7z) | [скачать](/data/vmap0-settl-rus/khabar-osm.7z) |
| Хакасия | 28.06.2009 | [скачать](/data/vmap0-settl-rus/khakas.7z) | [скачать](/data/vmap0-settl-rus/khakas-osm.7z) |
| Ханты-Мансийский | 28.06.2009 | [скачать](/data/vmap0-settl-rus/khanty.7z) | [скачать](/data/vmap0-settl-rus/khanty-osm.7z) |
| Челябинская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/chel.7z) | [скачать](/data/vmap0-settl-rus/chel-osm.7z) |
| Чеченская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/chechen.7z) | [скачать](/data/vmap0-settl-rus/chechen-osm.7z) |
| Чувашская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/chuvash.7z) | [скачать](/data/vmap0-settl-rus/chuvash-osm.7z) |
| Чукотский | 28.06.2009 | [скачать](/data/vmap0-settl-rus/chukot.7z) | [скачать](/data/vmap0-settl-rus/chukot-osm.7z) |
| Ямало-Ненецкий | 28.06.2009 | [скачать](/data/vmap0-settl-rus/yamal.7z) | [скачать](/data/vmap0-settl-rus/yamal-osm.7z) |
| Ярославская | 28.06.2009 | [скачать](/data/vmap0-settl-rus/yarosl.7z) | [скачать](/data/vmap0-settl-rus/yarosl-osm.7z) |

Данные упакованы архиватором [7z](http://7-zip.org). Если вам нужны только таблицы с названием и координатами, используйте файл DBF из данных.

### <a id="PostGIS"></a>PostGIS

Загрузить слои населенных пунктов можно также из базы данных PostGIS: сервер: gis-lab.info, БД: gen, имя/пароль: guest/guest, слои: vmap0-populated\* (\[openbase.html подробнее\]).

## <a id="Структура_данных"></a>Структура данных

Атрибутивная информация содержит следующие поля (через косую черту - название поля в точечном слое):

**Оригинальные поля из VMap0:**

- **Nam/Txt2** – оригинальное англоязычное название пункта из VMap0.

**Поля из КЛАДР:**

- **Subject, Rayon** – субъект и административный район субъекта РФ. Берется из БД КЛАДР после точной идентификации объекта. Частично заполнено для уникальных названий со 100% совпадением с уникальным названием в БД КЛАДР.
- **Тype** – тип населенного пункта. Берется из БД КЛАДР после точной идентификации объекта.
- **Name** - название НП по КЛАДР
- **Code** - код КЛАДР
- **Index** - почтовый индекс
- **Ocatd** - код ОКАТО

**Поля добавленные в процессе работы:**

- **Comment** – комментарии, если достоверно известно, что населенный пункт на данный момент не существует, пункт не найден в КЛАДР (НК), неверный район (НР), неверное название в источнике (НТ), другая дополнительная информация.
- **Source** - источник проверочной информации на базе которой было принято решение о названии.
- **Result** - результирующее рускоязычное название НП (регистр - верхний).
- **Lat, Long** - координаты точки или центра полигона, широта/долгота в СК WGS84

**Ссылки по теме**

- [Часто задаваемые вопросы по проекту](/projects/vmap0-trans/faq/)
- [Русскоязычная база данных по названиям населенных пунктов на основе данных VMap0](/qa/vmap0-settl-rus/)
