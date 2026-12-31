---
title: 'Создание точечного слоя из текстового файла в QGIS'
ann: 'Как перевести данные из таблицы в точечный шейп-файл'
created: 2012-02-24
authors:
  - name: 'Илья Филиппов'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=7430'
forumThread: 9891
---

Довольно часто геоданные (информация имеющая координатную привязку) хранятся в виде текста или таблиц и возникает потребность преобразовать их в какой-либо векторный формат. В статье описывается последовательность действий по созданию точечного shape-файла из текста с разделителями в QGIS.

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Подготовка данных к импорту](#Подготовка_данных_к_импорту)
- [2 Использование модуля "Текст с разделителями"](#Использование_модуля_"Текст_с_разделителями")
- [3 Пользовательская настройка полей создаваемого shape-файла](#Пользовательская_настройка_полей_создаваемого_shape-файла)
- [4 Ссылки](#Ссылки)

## <a id="Подготовка_данных_к_импорту"></a>Подготовка данных к импорту

Вначале, необходимо подготовить данные: удобнее всего это делать в табличном редакторе (например, OpenOffice Calc или MS Excel), но можно работать и в любом другом текстовом редакторе, (Notepad - блокнот входящий в стандартные программы Windows, или более удобный и работающий с большими текстовыми файлами [Notepad++](http://notepad-plus-plus.org/)). В табличном редакторе нужно создать три основные колонки (другие поля данных также могут присутствовать):

- идентификатор (название или номер) точки
- широта
- долгота

В качестве примера, приведем таблицу описаний растительности: в первой колонке - номер описания, далее - широта, долгота, высота НУМ и название растительного комплекса. Широта указывается в десятичных градусах или в метрах (если использована прямоугольная система координат). В случае, если исходные координаты представлены в виде градусов, минут и секунд, вначале их необходимо [преобразовать в десятичные](/qa/dms2dd/).

<div class="thumb tnone"><div class="thumbinner" style="width:571px;"><a href="/images/wiki/txt2points2-qgis/Excel-red.png" class="image"><img alt="Excel-red.png" src="/images/wiki/txt2points2-qgis/Excel-red.png" decoding="async" width="569" height="120" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/txt2points2-qgis/Excel-red.png" class="internal" title="Увеличить"></a></div></div></div></div>

После того, как ваши данные приведены к указанному виду, необходимо сохранить их как текстовый файл. Рекомендуем сохранять в виде текста с разделителями табуляцией. В Excel: **Файл -\> Сохранить как**, и во вкладке "Тип файла" выбрать "текстовые файлы (с разделителями табуляции (\*.txt)".

Советы:

- Называйте колонки коротко, латинскими буквами, без пробелов и специальных символов.
- Если колонку с широтой назвать Lat (Latitude), а с долготой - Lon (Longitude), то программа автоматически распознает, что в этих колонках находится соответственно широта и долгота, в противном случае, вам придется какая колонка показывает широту, а какая долготу вручную.
- Проверьте, что в качестве разделителя целой и дробной части всегда используется один и тот же знак (точка или запятая).

## <a id=".D0.98.D1.81.D0.BF.D0.BE.D0.BB.D1.8C.D0.B7.D0.BE.D0.B2.D0.B0.D0.BD.D0.B8.D0.B5_.D0.BC.D0.BE.D0.B4.D1.83.D0.BB.D1.8F_.22.D0.A2.D0.B5.D0.BA.D1.81.D1.82_.D1.81_.D1.80.D0.B0.D0.B7.D0.B4.D0.B5.D0.BB.D0.B8.D1.82.D0.B5.D0.BB.D1.8F.D0.BC.D0.B8.22"></a><a id="Использование_модуля_&quot;Текст_с_разделителями&quot;"></a>Использование модуля "Текст с разделителями"

Для преобразования текстовых данных в векторный слой в QGIS имеется модуль "Текст с разделителями" [<img alt="Delimited text.png" src="/images/wiki/txt2points2-qgis/Delimited_text.png" decoding="async" width="22" height="22">](/images/wiki/txt2points2-qgis/Delimited_text.png). Модуль входит в ядро QGIS и не требует отдельной установки (устанавливается вместе с QGIS), однако следует убедиться, что он включен. Для этого в QGIS зайдите во вкладку **"Модули" -\> "Управление модулями"** и убедитесь, что на против модуля "Текст с разделителями" стоит галочка:

<div class="thumb tnone"><div class="thumbinner" style="width:594px;"><a href="/images/wiki/txt2points2-qgis/Manager-dtext.png" class="image"><img alt="Manager-dtext.png" src="/images/wiki/txt2points2-qgis/Manager-dtext.png" decoding="async" width="592" height="320" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/txt2points2-qgis/Manager-dtext.png" class="internal" title="Увеличить"></a></div></div></div></div>

Запускаем модуль с главной панели QGIS: **Слой -\> Добавить слой из текста с разделителями**, или нажав на кнопку [<img alt="Delimited text.png" src="/images/wiki/txt2points2-qgis/Delimited_text.png" decoding="async" width="22" height="22">](/images/wiki/txt2points2-qgis/Delimited_text.png).

В открывшемся диалоговом окне в графе "Имя файла" выбираем созданный на предыдущем шаге текстовый файл.

- Указываем, что это текст с разделителями (галочка "Разделители"), тип разделителя - табуляция (или другой использованный вами).
- Обработку начинаем с 0 строки - в этом случае, в качестве заголовков колонок будут использованы заголовки созданные на первом шаге.
- Ставим галочку против "Формат XY" в качестве X координаты выбираем колонку с долготой, в качестве Y - колонку с широтой если они не выбрались автоматически.
- Выбираем тип разделителя целой и дробной части (Decimal point) - указываем точку или запятую.
- Убеждаемся, что таблица имеет узнаваемый вид в нижнем окошке "Образец". Если таблица "разрушилась", убедитесь, что правильно задали разделитель или не задали ли лишний разделитель:

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/txt2points2-qgis/Dtext_window.png" class="image"><img alt="Dtext window.png" src="/images/wiki/txt2points2-qgis/Dtext_window.png" decoding="async" width="700" height="597" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/txt2points2-qgis/Dtext_window.png" class="internal" title="Увеличить"></a></div></div></div></div>

Жмем "ОК". Теперь нам необходимо указать использованную систему координат: если координаты заданы в градусах, то это географическая система координат, а в случае, если данные сняты GPS, то почти наверняка был использован эллипсоид WGS84. Это может быть иначе, но чаще всего это так.

Чтобы быстро найти в обширном списке координатных систем необходимую, набираем в графе "Filter" "WGS 84" и выбираем ее из списка Географических систем координат:

<div class="thumb tnone"><div class="thumbinner" style="width:615px;"><a href="/images/wiki/txt2points2-qgis/Dtext-coord.png" class="image"><img alt="Dtext-coord.png" src="/images/wiki/txt2points2-qgis/Dtext-coord.png" decoding="async" width="613" height="590" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/txt2points2-qgis/Dtext-coord.png" class="internal" title="Увеличить"></a></div></div></div></div>

Жмем "ОК". Теперь необходимо убедиться, что точки легли туда куда нужно. В случае если точки сильно "улетели", проверьте, не перепутали ли вы местами широту и долготу на предыдущем шаге. В случае, если точки "улетели" метров на 50-100, дело может быть в неправильно заданной системе координат, необходимо выяснить параметры СК в которой снимались координаты.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/txt2points2-qgis/Dtext_verify.png" class="image"><img alt="Dtext verify.png" src="/images/wiki/txt2points2-qgis/Dtext_verify.png" decoding="async" width="700" height="444" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/txt2points2-qgis/Dtext_verify.png" class="internal" title="Увеличить"></a></div></div></div></div>

На завершающем шаге необходимо сохранить полученный векторный слой. Правой кнопкой мыши щелкаем по созданному слою в списке слоев и выбираем "Сохранить как".

<div class="thumb tnone"><div class="thumbinner" style="width:381px;"><a href="/images/wiki/txt2points2-qgis/Dtext_saveas.png" class="image"><img alt="Dtext saveas.png" src="/images/wiki/txt2points2-qgis/Dtext_saveas.png" decoding="async" width="379" height="225" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/txt2points2-qgis/Dtext_saveas.png" class="internal" title="Увеличить"></a></div></div></div></div>

Далее указываем тип файла (Shape-файл ESRI), каталог для сохранения, кодировку (system) и координатную систему для сохраняемого слоя. Если нужно сохранить в СК заданной на предыдущем шаге, выберите "Layer CRS" (Система координат слоя). Жмем "ОК".

<div class="thumb tnone"><div class="thumbinner" style="width:393px;"><a href="/images/wiki/txt2points2-qgis/Dtext-shape.png" class="image"><img alt="Dtext-shape.png" src="/images/wiki/txt2points2-qgis/Dtext-shape.png" decoding="async" width="391" height="523" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/txt2points2-qgis/Dtext-shape.png" class="internal" title="Увеличить"></a></div></div></div></div>

Теперь загружаем созданный Shape-файл, открываем его таблицу атрибутов и убеждаемся, что все в порядке: проблемы могут возникнуть, если текстовое поле длиннее 80 символов, т.к. по умолчанию OGR драйвер задает длину строки в 80 символов. Как задать длину текстового поля, а также другие параметры полей при импорте из текстового файла см. следующий дополнительный раздел.

## <a id="Пользовательская_настройка_полей_создаваемого_shape-файла"></a>Пользовательская настройка полей создаваемого shape-файла

Усложним задачу: допустим, нам нужно импортировать таблицу содержащую текстовое поле длиннее, чем 80 символов, кроме того, нам хотелось бы более точно задать параметры будущих полей shape-файла, указав длину и точность целых и дробных чисел. Пример таблицы:

<div class="thumb tnone"><div class="thumbinner" style="width:596px;"><a href="/images/wiki/txt2points2-qgis/Excel-table2.png" class="image"><img alt="Excel-table2.png" src="/images/wiki/txt2points2-qgis/Excel-table2.png" decoding="async" width="594" height="264" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/txt2points2-qgis/Excel-table2.png" class="internal" title="Увеличить"></a></div></div></div></div>

Экспортируем эту таблицу в формат CSV (В Excel Файл -\> Сохранить как. Тип файла выбрать "CSV (разделители - запятые, \*.CSV):

```
Num;Lat;Lon;Elevat;Descr
77;63.357817;70.857749;116.4;Лесо-болотный комплекс в долине реки: чередуются пятна елово-кедрового леса и осоково-вахтово-моховые болотца.
81;63.360886;70.855963;119.2;Комплексная лесо-болотная растительность в долине реки. Чередуются следующие сообщества: 1) Вахтово-сфагновые мочажины, 2) Осоково-сфагновые мочажины, 3) Березово-ерниково-сфагновые сообщества.
112;63.330956;70.864509;120.5;Водная растительность на дне неглубокого озера с прозрачной водой и чистым песчаным дном. В прибрежной полосе до 50 м от берега глубина не превышает 30-40 см.
```

Для того, чтобы задать параметры полей создадим специальный файл с таким же названием как полученный на предыдущем шаге файл \*.csv и расширением \*.CSVT. В этом файле через запятую, без пробелов, в кавычках нужно последовательно перечислить типы полей и их параметры для нашей таблицы:

```
"Integer(3)","Real(9.6)","Real(9.6)","Real(5.1)","String(254)"
```

- **Integer** - целочисленные поля, в скобках указывается количество значащих символов. Т.о. если значения в поле колеблются в пределах 1-999, как для поля Num (номер описания) можно указать "Integer(3)"
- **Real** - десятичная дробь, в скобках указывается общая длина, с учетом разделителя целой и дробной части, и количество знаков после запятой. Т.о. для координат, снятых бытовым GPS с навигационной точностью (6 знаков после запятой), параметры будут выглядеть так: "Real(9.6)"
- **String** - текстовая строка. В скобках указывается количество символов, включая пробелы и знаки препинания). Следует помнить, что максимальная длина текстового поля shape-файла 254 знака.
- **Date** - Драйвер СSV поддерживает также формат даты (в формате YYYY-MM-DD). Но, к сожалению, записать формат даты в shape-файл не представляется возможным.

Чтобы указать драйверу, какова геометрия необходимого нам слоя и из каких колонок брать координаты, необходимо создать еще один файл с расширением \*.VRT (виртуальный слой).

В теле файла следует прописать:

```
<OGRVRTDataSource>
    <OGRVRTLayer name="filename">
        <LayerSRS>WGS84</LayerSRS>
        <SrcDataSource relativeToVRT="1">filename.csv</SrcDataSource>
        <GeometryType>wkbPoint</GeometryType>
        <GeometryField encoding="PointFromColumns" x="Lon" y="Lat"/>
    </OGRVRTLayer>
</OGRVRTDataSource>
```

- name= - название файла \*.VRT
- \<LayerSRS\>WGS84\</LayerSRS\> - СК, в данном случае, географическая СК, эллипсоид WGS84.
- \<GeometryType\>wkbPoint\</GeometryType\> - тип геометрии, в нашем случае - точечный слой.
- \<GeometryField encoding="PointFromColumns" x="Lon" y="Lat"/\> - указание какие колонки \*.CSV-файла содержат, соответственно, долготу и широту.

Таким образом, мы получили 3 файла, находящиеся в одной директории и имеющие одинаковое название:

- filename.csv
- filename.csvt
- filename.vrt

Теперь открываем в QGIS файл VRT как векторный слой: **Слой -\> Добавить векторный слой**. Убеждаемся, что точки легли куда нужно и проверяем параметры созданных полей: в свойствах слоя вкладка "Поля":

<div class="thumb tnone"><div class="thumbinner" style="width:560px;"><a href="/images/wiki/txt2points2-qgis/Dtext-attribute.png" class="image"><img alt="Dtext-attribute.png" src="/images/wiki/txt2points2-qgis/Dtext-attribute.png" decoding="async" width="558" height="528" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/txt2points2-qgis/Dtext-attribute.png" class="internal" title="Увеличить"></a></div></div></div></div>

Сохраняем полученный виртуальный слой как shape-файл: **Слой -\> Сохранить как**

## <a id="Ссылки"></a>Ссылки

1. Статья, описывающая, создание точечного слоя в случае с прямоугольной системой координат: [Создание точечного слоя из текстовых данных в QGIS](/qa/txt2points-qgis/)
2. [Конвертация значений координат в формате DDMMSS в формат DD.DDDD](/qa/dms2dd/)
3. [Описание CSV драйвера OGR](http://www.gdal.org/ogr/drv_csv.html)
