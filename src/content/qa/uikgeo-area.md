---
title: 'Создаем карту границ участков избирательных комиссий Москвы из открытых данных'
ann: 'Шаги для создания карты границ участков'
created: 2013-09-04
authors:
  - name: 'Максим Дубинин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2'
forumThread: 14644
---

В разных уголках нашей страны, а иногда и целиком по все стране иногда проводятся выборы разных уровней. По закону, количество избирателей на участок не должно быть больше 3000, поэтому вся страна или область разбивается на участки. Люди проживающие на территории участка голосуют на избирательном участке - месте голосования. В виде открытых геоданных, за редким исключением некоторых регионов, государство данные об участках и их границах не распространяет, границы доступны только в виде описаний. Если местоположения мест голосований еще можно [собрать](http://uikgeo.gis-lab.info), с участками количество работы по самостоятельной их отрисовке возрастает минимум на порядок. Поэтому имеет смысл попробовать применить автоматизацию.

Эта статья иллюстрирует некоторые, достаточно простые подходы для создания карты участков в границах г. Москвы (исключаю присоединенные территории Новой Москвы). Статья может рассматриваться как иллюстрация применения географического анализа для решения более-менее конкретной задачи. Используя данные, ссылки на которые приведены, можно всё воспроизвести самостоятельно.

Забегая вперед хочется сказать, что существующие наборы данных неадекватны для решения этой задачи и результат неудовлетворителен. Но лучше хоть какая-то попытка, чем никакой.

Спасибо Сергею Шпилькину, что еще раз напомнил о том, что это стоит попробовать сделать и Виктору Олайя за помощь с Sextante и быстрый багфикс в нем. Опенсорс FTW!

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Основная идея](#Основная_идея)
- [2 Исходные данные](#Исходные_данные)
- [3 Используемое ПО](#Используемое_ПО)
- [4 Получение и подготовка данных](#Получение_и_подготовка_данных)
  - [4.1 Границы АТД](#Границы_АТД)
  - [4.2 База адресов](#База_адресов)
- [5 Геообработка](#Геообработка)
- [6 Автоматизация](#Автоматизация)
- [7 Результат](#Результат)
- [8 Почему получилось плохо](#Почему_получилось_плохо)

## <a id="Основная_идея"></a>Основная идея

Границы избирательных участков можно восстановить зная причисленные к ним адреса.

## <a id="Исходные_данные"></a>Исходные данные

Границы административно-территориального деления г. Москва (источник - [GIS-Lab](/qa/osm-adm/))

Адреса причисленные к избирательным участкам (источник - сервис "Поиск места голосования" [Мосгоризбиркома](http://mosgorizbirkom.ru/web/guest/searchuik)). Используется выгрузка из ресурса на 29 августа 2013 г.

Картографические данные - [OpenStreetMap](http://osm.org.ru).

## <a id="Используемое_ПО"></a>Используемое ПО

Будем использовать только открытое программное обеспечение.

Нам понадобится:

- Python - программирование скриптов для получения данных с МГИКа и пакетного геокодирования.
- QGIS/Sextante - геообработка, визуализация.

## <a id="Получение_и_подготовка_данных"></a>Получение и подготовка данных

### <a id="Границы_АТД"></a>Границы АТД

Скачаем [стабильную версию](/data/yav/adm/stable/adm8_municipal.7z) внутригородских муниципальных образований Москвы и Санкт-Петербурга. Удалим все что относится к Санкт-Петербургу, так как нас в данном случае он не интересует. Для этого откроем слой данных в QGIS, выделим и удалим объекты относящиеся к СПб.

Нам нужны эти границы, так как участки создаются в границах районов Москвы.

<div class="thumb tnone"><div class="thumbinner" style="width:402px;"><a href="/images/wiki/uikgeo-area/Uik-area-map-01.png" class="image"><img alt="" src="/images/wiki/uikgeo-area/Uik-area-map-01.png" decoding="async" width="400" height="306" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/uikgeo-area/Uik-area-map-01.png" class="internal" title="Увеличить"></a></div>Границы муниципальных образований Москвы (без Новой Москвы)</div></div></div>

### <a id="База_адресов"></a>База адресов

Наша задача - получить все адреса домов и привязанный к ним номер УИКа.

Этап 1 - скачаем всю базу адресов МГИК.

Это можно сделать используя специальный скрипт на Python ([исходник](https://github.com/simgislab/mgik/blob/master/get_mgik_addresses.py)). Скрипт работает очень просто, обходит весь сервис МГИКа по поиску УИКов по адресу и складывает все найденные данные в CSV файл. Для запуска скрипта нужен чистый питон 2.7.x и пакет BeautifulSoup.

Пример фрагмента результата после скачивания:

<div class="thumb tnone"><div class="thumbinner" style="width:752px;"><a href="/images/wiki/uikgeo-area/Uik-area-map-02.png" class="image"><img alt="" src="/images/wiki/uikgeo-area/Uik-area-map-02.png" decoding="async" width="750" height="188" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/uikgeo-area/Uik-area-map-02.png" class="internal" title="Увеличить"></a></div>Таблица адресов МГИК</div></div></div>

В результате присутствуют важные для нас поля:

- UIK_ID - номер УИКа
- LVL1 - уровень 1 адреса: название нас.пункта или улицы
- LVL2 - уровень 2 адреса: название улицы если есть и нас.пункт
- LVL3 - уровень 3 адреса: номер дома

[Скачать исходную таблицу](/data/uik_geo/mgik_addr_all_20130828.zip) (CSV)

Этап 2 - подготовим адреса

Путем простых операций в табличном процессоре, превратим таблицу в подходящую для геокодирования, для этого нужно сделать чтобы адрес был в одной ячейке, это сделает простой CONCATENATE:

<div class="thumb tnone"><div class="thumbinner" style="width:752px;"><a href="/images/wiki/uikgeo-area/Uik-area-map-03.png" class="image"><img alt="" src="/images/wiki/uikgeo-area/Uik-area-map-03.png" decoding="async" width="750" height="177" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/uikgeo-area/Uik-area-map-03.png" class="internal" title="Увеличить"></a></div>Таблица адресов МГИК</div></div></div>

Кроме всяких служебных полей, нужных для правильной работы скриптов по геокодированию, добавились важные поля:

- ADDR - слитый адрес
- ADDR_V - результат очистки, поиском-заменой убраны лишние запятые и т.п.

Таблица готова к геокодированию.

[Скачать обработанную таблицу](/data/uik_geo/mgik_addr_all_20130828_geocode.zip) (CSV)

Этап 3 - геокодируем

Скрипты для геокодирования можно скачать [здесь](https://github.com/simgislab/osm-geocode). Это тоже питон использующий бэкэнд OpenStreetMap.ru для геокодирования.

[Скачать результат геокодирования](/data/uik_geo/mgik_addr_all_20130828_process.zip)

На карте эти адреса будут выглядеть вот так:

<div class="thumb tnone"><div class="thumbinner" style="width:552px;"><a href="/images/wiki/uikgeo-area/Uik-area-map-04.png" class="image"><img alt="" src="/images/wiki/uikgeo-area/Uik-area-map-04.png" decoding="async" width="550" height="421" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/uikgeo-area/Uik-area-map-04.png" class="internal" title="Увеличить"></a></div>Геокодированные адреса на карте районов</div></div></div>

Нам понадобится еще несколько шагов, чтобы подготовить только те данные, которые нам нужны:

Этап 4 - удалим всё, что не в старой Москве

Для этого в QGIS выполним Вектор/Выборка/Пространственная выборка и выделим все точки попадающие в границы нашей Москвы. После выборки - инвертируем ее и удалим все что выделилось (вне границ Москвы).

Этап 5 - удалим все районы Москвы без точек

С помощью того же инструмента проведем и обратную операцию, выбрав и удалив все районы в которые не попало ни одной точки.

<div class="thumb tnone"><div class="thumbinner" style="width:552px;"><a href="/images/wiki/uikgeo-area/Uik-area-map-05.png" class="image"><img alt="" src="/images/wiki/uikgeo-area/Uik-area-map-05.png" decoding="async" width="550" height="421" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/uikgeo-area/Uik-area-map-05.png" class="internal" title="Увеличить"></a></div>Оставшиеся точки и районы</div></div></div>

Этап 6 - привяжем точки к районам

У нас каждой точке адреса соответствует УИК, а нам нужно, чтобы еще у них был и район (для чего - увидим позже). Поэтому в QGIS делаем Вектор/Управление данными/Объединение атрибутов по районам. После этой операции, каждая точка получит все атрибуты того полигона района, который ей нужен. Визульно точки не изменятся, просто добавятся новое поле с кодом ОКАТО из слоёв АТД.

Этап 7 - удалим плохие точки Удалим все точки, уровень точки геокодирования которых ниже чем Дом, т.е. эти точки привязались к улице или населенному пункту. Для нашего метода это абсолютно неприемлемо, поэтому мы их лучше удалим. Проще всего это сделать через таблицу атрибутов, где сделать выборку g_status != "building" и удалить выделенное.

Из 55 тыс адресов у нас останется около 21 тысячи.

[Скачать очищенный набор геокодированных точек адресов](/data/uik_geo/mgik_addr_all_20130828_geocode_clean.zip) (ESRI Shape)

Этап 8 - разбивка по ОКАТО Это последний этап подготовки. Теперь у нас есть точки и полигоны и у всех объектов, помимо прочих значений в таблице атрибутов, есть код ОКАТО, который их объединяет. Разобьем эти два слоя на множество производных слоёв. Каждый из производных будет представлять один код ОКАТО.

В QGIS: Вектор/Управление данными/Разбить векторный слой Разбиваем по полю OKATO_CODE. Рекомендую сложить результирующие точки и полигоны в отдельные папки, которые предварительно нужно создать. После окончания разбивки, нужно переименовать все файлы так, чтобы в названии остался только код ОКАТО. В результате количество файлов точек и полигонов должно точно совпадать.

Наши базы адресов и АТД готовы, займемся геообработкой.

## <a id="Геообработка"></a>Геообработка

Теперь наша задача следующая, произвести с каждой парой точки (адреса) - полигон (граница района) следующие операции.

1. Рассчитать географический охват полигона
2. Построить полигоны Вороного по точкам в границах рассчитанного охвата
3. Обрезать получившиеся полигоны Вороного по границе района
4. Растворить границы между полигонами с одинаковым номером УИКа.

На примере Щукино в картинках:

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/uikgeo-area/Uik-area-map-06.png" class="image"><img alt="" src="/images/wiki/uikgeo-area/Uik-area-map-06.png" decoding="async" width="600" height="292" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/uikgeo-area/Uik-area-map-06.png" class="internal" title="Увеличить"></a></div>Исходно: адреса и граница района</div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/uikgeo-area/Uik-area-map-07.png" class="image"><img alt="" src="/images/wiki/uikgeo-area/Uik-area-map-07.png" decoding="async" width="700" height="341" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/uikgeo-area/Uik-area-map-07.png" class="internal" title="Увеличить"></a></div>Полигоны Вороного по адресам в пределах охвата границы района</div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/uikgeo-area/Uik-area-map-08.png" class="image"><img alt="" src="/images/wiki/uikgeo-area/Uik-area-map-08.png" decoding="async" width="700" height="343" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/uikgeo-area/Uik-area-map-08.png" class="internal" title="Увеличить"></a></div>Обрезка полигонов по граница района</div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/uikgeo-area/Uik-area-map-09.png" class="image"><img alt="" src="/images/wiki/uikgeo-area/Uik-area-map-09.png" decoding="async" width="700" height="346" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/uikgeo-area/Uik-area-map-09.png" class="internal" title="Увеличить"></a></div>Слияние полигонов относящихся к одному УИКу</div></div></div>

## <a id="Автоматизация"></a>Автоматизация

Понятно, что вручную нам это повторять для всех районов не хочется, поэтому будем автоматизировать процесс выше с помощью Sextante. Sextante - это набор модулей для геообработки и среда для удобного объединения этих модулей в последовательности (модели). Он доступен из коробки если у вас одна из последних версий QGIS.

Модель будет выглядеть следующим образом:

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/uikgeo-area/Uik-area-map-10.png" class="image"><img alt="" src="/images/wiki/uikgeo-area/Uik-area-map-10.png" decoding="async" width="700" height="334" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/uikgeo-area/Uik-area-map-10.png" class="internal" title="Увеличить"></a></div>Модель геообработки Sextante</div></div></div>

Запускать модель будет в пакетном режиме и добавим ей в качестве аргументов все наши точки и полигоны.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/uikgeo-area/Uik-area-map-11.png" class="image"><img alt="" src="/images/wiki/uikgeo-area/Uik-area-map-11.png" decoding="async" width="700" height="462" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/uikgeo-area/Uik-area-map-11.png" class="internal" title="Увеличить"></a></div>Параметры модели</div></div></div>

После выполнения, останется только сделать Вектор/Управление данными/Объединение shape-файлов, чтобы получить единый слой границ участков по г. Москва.

[Скачать готовую модель](/data/uik_geo/gerry.model) (Sextante model)

## <a id="Результат"></a>Результат

После некоторой раскраски выглядеть в районе Щукино это будет примерно вот так:

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/uikgeo-area/Uik-area-map-12.png" class="image"><img alt="" src="/images/wiki/uikgeo-area/Uik-area-map-12.png" decoding="async" width="700" height="533" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/uikgeo-area/Uik-area-map-12.png" class="internal" title="Увеличить"></a></div>Результат. Фиолетовым - границы районов, точки - геокодированные адреса, черным - границы расчетных участков.</div></div></div>

Можно видеть, что некоторые полигоны получили номер -1, это связано с тем, что ряд адресов (и соответственно точек на карте им соответствующим) на момент написания статьи не имел связанного с ним УИКа (например: "город Москва, Яузская аллея, дом 2"). Таким точкам присваивался номер УИКа -1 и соответственно образовывался полигон.

Границы участков нарисованные управой выглядят следующим образом:

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/uikgeo-area/Razmechenie_golosa_b.jpg" class="image"><img alt="" src="/images/wiki/uikgeo-area/Razmechenie_golosa_b.jpg" decoding="async" width="700" height="643" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/uikgeo-area/Razmechenie_golosa_b.jpg" class="internal" title="Увеличить"></a></div>Размещение участковых комиссий и мест голосования <a rel="nofollow" class="external text" href="http://schukino-rajon.ru/?tabid=81">с сайта управы</a></div></div></div>

[Скачать границы расчетных участков](/data/uik_geo/uchastki.zip) (ESRI Shape)

## <a id="Почему_получилось_плохо"></a>Почему получилось плохо

Результат довольно плохо соответствует подобным картам, которые рисуются вручную и на то есть несколько причин.

1. Это практически полностью автоматический алгоритм не ведающий красивых границ, но зато он математически точен.
2. Качество исходных данных - ниже среднего, потому что геокодирована примерно половина точек. 33% вины на OpenStreetMap - нет геоданных, 33% вины на геокодере - не нашел адреса, хотя они есть, 33% вины на МГИК - плохо структурированные и неправильные адреса, масса отсутствующих домов и адресов которые не приписаны к УИКу. Точные вклады каждого из компонентов в результат оценить сложно, это примерная оценка.
3. Не учтены промзоны, леса, парки, вода.

Очевидно, что улучшить результат можно засчет:

- улучшения карты - нужно продолжать вносить данные в ОСМ, а попросту - рисовать карту
- улучшения геокодера, есть много ситуаций когда он мог бы сработать лучше
- убеждения МГИК и улучшения охвата описаниями всех домов, которые в участки почему-то не попали.
