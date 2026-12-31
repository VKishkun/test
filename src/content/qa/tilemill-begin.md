---
title: 'Начало работы с TileMill'
ann: 'Быстрое введение в TileMill, создание и публикация своих карт в Интернет'
created: 2012-08-17
authors:
  - name: 'Максим Дубинин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2'
forumThread: 11454
---

TileMill - еще одно свободное средство для создания карт с некоторыми особенностями.

Это описание - расширенное пособие по началу работы с TileMill аналогичное курсу с [официального сайта](http://mapbox.com/tilemill/docs/crashcourse/introduction/) разработчиков программы, компании Mapbox.

Все материалы достаточные для повторения всех шагов этой статьи можно скачать [здесь](/other/geosample-tilemill-data.7z) (данные основаны на проекте [Geosample](/qa/geosample/)), результирующий проект - [здесь](/other/geosample-tilemill.7z).

В этой статье мы разберем следующие шаги:

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Установка TileMill](#Установка_TileMill)
- [2 Создание проекта](#Создание_проекта)
- [3 Файловое устройство проекта](#Файловое_устройство_проекта)
- [4 Импорт данных](#Импорт_данных)
- [5 Настройка условных обозначений - единое условное обозначение](#Настройка_условных_обозначений_-_единое_условное_обозначение)
  - [5.1 Помощь с CartoCSS](#Помощь_с_CartoCSS)
  - [5.2 Работа с цветом](#Работа_с_цветом)
- [6 Работа с атрибутивной информацией](#Работа_с_атрибутивной_информацией)
- [7 Настройка условных обозначений - уникальный символ](#Настройка_условных_обозначений_-_уникальный_символ)
- [8 Всплывающие подписи](#Всплывающие_подписи)
- [9 Экспорт проекта](#Экспорт_проекта)
- [10 Публикация карты в Интернет](#Публикация_карты_в_Интернет)

## <a id="Установка_TileMill"></a>Установка TileMill

Установщик TileMill существует для ОС Windows (XP, 7, 8), OSX и Ubuntu.

Для работы с программой необходимо подключение к интернет.

В этой статье приводится пример работы с TileMill версии 0.9.1 в ОС Windows 7. Скачать установочную версию программы для этой ОС можно по [ссылке](http://github.com/downloads/mapbox/tilemill/TileMill-v0.9.1-Setup.exe).

## <a id="Создание_проекта"></a>Создание проекта

Как и в других TileMill оперирует проектами, главное окно программы представляет собой менеджер проектов. Проекты отсортированы по названию. Создадим новый проект.

<div class="thumb tnone"><div class="thumbinner" style="width:752px;"><a href="/images/wiki/tilemill-begin/Tilemill-01.png" class="image"><img alt="" src="/images/wiki/tilemill-begin/Tilemill-01.png" decoding="async" width="750" height="375" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/tilemill-begin/Tilemill-01.png" class="internal" title="Увеличить"></a></div>Окно начала работы</div></div></div>

Зададим название проекта, имя файла с результирующими тайлами и описание.

<div class="thumb tnone"><div class="thumbinner" style="width:752px;"><a href="/images/wiki/tilemill-begin/Tilemill-02.png" class="image"><img alt="" src="/images/wiki/tilemill-begin/Tilemill-02.png" decoding="async" width="750" height="400" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/tilemill-begin/Tilemill-02.png" class="internal" title="Увеличить"></a></div>Создание нового проекта</div></div></div>

В результате этой операции будет создан новый проект, имеющий базовую подложку из границ стран, суши и моря (слой countries), центрированную на координатах 0,0. Вся дальнейшая работа над картой проходит в окне проекта.

<div class="thumb tnone"><div class="thumbinner" style="width:752px;"><a href="/images/wiki/tilemill-begin/Tilemill-03.png" class="image"><img alt="" src="/images/wiki/tilemill-begin/Tilemill-03.png" decoding="async" width="750" height="400" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/tilemill-begin/Tilemill-03.png" class="internal" title="Увеличить"></a></div>Вид созданного проекта по умолчанию</div></div></div>

## <a id="Файловое_устройство_проекта"></a>Файловое устройство проекта

Каждый проект TileMill размещается в своей папке, названной так, как называется проект. Все они располагаются в папке c:\\Users\\User\\Documents\\MapBox\\project\\, User - имя пользователя в операционной системе.

Файл проекта называется `project.mml` и представляет собой файл Json с примерно следующим содержанием (фрагмент):

```javascript
{
  "bounds": [
    -180,
    -85.05112877980659,
    180,
    85.05112877980659
  ],
  "center": [
    0,
    0,
    2
  ],
  "format": "png",
  "interactivity": false,
  "minzoom": 0,
  "maxzoom": 22,
  "srs": "+proj=merc +a=6378137 +b=6378137 +lat_ts=0.0 +lon_0=0.0 +x_0=0.0 +y_0=0.0 +k=1.0 +units=m +nadgrids=@null +wktext +no_defs +over",
  "Stylesheet": [
    "style.mss"
  ],
...
```

Файлы стили располагаются там же, по умолчанию файл называется `style.mss`.

Для данных каждого слоя в папке проекта создается свой подпапка и в нее копируются все данные.

## <a id="Импорт_данных"></a>Импорт данных

TileMill поддерживает импорт следующих форматов данных:

- CSV
- ESRI Shape
- GeoJSON
- GeoTIFF
- SQLite
- PostGIS

Чтобы добавить слой, в окне проекта, нажмите на кнопку управления слоями и нажмите на Add layer,

<div class="thumb tnone"><div class="thumbinner" style="width:752px;"><a href="/images/wiki/tilemill-begin/Tilemill-04.png" class="image"><img alt="" src="/images/wiki/tilemill-begin/Tilemill-04.png" decoding="async" width="750" height="400" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/tilemill-begin/Tilemill-04.png" class="internal" title="Увеличить"></a></div>Добавление слоя</div></div></div>

Добавим слой границ областей из [Geosample](/qa/geosample/). После того как данные скачаны и распакованы, в диалоге добавления слоя нужно просто найти слой в дереве каталогов и нажать "done".

<div class="thumb tnone"><div class="thumbinner" style="width:752px;"><a href="/images/wiki/tilemill-begin/Tilemill-05.png" class="image"><img alt="" src="/images/wiki/tilemill-begin/Tilemill-05.png" decoding="async" width="750" height="400" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/tilemill-begin/Tilemill-05.png" class="internal" title="Увеличить"></a></div>Добавление слоя</div></div></div>

Введем имя слоя, так, как оно будет отображаться в дереве слоев: "admin".

Нажмем Save & Style. Слой будет добавлен на карту с условными обозначениями по умолчанию. Если нажать просто Save, то слой будет добавлен, но условные обозначения прописаны не будут и соответственно виден на карте он не будет пока они не будут заданы.

Внимание: после добавления данных, охват карты не будет автоматически изменен, т.е. добавленный слой может понадобится найти вручную. Для этого используйте инструменты навигации.

<div class="thumb tnone"><div class="thumbinner" style="width:752px;"><a href="/images/wiki/tilemill-begin/Tilemill-06.png" class="image"><img alt="" src="/images/wiki/tilemill-begin/Tilemill-06.png" decoding="async" width="750" height="429" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/tilemill-begin/Tilemill-06.png" class="internal" title="Увеличить"></a></div>Результат добавления слоя</div></div></div>

## <a id="Настройка_условных_обозначений_-_единое_условное_обозначение"></a>Настройка условных обозначений - единое условное обозначение

В отличие от "классического" ПО ГИС, TileMill не имеет развитых визуальных средств создания и настройки условных обозначений. Вся эта функциональность возложена на [CartoCSS](http://mapbox.com/carto) - специальный CSS-подобный язык описания условных обозначений.

Если при добавлении слоя вы нажали Save & Style, то для слоя admin должно появиться следующее описание:

```css
#admin {
  line-color:#594;
  line-width:0.5;
  polygon-opacity:1;
  polygon-fill:#ae8;
}
```

Разберем эту запись.

Сначала указывается название слоя с решеткой и контейнер в фигурных скобках, в котором указываются остальные настройки `#admin {}`. Каждая настройка представляет собой пару название:значение. Описание конкретной настройки завершается точкой с запятой.

По строкам:

```css
line-color:#594;
```

Цвет линии.

```css
line-width:0.5;
```

Толщина линии.

```css
polygon-opacity:1
```

Непрозрачность.

```css
polygon-fill:#ae8;
```

Цвет заливки полигонов.

Так, чтобы сделать линию пунктирной, добавим следующую настройку:

```css
line-dasharray:5,5;
```

После изменения описания настроек, для того, чтобы изменения вступили в силу, нужно нажимать Save.

### <a id="Помощь_с_CartoCSS"></a>Помощь с CartoCSS

Главным ресурсом объясняющим как создать то или иное условное обозначение с помощью CartoCSS является [справочник по языку](http://mapbox.com/carto/latest.html). Он также интегрирован в TileMill, чтобы его вызвать, нужно нажать на {}.

<div class="thumb tnone"><div class="thumbinner" style="width:752px;"><a href="/images/wiki/tilemill-begin/Tilemill-07.png" class="image"><img alt="" src="/images/wiki/tilemill-begin/Tilemill-07.png" decoding="async" width="750" height="429" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/tilemill-begin/Tilemill-07.png" class="internal" title="Увеличить"></a></div>Встроенный справочник по CartoCSS</div></div></div>

### <a id="Работа_с_цветом"></a>Работа с цветом

Существует два способа изменить цвет в той или иной настройке. Первый, напрямую ввести шестнадцатиричный код цвета в настройку. TileMill поддерживает несколько способов ввода значения цвета. Например:

```css
line-color: #ff0;
line-color: #ffff00;
line-color: rgb(255, 255, 0);
line-color: rgba(255, 255, 0, 1);
line-color: hsl(100, 50%, 50%);
line-color: yellow;
```

Второй, более интерактивный, воспользоваться панелью цветов.

Все уникальные цвета, использованные в проекте, в порядке использования внем (сверху вниз) добавляются в панель цветов, располагающуюся под кодом условных обозначений карты. Таким образом, для изменения цвета, достаточно найти его плашку, щелкнуть по ней и выбрать другой из окна цветов.

<div class="thumb tnone"><div class="thumbinner" style="width:752px;"><a href="/images/wiki/tilemill-begin/Tilemill-08.png" class="image"><img alt="" src="/images/wiki/tilemill-begin/Tilemill-08.png" decoding="async" width="750" height="427" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/tilemill-begin/Tilemill-08.png" class="internal" title="Увеличить"></a></div>Выбор цвета с помощью панели цветов и селектора</div></div></div>

Такой подход может внести некоторые неудобства. Например, у вас на карте определенный цвет может использоваться 2 и более раз в различных настройках. Замена этого значения на другое приведет к замене всех его включений, что может оказаться неприятным сюрпризом.

## <a id="Работа_с_атрибутивной_информацией"></a>Работа с атрибутивной информацией

Добавим еще один слой: poi.shp, нажмем Save & Style. Для загруженных слоев можно просмотреть информацию хранящуюся в их атрибутивной таблице. Для этого, откроем список слоёв и нажмем на значек увеличительного стекла:

<div class="thumb tnone"><div class="thumbinner" style="width:752px;"><a href="/images/wiki/tilemill-begin/Tilemill-09.png" class="image"><img alt="" src="/images/wiki/tilemill-begin/Tilemill-09.png" decoding="async" width="750" height="432" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/tilemill-begin/Tilemill-09.png" class="internal" title="Увеличить"></a></div>Открываем атрибутивную таблицу слоя</div></div></div>

откроется атрибутивная таблица.

<div class="thumb tnone"><div class="thumbinner" style="width:752px;"><a href="/images/wiki/tilemill-begin/Tilemill-10.png" class="image"><img alt="" src="/images/wiki/tilemill-begin/Tilemill-10.png" decoding="async" width="750" height="432" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/tilemill-begin/Tilemill-10.png" class="internal" title="Увеличить"></a></div>Атрибутивная таблицу слоя</div></div></div>

TileMill некорректно отображает атрибутивную информацию в кодировке CP1251, поэтому, если вы хотите работать с атрибутивной информацией, предварительно переведите таблицы в UTF-8.

## <a id="Настройка_условных_обозначений_-_уникальный_символ"></a>Настройка условных обозначений - уникальный символ

Все объекты слоя могут отображаться с помощью общего стиля и стиль может быть настроен для каждого типа объектов по-отдельности.

Тип объекта определяется по тем данным, которые содержатся для него в атрибутивной таблице.

Как мы могли видеть выше, в таблице атрибутов слоя в поле CATEGORY есть объекты для которых значится "Авто" (заправки, мастерские и т.д.) и "Еда и напитки". Если мы хотим, чтобы они отображались по разному, нам нужно будет создать стиль для каждого типа объектов отдельно. Например так:

```css
#poi {
  [CATEGORY = "Еда и напитки"] { marker-fill:#f45; marker-allow-overlap:true;}
  [CATEGORY = "Авто"] { marker-fill:#ccc; marker-allow-overlap:true;}
}
```

Такая конструкция скажет какой стиль присвоить каждой точке. Выглядеть результат будет так:

<div class="thumb tnone"><div class="thumbinner" style="width:752px;"><a href="/images/wiki/tilemill-begin/Tilemill-11.png" class="image"><img alt="" src="/images/wiki/tilemill-begin/Tilemill-11.png" decoding="async" width="750" height="432" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/tilemill-begin/Tilemill-11.png" class="internal" title="Увеличить"></a></div>Слой точек с легендой типа "уникальное значение"</div></div></div>

## <a id="Всплывающие_подписи"></a>Всплывающие подписи

Всплывающие подписи (tooltip) позволяют карте стать более интерактивной. Подписи появляются при наведении на один из объектов слоя. Включены всплывающие подписи могут быть только для одного слоя одновременно.

Чтобы настроить подписи:

1. нажмите на кнопку с рукой
2. перейдите на закладку Teaser
3. выберите слой - появится список всех доступных полей в виде тегов Mustache
4. введите выражение, определяющее, как эти теги будут выводиться во всплывающей подписи, например:

```
{{{TYPE}}} "{{{NAME}}}"
```

<div class="thumb tnone"><div class="thumbinner" style="width:752px;"><a href="/images/wiki/tilemill-begin/Tilemill-13.png" class="image"><img alt="" src="/images/wiki/tilemill-begin/Tilemill-13.png" decoding="async" width="750" height="414" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/tilemill-begin/Tilemill-13.png" class="internal" title="Увеличить"></a></div>Настройка всплывающих подсказок</div></div></div>

Нажмите Save, если все сделано правильно, при наведении на объект слоя будет выводиться подсказка.

<div class="thumb tnone"><div class="thumbinner" style="width:752px;"><a href="/images/wiki/tilemill-begin/Tilemill-12.png" class="image"><img alt="" src="/images/wiki/tilemill-begin/Tilemill-12.png" decoding="async" width="750" height="414" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/tilemill-begin/Tilemill-12.png" class="internal" title="Увеличить"></a></div>Пример всплывающей подсказки (правый верхний угол карты)</div></div></div>

Быстрое получение атрибутивных данных во всплывающих окнах обеспечивается за счёт поддержки спецификации UTFGrid (подробнее в статье "[UTFGrid: растровые тайлы с атрибутикой](/qa/utfgrid/)")

## <a id="Экспорт_проекта"></a>Экспорт проекта

Экспортируем наш проект для дальнейшего использования. TileMill позволяет экспортировать проекты в следующие форматы:

- PNG
- PDF
- SVG
- MBTiles
- Mapnik XML

[MBTiles](http://mapbox.com/developers/mbtiles/) это специальный формат разработанный для эффективного хранения, распространения и использования пространственных данных по сети ([спецификация](https://github.com/mapbox/mbtiles-spec)). MBTiles хранит тайлы в едином файле формата SQLite.

Нажмем на кнопку Export (он находится рядом с кнопкой Save) и экспортируем наш проект в этот формат, указав имя, центральную точку и охват. Отнеситесь с вниманием с количеством уровней детализации (от 0 до 22), от этого зависит размер результирующего файла. Количество уровней определяется детализацией вашей карты на детальных масштабах.

Включите галку Save settings to project, если хотите, чтобы выбранная центральная точка карты и охват сохранились в проекте и стали постоянными.

После того как все настройки сделаны, нажмите Export.

<div class="thumb tnone"><div class="thumbinner" style="width:752px;"><a href="/images/wiki/tilemill-begin/Tilemill-14.png" class="image"><img alt="" src="/images/wiki/tilemill-begin/Tilemill-14.png" decoding="async" width="750" height="414" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/tilemill-begin/Tilemill-14.png" class="internal" title="Увеличить"></a></div>Настройки экспорта</div></div></div>

Экспорт занимает некоторое время, процесс отображается во вкладке View exports, она также доступна из меню Export.

<div class="thumb tnone"><div class="thumbinner" style="width:752px;"><a href="/images/wiki/tilemill-begin/Tilemill-15.png" class="image"><img alt="" src="/images/wiki/tilemill-begin/Tilemill-15.png" decoding="async" width="750" height="414" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/tilemill-begin/Tilemill-15.png" class="internal" title="Увеличить"></a></div>Результат экспорта</div></div></div>

После окончания экспорта, нажмите Save и еще раз Save MBTiles. Во всплывающем окне будет указан путь к результату экспорта - файлу проекта в формате MBTiles.

## <a id="Публикация_карты_в_Интернет"></a>Публикация карты в Интернет

Опубликуем созданную карту в Интернет.

Для этого, [зарегистрируемся](http://mapbox.com/plans) (если вы этого еще не сделали) на сайте Mapbox и [зайдем](https://tiles.mapbox.com/login) в свою учетную запись.

Далее:

1. Загрузим наш geosample.mbtiles с помощью Upload a layer
2. После загрузки укажем имя новой карты или существующей карты, если мы хотим использовать нашу карту как один из ее слоев.
3. Насладимся результатом (встроен в текст статьи ниже или по [ссылке](https://tiles.mapbox.com/answer42/map/geosample))

[Исходная демонстрация](http://a.tiles.mapbox.com/v3/answer42.geosample.html#5/54.0078/83.3643) (архивная ссылка).
