---
title: 'Привязка топографических карт в SAGA'
ann: 'Последовательность шагов по координатной привязке листа топокарты в географической системе координат (ГСК Pulkovo 42) и последующему переходу из нее – в спроецированную (ПСК UTM WGS 84)'
created: 2012-08-27
authors:
  - name: 'Дарья Свидзинская'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=13162'
forumThread: 12557
---

Цель координатной привязки изображений – установление связи между локальной (файловой) и географической системами координат. Благодаря этому изображение получает пространственную привязку, а значит может быть переведено из географической в спроецированную систему координат, использоваться совместно с уже имеющими привязку данными, выступать основой для векторизации.

В статье рассмотрен вариант привязки листа топокарты для которого известны как исходная система координат, так и точные координаты нескольких точек (углы и центр рамки)<sup id="cite_ref-1" class="reference"><a href="#cite_note-1">&#91;1&#93;</a></sup>.

Инструменты координатной привязки изображений и перепроецирования в ГИС SAGA реализованы встроенными библиотеками Proj.4 и GeoTRANS. Традиционно процесс координатной привязки состоит из [шести этапов](/docs/giscourse/18-rasterwork.html):

1. Расстановка точек привязки
2. Проверка точности и правильности расстановки точек
3. Выбор метода передискретизации элементов изображения
4. Выбор модели трансформации
5. Выбор размера ячейки результирующего изображения
6. Осуществление трансформации

Рассмотрим особенности реализации этих этапов пошагово. Используемый в качестве примера лист топокарты М-37-121 можно скачать [здесь](http://sunsite.berkeley.edu/EART/x-ussr/100k/M-37-121.jpg).

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Импорт отсканированных материалов](#Импорт_отсканированных_материалов)
- [2 Расстановка точек привязки: этапы 1-2](#Расстановка_точек_привязки:_этапы_1-2)
- [3 Переход из локальной (файловой) в географическую систему координат: этапы 4-6](<#Переход_из_локальной_(файловой)_в_географическую_систему_координат:_этапы_4-6>)
- [4 Назначение известной системы координат (ГСК Pulkovo 1942)](<#Назначение_известной_системы_координат_(ГСК_Pulkovo_1942)>)
  - [4.1 Способ 1 - строка аргументов Proj.4](#Способ_1_-_строка_аргументов_Proj.4)
  - [4.2 Способ 2 - выбор предустановленных параметров в диалоговом режиме](#Способ_2_-_выбор_предустановленных_параметров_в_диалоговом_режиме)
- [5 Переход из географической системы координат (ГСК Pulkovo 1942) в спроецированную (ПСК UTM WGS 84)](<#Переход_из_географической_системы_координат_(ГСК_Pulkovo_1942)_в_спроецированную_(ПСК_UTM_WGS_84)>)
  - [5.1 Способ 1 - строка аргументов Proj.4](#Способ_1_-_строка_аргументов_Proj.4_2)
  - [5.2 Способ 2 - выбор предустановленных параметров в диалоговом режиме](#Способ_2_-_выбор_предустановленных_параметров_в_диалоговом_режиме_2)
- [6 Ссылки по теме](#Ссылки_по_теме)

## <a id="Импорт_отсканированных_материалов"></a>Импорт отсканированных материалов

Для начала импортируем в рабочую среду SAGA отсканированные материалы, которые могут предоставляться в таких форматах как \*.jpeg, \*.tif, \*.bmp и других, т.е. переведем их в собственный растровый формат данной ГИС.

Запустите GUI SAGA и загрузите файл отсканированной топографической карты (в нашем случае *М-37-12.jpeg*). Для этого в библиотеке модулей (вкладка `Modules` рабочей области или элемент `Modules` панели меню) выберите `Import/Export – Images => Import Image (bmp, jpeg, png, tif, gif, pnm, xpm)` двойным кликом. После этого в диалоговом окне модуля укажите путь к файлу и нажмите `Okay`.

<div class="thumb tnone"><div class="thumbinner" style="width:752px;"><a href="/images/wiki/georef-saga/Saga_georef_01.png" class="image"><img alt="Saga georef 01.png" src="/images/wiki/georef-saga/Saga_georef_01.png" decoding="async" width="750" height="263" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/georef-saga/Saga_georef_01.png" class="internal" title="Увеличить"></a></div></div></div></div>

После появления в окне сообщений <span style="color:green"><i>Module execution succeeded</i></span> перейдите на вкладку рабочей области `Data` и дважды кликните по элементу *М-37-121*, чтобы он отобразился в главном окне в виде карты. Сохраните импортированный файл – кликните на элементе *М-37-121* правой кнопкой мыши, в контекстном меню выберите `Save As…`, а в диалоге `Save Grid` укажите путь к папке проекта (например – *\\georeferencing*). Обратите внимание, что теперь файл по умолчанию сохраняется в собственном растровом формате SAGA Grid - \*.sgrd.

Для удобства дальнейшей работы создайте файл проекта - он объединит все файлы, которыми вы будете оперировать. Последовательно выберите на панели меню `File => Project => Save Project As…` и сохраните файл проекта в рабочей папке *\\georeferencing*. Собственный формат файлов проектов SAGA Project - \*.sprj предлагается по умолчанию.

<span style="color:red"><b>NB</b></span> При наименовании рабочих файлов и папок необходимо следить, чтобы в названиях и путях отсутствовала кириллица, хотя присутствие в них пробелов SAGA допускает. Однако, с учетом того, что вы скорее всего будете использовать эти же файлы и папки в работе с другими ГИС, которые могут оказаться чувствительными и к пробелам, лучше заменять пробел знаком нижнего подчеркивания "\_".

## <a id=".D0.A0.D0.B0.D1.81.D1.81.D1.82.D0.B0.D0.BD.D0.BE.D0.B2.D0.BA.D0.B0_.D1.82.D0.BE.D1.87.D0.B5.D0.BA_.D0.BF.D1.80.D0.B8.D0.B2.D1.8F.D0.B7.D0.BA.D0.B8:_.D1.8D.D1.82.D0.B0.D0.BF.D1.8B_1-2"></a><a id="Расстановка_точек_привязки:_этапы_1-2"></a>Расстановка точек привязки: этапы 1-2

Для введения точек привязки из библиотеки модулей выберите `Projection – Georeferencing => Create reference points [interactive]`, двойным кликом активизируйте модуль и не меняя параметров диалогового окна нажмите `Оkay`.

<div class="thumb tnone"><div class="thumbinner" style="width:752px;"><a href="/images/wiki/georef-saga/Saga_georef_07.png" class="image"><img alt="Saga georef 07.png" src="/images/wiki/georef-saga/Saga_georef_07.png" decoding="async" width="750" height="262" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/georef-saga/Saga_georef_07.png" class="internal" title="Увеличить"></a></div></div></div></div>

После активизации модуля в окне сообщений появится предложение <span style="color:green"><i>Interactive module execution has been started</i></span>, после чего можно приступить к непосредственному вводу точек привязки.

- Увеличьте необходимый фрагмент карты (например, верхний левый угол), используя инструмент панели меню [![Saga georef zoom.png](/images/wiki/_shared/Saga_georef_zoom.png)](/images/wiki/_shared/Saga_georef_zoom.png) – *Zoom*. Лист карты удобнее двигать инструментом [![Saga georef pan.png](/images/wiki/_shared/Saga_georef_pan.png)](/images/wiki/_shared/Saga_georef_pan.png) – *Pan*, а для возвращения к первичному размеру используйте кнопку [![Saga georef fullext.png](/images/wiki/_shared/Saga_georef_fullext.png)](/images/wiki/_shared/Saga_georef_fullext.png) – *Zoom To Full Extent*;

- Используя инструмент [![Saga georef action.png](/images/wiki/_shared/Saga_georef_action.png)](/images/wiki/_shared/Saga_georef_action.png) – *Action* поставьте двойным кликом точку на карте, а в появившемся диалоговом окне `Point Position` введите координаты точки в [десятичных градусах](/qa/dms2dd/), используя в качестве разделителя знак <span style="color:red"><b>.</b></span> «точка», а не **,** «~~запятая~~».

<div class="thumb tnone"><div class="thumbinner" style="width:752px;"><a href="/images/wiki/georef-saga/Saga_georef_08.png" class="image"><img alt="Saga georef 08.png" src="/images/wiki/georef-saga/Saga_georef_08.png" decoding="async" width="750" height="506" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/georef-saga/Saga_georef_08.png" class="internal" title="Увеличить"></a></div></div></div></div>

- Чтобы в дальнейшем видеть поставленные точки нужно открыть рабочий файл с точками привязки в компоновку-вид с топографической картой. Для этого на вкладке `Data` дважды кликните по элементу *Reference points (Origin)* и в диалоговом окне `Add layer to selected map` выберите уже имеющуюся *01. М-37-121* и нажмите `Оkay`.

<div class="thumb tnone"><div class="thumbinner" style="width:752px;"><a href="/images/wiki/georef-saga/Saga_georef_09.png" class="image"><img alt="Saga georef 09.png" src="/images/wiki/georef-saga/Saga_georef_09.png" decoding="async" width="750" height="417" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/georef-saga/Saga_georef_09.png" class="internal" title="Увеличить"></a></div></div></div></div>

Чтобы убедиться что все сделано верно, перейдите на вкладку `Maps`, которая должна иметь следующий вид:

<div class="thumb tnone"><div class="thumbinner" style="width:402px;"><a href="/images/wiki/georef-saga/Saga_georef_10.png" class="image"><img alt="Saga georef 10.png" src="/images/wiki/georef-saga/Saga_georef_10.png" decoding="async" width="400" height="174" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/georef-saga/Saga_georef_10.png" class="internal" title="Увеличить"></a></div></div></div></div>

Обратите внимание на то, что поставленная вами точка привязки теперь стала видимой.

- Аналогичным образом проставьте следующие точки по углам рамки и центру листа - 5 точек будет вполне достаточно. При расстановке последующих точек в окне будут автоматически прописываться расчетные координаты, которые следует корректировать в соответствии с значениями на карте. После этого остановите модуль расстановки точек привязки – в меню `Modules` уберите галочку рядом с `Create Reference Points`.

<div class="thumb tnone"><div class="thumbinner" style="width:402px;"><a href="/images/wiki/georef-saga/Saga_georef_11.png" class="image"><img alt="Saga georef 11.png" src="/images/wiki/georef-saga/Saga_georef_11.png" decoding="async" width="400" height="456" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/georef-saga/Saga_georef_11.png" class="internal" title="Увеличить"></a></div></div></div></div>

SAGA позволяет рассчитать ошибку трансформации на основании [RMSE](/qa/rmse/) и оценить качество расстановки точек, записывая результат в поле атрибутивной таблицы RESID.

<div class="thumb tnone"><div class="thumbinner" style="width:402px;"><a href="/images/wiki/georef-saga/Saga_georef_111.png" class="image"><img alt="Saga georef 111.png" src="/images/wiki/georef-saga/Saga_georef_111.png" decoding="async" width="400" height="106" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/georef-saga/Saga_georef_111.png" class="internal" title="Увеличить"></a></div></div></div></div>

- Сохраните файл с расставленными точками привязки. Для этого на вкладке `Data` выберите элемент *Reference Point (Origin)* и в контекстном меню укажите `Save As…` . В окне диалога `Save Shapes` сохраните файл в рабочую папку (в нашем случае как - *reference_points_pnt.shp*).

## <a id=".D0.9F.D0.B5.D1.80.D0.B5.D1.85.D0.BE.D0.B4_.D0.B8.D0.B7_.D0.BB.D0.BE.D0.BA.D0.B0.D0.BB.D1.8C.D0.BD.D0.BE.D0.B9_.28.D1.84.D0.B0.D0.B9.D0.BB.D0.BE.D0.B2.D0.BE.D0.B9.29_.D0.B2_.D0.B3.D0.B5.D0.BE.D0.B3.D1.80.D0.B0.D1.84.D0.B8.D1.87.D0.B5.D1.81.D0.BA.D1.83.D1.8E_.D1.81.D0.B8.D1.81.D1.82.D0.B5.D0.BC.D1.83_.D0.BA.D0.BE.D0.BE.D1.80.D0.B4.D0.B8.D0.BD.D0.B0.D1.82:_.D1.8D.D1.82.D0.B0.D0.BF.D1.8B_4-6"></a><a id="Переход_из_локальной_(файловой)_в_географическую_систему_координат:_этапы_4-6"></a>Переход из локальной (файловой) в географическую систему координат: этапы 4-6

Используя файл с введенными точками привязки переведем карту из локальной в географическую систему координат на основании известных координат точек. Для этого активизируйте модуль привязки растров `Projection – Georeferencing => Rectify Grid` и установите в диалоговом окне следующие параметры:

- выберите в качестве файла точек привязки созданный ранее шейп-файл;
- в качестве координат точек привязки укажите введенные с карты Х_MAP и Y_MAP;
- укажите растр для которого будет проводится операция;
- выберите метод трансформации, в данном случае - `Spline`<sup id="cite_ref-2" class="reference"><a href="#cite_note-2">&#91;2&#93;</a></sup>;
- в качестве метода передискретизации выберите `Nearest Neighbor`<sup id="cite_ref-3" class="reference"><a href="#cite_note-3">&#91;3&#93;</a></sup>.

<div class="thumb tnone"><div class="thumbinner" style="width:752px;"><a href="/images/wiki/georef-saga/Saga_georef_12.png" class="image"><img alt="Saga georef 12.png" src="/images/wiki/georef-saga/Saga_georef_12.png" decoding="async" width="750" height="419" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/georef-saga/Saga_georef_12.png" class="internal" title="Увеличить"></a></div></div></div></div>

После нажатия `Okay` появится окно с расчетными параметрами нового растра (охват, размер ячейки, ряды и колонки). На данном этапе есть возможность установить необходимый размер ячейки результирующего изображения с последующим перерасчетом зависимых параметров.

<div class="thumb tnone"><div class="thumbinner" style="width:371px;"><a href="/images/wiki/georef-saga/Saga_georef_121.png" class="image"><img alt="Saga georef 121.png" src="/images/wiki/georef-saga/Saga_georef_121.png" decoding="async" width="369" height="337" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/georef-saga/Saga_georef_121.png" class="internal" title="Увеличить"></a></div></div></div></div>

По окончании работы модуля будет выведено сообщение <span style="color:green"><i>Module execution succeeded</i></span>, на вкладке `Data` появится новый элемент М-37-121 - в его системе координат значения *х* и *у* будут соответствовать значениям географических координат введенных ранее. Двойным кликом откройте его в новую карту - вы увидите, что изображение теперь имеет прямоугольную форму (в соответствии с неодинаковой протяженностью по широте и долготе). Для корректного цветового отображения на вкладке `Settings` (справа) в блоке `Colors - Type` выберите `RGB` и нажмите `Apply`.

<div class="thumb tnone"><div class="thumbinner" style="width:752px;"><a href="/images/wiki/georef-saga/Saga_georef_24.png" class="image"><img alt="Saga georef 24.png" src="/images/wiki/georef-saga/Saga_georef_24.png" decoding="async" width="750" height="432" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/georef-saga/Saga_georef_24.png" class="internal" title="Увеличить"></a></div></div></div></div>

Для проверки качества привязки рекомендуется воспользоваться [сетками разграфки](/qa/topogrids/) соответствующего масштаба.

## <a id="Назначение_известной_системы_координат_(ГСК_Pulkovo_1942)"></a>Назначение известной системы координат (ГСК Pulkovo 1942)

Для прописывания уже известной системы координат воспользуемся модулем `Projection – Proj.4 => Set Coordinate Reference System`, который позволяет сделать это несколькими альтернативными способами:

1. записать в формате кода библиотеки Proj.4;
2. установить вручную, воспользовавшись диалогом из 30 исходных параметров;
3. импортировать информацию о проекции из растрового файла;
4. импортировать информацию о проекции из шейп-файла;
5. импортировать из текстового файла (например, \*.prj);
6. установить код EPSG:

<dl><dd><dl><dd><i>a.</i> выбрать соответствующий код EPSG из имеющегося списка географических систем координат;</dd>
<dd><i>b.</i> выбрать соответствующий код EPSG из имеющегося списка спроецированных систем координат.</dd></dl></dd></dl>

<div class="thumb tnone"><div class="thumbinner" style="width:752px;"><a href="/images/wiki/georef-saga/Saga_georef_13.png" class="image"><img alt="Saga georef 13.png" src="/images/wiki/georef-saga/Saga_georef_13.png" decoding="async" width="750" height="246" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/georef-saga/Saga_georef_13.png" class="internal" title="Увеличить"></a></div></div></div></div>

### <a id="Способ_1_-_строка_аргументов_Proj.4"></a>Способ 1 - строка аргументов Proj.4

В данном случае нам известно, что исходная карта использует систему координат 1942 года, базирующуюся на эллипсоиде Красовского, т.е. мы имеем дело с ГСК Pulkovo 1942. Выбрав соответствующий код EPSG из имеющегося списка географических систем координат (опция 5), мы получим следующую запись в формате кода Proj.4:

```
+proj=longlat +ellps=krass +no_defs
```

Поскольку в дальнейшем планируется переход от Pulkovo 1942 к WGS 84, зададим параметры этой трансформации на основании [ГОСТ Р 51794-2008](/docs/law/gost51794-2008.7z), дополнив код группой значений towgs84:

```
+proj=longlat +ellps=krass +towgs84=23.57,-140.95,-79.8,0,-0.35,-0.79,-0.22 +no_defs
```

<div class="thumb tnone"><div class="thumbinner" style="width:752px;"><a href="/images/wiki/georef-saga/Saga_georef_14.png" class="image"><img alt="Saga georef 14.png" src="/images/wiki/georef-saga/Saga_georef_14.png" decoding="async" width="750" height="308" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/georef-saga/Saga_georef_14.png" class="internal" title="Увеличить"></a></div></div></div></div>

### <a id="Способ_2_-_выбор_предустановленных_параметров_в_диалоговом_режиме"></a>Способ 2 - выбор предустановленных параметров в диалоговом режиме

Аналогичным образом можно описать проекцию и через диалог из 30-ти параметров (опция 2), который будет иметь следующий вид

<div class="thumb tnone"><div class="thumbinner" style="width:752px;"><a href="/images/wiki/georef-saga/Saga_georef_15.png" class="image"><img alt="Saga georef 15.png" src="/images/wiki/georef-saga/Saga_georef_15.png" decoding="async" width="750" height="339" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/georef-saga/Saga_georef_15.png" class="internal" title="Увеличить"></a></div></div></div></div>

После того, как вы удобным для вас способом описали проекцию и в поле `Data Objects => Grids` указали соответствующий файл, можно присваивать проекцию, нажав `Оkay`. По окончании работы модуля появится сообщение <span style="color:green"><i>Module execution succeeded</i></span>. Если теперь перейти на вкладку `Description` окна `Object Properties`, то можно увидеть, что информация о системе координат файла выглядит следующим образом:

<div class="thumb tnone"><div class="thumbinner" style="width:402px;"><a href="/images/wiki/georef-saga/Saga_georef_16.png" class="image"><img alt="Saga georef 16.png" src="/images/wiki/georef-saga/Saga_georef_16.png" decoding="async" width="400" height="295" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/georef-saga/Saga_georef_16.png" class="internal" title="Увеличить"></a></div></div></div></div>

Не забудьте сохранить внесенные изменения, нажав `Save` в контекстном меню файла.

## <a id="Переход_из_географической_системы_координат_(ГСК_Pulkovo_1942)_в_спроецированную_(ПСК_UTM_WGS_84)"></a>Переход из географической системы координат (ГСК Pulkovo 1942) в спроецированную (ПСК UTM WGS 84)

Переходы между системами координат и проекциями в SAGA, реализуемые Proj.4, возможно осуществить несколькими альтернативными способами:

1. `Projection - Proj.4 => Proj.4 (Command Line Arguments, Grid)` - параметры перехода задаются в виде командной строки в формате Proj.4;
2. `Projection - Proj.4 => Proj.4 (Dialog, Grid)` - параметры перехода задаются в диалоговом режиме на основании предустановленных показателей.

Аналогичные модули реализованы для шейп-файлов (`Proj.4 (Dialog, Shapes)` или `Proj.4 (Command Line Arguments, Shapes)`), а также нескольких файлов (`Proj.4 (Command Line Arguments, List of Shapes Layers)`, `Proj.4 (Dialog, List of Shapes Layers)`, `Proj.4 (Command Line Arguments, List of Grids)`, `Proj.4 (Dialog, List of Grids)`).

### <a id="Способ_1_-_строка_аргументов_Proj.4_2"></a>Способ 1 - строка аргументов Proj.4

В диалоговом окне модуля `Projection - Proj.4 => Proj.4 (Command Line Arguments, Grid)` сначала выбираем файл, которому ранее мы уже присвоили ГСК Pulkovo 1942 - в таком случае информация о проекции в строке ее описания появится автоматически. Далее, описываем параметры новой проекции:

```
+proj=utm +zone=37 +ellps=WGS84 +datum=WGS84 +units=m +no_defs
```

В качестве метода интерполяции указываем `Nearest Neighbor` и жмем `Okay`. После этого появится окно с информацией об основных параметрах получаемого растра, согласившись с которыми вы запустите процесс трансформации. При желании, в расчетных параметрах нового растра также можно изменить размер ячейки.

<div class="thumb tright"><div class="thumbinner" style="width:577px;"><a href="/images/wiki/georef-saga/Saga_georef_17.png" class="image"><img alt="Saga georef 17.png" src="/images/wiki/georef-saga/Saga_georef_17.png" decoding="async" width="575" height="151" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/georef-saga/Saga_georef_17.png" class="internal" title="Увеличить"></a></div></div></div></div> <div class="thumb tright"><div class="thumbinner" style="width:177px;"><a href="/images/wiki/georef-saga/Saga_georef_18.png" class="image"><img alt="Saga georef 18.png" src="/images/wiki/georef-saga/Saga_georef_18.png" decoding="async" width="175" height="170" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/georef-saga/Saga_georef_18.png" class="internal" title="Увеличить"></a></div></div></div></div>

По окончании во вкладке `Data` появится новый элемент к названию которого будет добавлено *\[Universal Transverse Mercator (UTM)\]*. Воспользовавшись контекстным меню, сохраните новый файл под удобным для вас именем.

### <a id="Способ_2_-_выбор_предустановленных_параметров_в_диалоговом_режиме_2"></a>Способ 2 - выбор предустановленных параметров в диалоговом режиме

В диалоге `Projection - Proj.4 => Proj.4 (Dialog, Grid)` сначала описываем параметры исходной проекции `Source Projection Parameters` аналогично тому, как это делалось при назначении ГСК Pulkovo 1942. В результате диалог должен выглядеть следующим образом:

<div class="thumb tnone"><div class="thumbinner" style="width:652px;"><a href="/images/wiki/georef-saga/Saga_georef_19.png" class="image"><img alt="Saga georef 19.png" src="/images/wiki/georef-saga/Saga_georef_19.png" decoding="async" width="650" height="699" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/georef-saga/Saga_georef_19.png" class="internal" title="Увеличить"></a></div></div></div></div>

Блок `General Settings` остается без изменений. Исходным файлом устанавливается растр в ГСК Pulkovo 1942.

Далее описываем целевую проекцию `Target Projection Parameters`:

<div class="thumb tnone"><div class="thumbinner" style="width:652px;"><a href="/images/wiki/georef-saga/Saga_georef_20.png" class="image"><img alt="Saga georef 20.png" src="/images/wiki/georef-saga/Saga_georef_20.png" decoding="async" width="650" height="678" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/georef-saga/Saga_georef_20.png" class="internal" title="Увеличить"></a></div></div></div></div>

В этом случае в `General Settings` в соответствии с зоной UTM задаются значения центрального меридиана, ложное смещение на восток, масштабный коэффициент. Разобравшись с целевой проекцией снова возвращаемся в главное окно диалога, устанавливаем `Nearest Neighbor` в качестве метода интерполяции и нажатием `Okay` запускаем процесс трансформации.

<div class="thumb tnone"><div class="thumbinner" style="width:652px;"><a href="/images/wiki/georef-saga/Saga_georef_21.png" class="image"><img alt="Saga georef 21.png" src="/images/wiki/georef-saga/Saga_georef_21.png" decoding="async" width="650" height="353" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/georef-saga/Saga_georef_21.png" class="internal" title="Увеличить"></a></div></div></div></div>

После этого перед вами сначала появится окно для ввода зоны UTM, а затем - окно с параметрами создаваемого растра.

<div class="thumb tright"><div class="thumbinner" style="width:352px;"><a href="/images/wiki/georef-saga/Saga_georef_22.png" class="image"><img alt="Saga georef 22.png" src="/images/wiki/georef-saga/Saga_georef_22.png" decoding="async" width="350" height="238" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/georef-saga/Saga_georef_22.png" class="internal" title="Увеличить"></a></div></div></div></div> <div class="thumb tright"><div class="thumbinner" style="width:292px;"><a href="/images/wiki/georef-saga/Saga_georef_23.png" class="image"><img alt="Saga georef 23.png" src="/images/wiki/georef-saga/Saga_georef_23.png" decoding="async" width="290" height="256" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/georef-saga/Saga_georef_23.png" class="internal" title="Увеличить"></a></div></div></div></div>

Последовательное нажатие `Okay` в каждом из них позволит завершить трансформацию. По окончании во вкладке `Data` появится новый элемент к названию которого будет добавлено *\[Universal Transverse Mercator (UTM)\]* - в его системе координат значения *х* и *у* будут соответствовать спроецированным координатам. Двойным кликом откройте его в новую карту - вы увидите, что изображение вновь изменило форму (в соответствии с параметрами заданной проекции). Для корректного цветового отображения на вкладке `Settings` (справа) в блоке `Colors - Type` выберите `RGB` и нажмите `Apply`.Воспользовавшись контекстным меню, сохраните новый файл под удобным для вас именем.

<div class="thumb tnone"><div class="thumbinner" style="width:752px;"><a href="/images/wiki/georef-saga/Saga_georef_25.png" class="image"><img alt="Saga georef 25.png" src="/images/wiki/georef-saga/Saga_georef_25.png" decoding="async" width="750" height="432" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/georef-saga/Saga_georef_25.png" class="internal" title="Увеличить"></a></div></div></div></div>

<span style="color:red"><b>NB</b></span> Помните, что совершая трансформацию, SAGA не присваивает файлу информацию о проекции автоматически, поэтому для ее добавления вновь воспользуйтесь модулем `Projection - Proj.4 => Set Coordinate Reference System`.

## <a id="Ссылки_по_теме"></a>Ссылки по теме

Общая информация:\
[SAGA Home](http://saga-gis.org/)\
[Открытая настольная ГИС SAGA - общая характеристика](/qa/saga-intro/)\
[Переход от одной системы координат к другой - наборы параметров](/qa/datum-transform-sets/)\
[Часто задаваемые вопросы по координатам, проекциям, системам координат](/qa/proj-sk-faq/)\
[Разграфка и номенклатура топографических карт 1км, 2км, 5км, 10км масштаба](/qa/topogrids/)\
[Информация о привязке в различных форматах](http://spatialreference.org/)\
[Universal Transverse Mercator coordinate system](http://en.wikipedia.org/wiki/Universal_Transverse_Mercator_coordinate_system)

Привязка в другом ПО ГИС:\
[Географическая привязка данных в QGIS](/qa/georef-qgis/)\
[Координатная привязка карты в ArcMap](/qa/georef-ag/)\
[Привязка топографических карт в ERDAS IMAGINE](/qa/topogeoref/)\
[Географическая привязка растровых данных в ImageWarp (ArcView)](/qa/imagewarp/)\
[Использование GDAL для привязки растровых материалов](/qa/georef-gdal/)

<div class="mw-references-wrap"><ol class="references">
<li id="cite_note-1"><span class="mw-cite-backlink"><a href="#cite_ref-1">↑</a></span> <span class="reference-text">Альтернативный вариант, когда в качестве источника координатной информации для некоторых точек выступает уже привязанное изображение (карта, снимок), рассмотрен в параграфе 1.1 <a rel="nofollow" class="external text" href="http://switch.dl.sourceforge.net/project/saga-gis/SAGA%20-%20Documentation/Tutorials/Noise_Tutorial/NoiseTutorial.pdf">учебного пособия</a></span>
</li>
<li id="cite_note-2"><span class="mw-cite-backlink"><a href="#cite_ref-2">↑</a></span> <span class="reference-text">Обратите внимание, что начиная с версии 2.1.1 набор доступных методов существенно расширился: <tt>Automatic</tt>, <tt>Triangulation</tt>, <tt>Spline</tt>, <tt>Affine</tt>, <tt>1<sup>st</sup> Order Polynomial</tt>, <tt>2<sup>nd</sup> Order Polynomial</tt>, <tt>3<sup>rd</sup> Order Polynomial</tt>, <tt>Polynomial Order</tt></span>
</li>
<li id="cite_note-3"><span class="mw-cite-backlink"><a href="#cite_ref-3">↑</a></span> <span class="reference-text">Кроме <tt>Nearest Neighbor</tt> доступны также <tt>Bilinear Interpolation</tt>, <tt>Inverse Distance Interpolation</tt>, <tt>Bicubic Spline Interpolation</tt>, <tt>B-Spline Interpolation</tt>. В данном случае мы устанавливаем <tt>Nearest Neighbor</tt>, т.к. этот метод не изменяет исходного значения ячейки растра, а значит может быть использован для категориальных данных, каковыми и  является сканированная карта</span>
</li>
</ol></div>
