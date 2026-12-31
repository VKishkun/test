---
title: 'Обработка и интерпретация данных Landsat 8 (OLI) средствами GRASS GIS 7'
ann: 'Использование открытой геоинформационной системы GRASS GIS 7 для реализации стандартных сценариев обработки данных Landsat 8 (сенсор OLI).'
created: 2015-02-24
authors:
  - name: 'Эдуард Казаков'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=16669'
  - name: 'Александр Семёнов'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=14697'
  - name: 'Наталья Волгушева'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=17282'
forumThread: 18707
---

В сообществе с завидной регулярностью появляются вопросы, связанные с обработкой данных Landsat 8 в GRASS GIS. В силу специфики этого программного пакета далеко не каждый способен быстро разобраться в нюансах его работы, и часто пользователь либо бросает затею использования GRASS, либо решает задачи интерпретации данных некорректно.

В этой статье, рассчитанной на новичков, описывается полная цепочка действий (от создания проекта до подготовки карты), необходимых для решения наиболее типичной, классической задачи обработки данных Landsat — подготовки и классификации набора данных с получением ряда побочных продуктов.

Некоторые предварительные замечания:

- При работе над статьей использовалась последняя на дату публикации стабильная сборка GRASS GIS 7.0.0. Тестирование осуществлялось в операционных системах Windows 8 (x64), Windows 7 (x32), Mac OS Yosemite, Linux Debian Wheezy. Конечная редакция скриншотов и текстов команд выполнялась в Windows 8 x64.
- Все (или почти все) действия в статье выполняются через графический интерфейс GRASS, несмотря на то, что часто проще и быстрее использовать командную строку. Это сделано для увеличения наглядности и уменьшения порога вхождения. Основные операции сопровождаются текстом соответствующей команды.
- Предполагается, что вы загрузили и распаковали набор данных Landsat 8 уровня обработки "Level 1 Product" (Например с помощью [EarthExplorer](http://earthexplorer.usgs.gov/), краткие инструкции можно получить [здесь](http://earthobservatory.nasa.gov/blogs/elegantfigures/2013/05/31/a-quick-guide-to-earth-explorer-for-landsat-8/) или [здесь](http://npk-kaluga.ru/LandsatUSGS.htm)) с одиннадцатью одноканальными изображениями и файлом метаданных.
- Не гарантируется корректная работа модулей GRASS, если в путях до ваших файлов и их именах используются кириллические символы, а также если имя пользователя в операционной системе кириллическое.

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Создание проекта](#Создание_проекта)
- [2 Импорт данных](#Импорт_данных)
- [3 Радиометрическая калибровка](#Радиометрическая_калибровка)
- [4 Атмосферная коррекция](#Атмосферная_коррекция)
- [5 Расчет индекса NDVI](#Расчет_индекса_NDVI)
  - [5.1 Сравнение результатов с расчетами в ENVI после FLAASH](#Сравнение_результатов_с_расчетами_в_ENVI_после_FLAASH)
- [6 Паншарпенинг](#Паншарпенинг)
- [7 Создание масок воды и облаков](#Создание_масок_воды_и_облаков)
- [8 Классификация без обучения](#Классификация_без_обучения)
- [9 Классификация с обучением](#Классификация_с_обучением)
- [10 Постклассификация](#Постклассификация)
- [11 Карта](#Карта)

## <a id="Создание_проекта"></a>Создание проекта

Итак, запускаем GRASS. Для начала необходимо создать папку, в которой будет храниться проект. Там будет создана директория с именем набора, которое мы зададим позже, и там же будут храниться все файлы, которые будут использоваться в процессе работы.

[![Стартовое меню GRASS. Выбор директории для хранения проекта](/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_01.png)](/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_01.png "Стартовое меню GRASS. Выбор директории для хранения проекта")

По умолчанию доступна демонстрационная область "demolocation", данные которой хранятся в домашней директории пользователя, папке <i>grassdata</i>. Рекомендуется сразу выбрать новую папку. После выбора новой директории становятся неактивными все кнопки, кроме "New" у блока с областями. В появившемся по её нажатию окне называем область ("location") произвольным подходящим именем (рекомендуется использовать только латинские символы и не без пробелов). Title может быть произвольным. В примере будет использован набор данных LC80110462013131 [загрузить](http://earthexplorer.usgs.gov/download/options/4923/LC80110462013131LGN01), охватывающий юго-восточное побережье о.Куба, поэтому используется имя Cuba.

[![Окно создания новой локации](/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_02.png)](/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_02.png "Окно создания новой локации")

После нажатия на кнопку "Далее" GRASS предложит выбрать систему координат для создаваемой области. Правильнее всего будет зачитать её напрямую из наших наборов данных (опция "Read projection and datum terms from a georeferenced data file"). Можно также указать код EPSG или выбрать проекцию из списка.

[![Выбор системы координат](/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_03.png)](/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_03.png "Выбор системы координат")

GRASS выведет параметры импортированной проекции. Проверяем их на адекватность и нажимаем "Finish".

[![Описание проекции](/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_04.png)](/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_04.png "Описание проекции")

После этого появляется предложение сразу импортировать растр в созданный набор. Пока лучше отказаться, хотя утвердительный ответ ничего не испортит. Также будет предложено создать набор геоданных ("mapset") и задать вычислительный регион ("region"). Набор геоданных создаем, а регион лучше зададим позже, после того как импортируем все необходимые растры.

## <a id="Импорт_данных"></a>Импорт данных

Теперь, когда среда подготовлена, можно приступать к работе. Для начала следует импортировать все исходные изображения в рабочий каталог. Используем модуль [r.in.gdal](http://grass.osgeo.org/grass70/manuals/r.in.gdal.html) (в меню <i>File - Import raster data - Common formats import</i>).

[![Функция импорта растровых данных](/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_05.png)](/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_05.png "Функция импорта растровых данных")

В открывшемся окне указываем путь и выбираем все нужные нам файлы. Активируем флаг <i>Add imported layers into layer tree</i> (Добавить импортированные слои в список слоёв).

[![Окно импорта растровых данных](/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_06.png)](/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_06.png "Окно импорта растровых данных")

```
r.in.gdal input=G:\data\image_proc\Cuba\input\LC80110462013131LGN01_B1.TIF output=LC80110462013131LGN01_B1
```

В основном окне программы переходим на вкладку <i>Map layers</i> и видим там все добавленные слои. Отключаем их для быстродействия.

<div class="thumb tnone"><div class="thumbinner" style="width:524px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_07.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_07.png" decoding="async" width="522" height="598" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_07.png" class="internal" title="Увеличить"></a></div>Дерево слоёв и окно просмотра</div></div></div>

Для визуализации из командной строки можно воспользоваться командами [d.mon](http://grass.osgeo.org/grass70/manuals/d.mon.html) и [d.rast](http://grass.osgeo.org/grass70/manuals/d.rast.html):

```
d.mon wx0
d.rast LC80110462013131LGN01_B1
```

Далее необходимо задать регион с помощью модуля [g.region](http://grass.osgeo.org/grass70/manuals/g.region.html). Для этого обращаемся в меню <i>Settings - Region - Set Region</i>.

<div class="thumb tnone"><div class="thumbinner" style="width:402px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_08.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_08.png" decoding="async" width="400" height="59" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_08.png" class="internal" title="Увеличить"></a></div>Функция "задать регион"</div></div></div>

Поскольку все изображения одного набора данных Landsat точно соответствуют друг другу геометрически, в качестве региона можно выбрать любой из стандартных каналов (один) в поле \[multiple\] <i>Set Region to match raster map(s)</i> ("установить регион в соответствии с растровой картой"). Оговоримся, что на этом этапе следует выбрать канал с разрешением 30 метров (т.е. любой, кроме 8-го, панхроматического).

<div class="thumb tnone"><div class="thumbinner" style="width:402px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_09.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_09.png" decoding="async" width="400" height="387" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_09.png" class="internal" title="Увеличить"></a></div>Меню определения региона</div></div></div>

```
g.region raster=LC80110462013131LGN01_B2
```

Шаг с выбором региона отдельной функцией можно расценивать как избыточный, так как на этапе импорта данных в r.in.gdal можно установить флаг <i>Extend region extents based on new dataset</i> ("изменить регион в соответствии с импортируемым набором данных") (-e), однако время от времени возникает необходимость поменять регион вручную.

## <a id="Радиометрическая_калибровка"></a>Радиометрическая калибровка

Первым важным шагом при обработке данных Landsat является радиометрическая калибровка. Не следует путать её с более сложной и не реализуемой пользовательскими силами процедуры радиометрической коррекции. В загруженном наборе данных Landsat каждый пиксель хранит безразмерное нормализованное значение (Digital Number / DN), полученное после преобразований "сырых" значений, зарегистрированных сенсором спутника. В каждом независимом наборе данных (и даже в разных каналах одного и того же набора) эти числа могут оказываться совершенно несопоставимыми, они не несут непосредственного физического смысла, поэтому обрабатывать такие данные не принято (только в целях визуального дешифрирования). Однако существуют способы, с помощью которых можно, используя метаданные набора, пересчитать DN в один из двух физических параметров — отражательную способность (reflectance) или спектральную энергетическую яркость (radiance). [Немного мат. части из официальной документации](http://landsat.usgs.gov/Landsat8_Using_Product.php). Осуществить такие преобразования можно двумя способами: с помощью модуля [i.landsat.toar](http://grass.osgeo.org/grass70/manuals/i.landsat.toar.html) или с помощью калькулятора растров [r.mapcalc](http://grass.osgeo.org/grass70/manuals/r.mapcalc.html). Для того, чтобы убедиться, что <i>i.landsat.toar</i> не совершает ничего магического, рассчитаем <i>radiance</i> обоими способами, сравнив результаты.

Итак, i.landsat.toar. Модуль работает последовательно с каждым загруженным каналом. Запускаем его через меню <i>Imagery - Satellite images tools - Landsat DN to radiance/reflectance</i>.

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_10.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_10.png" decoding="async" width="500" height="279" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_10.png" class="internal" title="Увеличить"></a></div>Функция пересчета DN в radiance/reflectance</div></div></div>

Во вкладке <i>required</i> ("обязательные") задаем <i>basename</i> ("базовое имя") для исходных и выходных снимков. Для исходных это строка, которая должна полностью совпадать с именами загруженных вами снимков, только без цифры канала, которую модуль будет подставлять автоматически. В рассматриваемом примере: LC80110462013131LGN01_B. Для выходных — произвольная понятная вам строка. Разумеется, желательно, чтобы по ней был понятен характер хранимой информации. Например, в нашем примере это <i>toar_refl_B</i> (результирующие растры будут иметь имена toar_refl_B1, toar_refl_B2 и т.д.).

<div class="thumb tnone"><div class="thumbinner" style="width:498px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_11.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_11.png" decoding="async" width="496" height="396" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_11.png" class="internal" title="Увеличить"></a></div>Вкладка reqiured модуля i.landsat.toar</div></div></div>

Во вкладке <i>metadata</i> достаточно указать путь к файлу метаданных (в примере LC80110462013131LGN01_MTL.txt). Параметры сенсора и прочие параметры модуль автоматически прочитает из него.

<div class="thumb tnone"><div class="thumbinner" style="width:495px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_12.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_12.png" decoding="async" width="493" height="392" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_12.png" class="internal" title="Увеличить"></a></div>Вкладка metadata модуля i.landsat.toar</div></div></div>

Во вкладке <i>optional</i> ключевой флаг отвечает за тип результатов. По умолчанию модуль рассчитывает отражательную способность (reflectance), для расчета же энергетической яркости (radiance) нужно отметить флаг <i>Output at-sensor radiance isntead of reflectance for all bands</i> ("рассчитать яркость вместо отражательной способности для всех каналов").

Примечание: если у вас возникает необходимость перезаписать какие-либо из уже существующих файлов, практически в каждом модуле (во вкладке <i>Optional</i> или где-нибудь еще) доступен флаг "Allow output files overwrite existing files" (в командной строке за это отвечает опция "--overwrite" или её короткий вариант "--o"). Ещё примечание: флаг <i>verbose module output</i> (подробный вывод), также доступный во вкладке <i>Optional</i>, позволяет получать детализированный отчет о ходе выполнения операции. В командной строке этой цели служит опция "--verbose" или её короткий вариант "--v".

<div class="thumb tnone"><div class="thumbinner" style="width:496px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_13.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_13.png" decoding="async" width="494" height="397" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_13.png" class="internal" title="Увеличить"></a></div>Вкладка options модуля i.landsat.toar</div></div></div>

```
i.landsat.toar --overwrite --verbose input=LC80110462013131LGN01_B output=toar_refl_B metfile=G:\data\image_proc\Cuba\input\LC80110462013131LGN01_MTL.txt
```

После запуска программа будет выполнять последовательное преобразование всех растров до последнего существующего в рабочей области канала (в нашем случае включительно до 8-го панхроматического) . Если вы не импортировали какие-то каналы на предыдущих этапах, то модуль сообщит об ошибке: "Unable to open header file for raster map..." Это не должно вас напугать, всё что мы добавили — благополучно обработано.

Обратим также внимание на параметр <i>Esun</i>. В документации к <i>i.landsat.toar</i> указано, что результаты без параметра <i>Esun</i> дают приблизительно такие же значения, как и с ним, и сообщение вида "WARNING: ESUN evaluated from REFLECTANCE_MAXIMUM_BAND", как и вышеупомянутая ошибка, не стоит ваших переживаний.

<div class="thumb tnone"><div class="thumbinner" style="width:500px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_14.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_14.png" decoding="async" width="498" height="462" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_14.png" class="internal" title="Увеличить"></a></div>Command output модуля i.landsat.toar</div></div></div>

Сейчас мы произвели расчет отражательной способности (reflectance). Для расчета спектральной яркости (radiance) достаточно переименовать выходные слои в поле "Prefix for output raster maps" (toar_radiance_B) и на вкладке <i>Optional</i> поставить выше упоминавшийся флаг <i>Output at-sensor radiance instead of reflectance for all bands</i> (-r). Запускаем модуль еще раз, получаем искомое.

```
i.landsat.toar -r --overwrite --verbose input=LC80110462013131LGN01_B output=toar_radiance_B metfile=G:\data\image_proc\Cuba\input\LC80110462013131LGN01_MTL.txt
```

Теперь обещанные развлечения с калькулятором растров. Согласно документации, radiance рассчитывается по следующей формуле:

```
Lλ = ((Lmax - Lmin)/(Qcalmax - Qcalmin))*(Qcal - Qcalmin) + Lmin
```

где Lλ — количество приходящего излучения; Lmin — количество приходящего излучения, которое после масштабирования становится Qmin; Lmax — количество приходящего излучения, которое после масштабирования становится Qmax; Qcalmin — минимальное калиброванное значение DN (0 или 1); Qcalmax — максимальное калиброванное значение DN; Qcal — калиброванное значение рассчитываемого пикселя (собственно DN). Все константы можно найти в файле метаданных, например Qcalmin (Qcalmax) записаны как QUANTIZE_CAL_MIN(MAX)\_BAND_channel number, а Lmin (Lmax) как RADIANCE_MIN(MAX)\_BAND_channel number.

```
...
    QUANTIZE_CAL_MAX_BAND_1 = 65535
    QUANTIZE_CAL_MIN_BAND_1 = 1
    QUANTIZE_CAL_MAX_BAND_2 = 65535
    QUANTIZE_CAL_MIN_BAND_2 = 1
    QUANTIZE_CAL_MAX_BAND_3 = 65535
    QUANTIZE_CAL_MIN_BAND_3 = 1
...
    RADIANCE_MAXIMUM_BAND_1 = 744.89569
    RADIANCE_MINIMUM_BAND_1 = -61.51373
    RADIANCE_MAXIMUM_BAND_2 = 762.78229
    RADIANCE_MINIMUM_BAND_2 = -62.99081
    RADIANCE_MAXIMUM_BAND_3 = 702.89734
    RADIANCE_MINIMUM_BAND_3 = -58.04549
...
```

Теперь откроем калькулятор растров (модуль r.mapcalc) через <i>Raster — Raster map calculator</i>.

<div class="thumb tnone"><div class="thumbinner" style="width:276px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_15.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_15.png" decoding="async" width="274" height="237" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_15.png" class="internal" title="Увеличить"></a></div>Запуск калькулятора растров</div></div></div>

Для примера запишем формулу для второго канала, взяв соответствующие значения из файла метаданных. Сохраним результат в растр <i>mapc_radian_B2</i>.

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_16.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_16.png" decoding="async" width="500" height="387" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_16.png" class="internal" title="Увеличить"></a></div>Ввод формулы в калькуляторе растров</div></div></div>

```
r.mapcalc expression='mapc_radian_B2=(762.78229-(-62.99081))/(65535-1)*(LC80110462013131LGN01_B2-1)+(-62.99081)'
```

Больше ничего настраивать не нужно. Запускаем и получаем новый растр. Добавим radiance-версии второго канала в список слоёв на экране через <i>File - Map Display - Add multiple rasters or vectors</i>.

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_17.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_17.png" decoding="async" width="500" height="104" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_17.png" class="internal" title="Увеличить"></a></div>Функция добавления слоёв на карту</div></div></div>

Теперь самое интересное — сравнение результатов! Выделяем интересующие нас слои в списке ("toar_radian_B2" и "mapc_radian_B2").

<div class="thumb tnone"><div class="thumbinner" style="width:498px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_18.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_18.png" decoding="async" width="496" height="142" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_18.png" class="internal" title="Увеличить"></a></div>Выделенные слои, которые будут сравниваться</div></div></div>

В окне Map Display активируем инструмент "Query raster/vector maps".

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_19.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_19.png" decoding="async" width="500" height="40" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_19.png" class="internal" title="Увеличить"></a></div>Инструмент получения информации</div></div></div>

Кликаем в произвольном месте рабочей области, и в появившемся окне видим, что значения в любой точке у обоих растров идентичные. Что и требовалось доказать!

<div class="thumb tnone"><div class="thumbinner" style="width:424px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_20.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_20.png" decoding="async" width="422" height="402" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_20.png" class="internal" title="Увеличить"></a></div>Окно с выводом значений пикселя</div></div></div>

## <a id="Атмосферная_коррекция"></a>Атмосферная коррекция

Получаемые съемочной системой данные о подстилающей поверхности и объектах на ней, очевидно, являются искаженными из-за влияния множества факторов, среди которых основной — атмосфера, сложная и неоднородная среда. Ясно, что для корректной обработки необходимо максимально подробно учесть эти искажения, восстановив "истинное лицо" объектов на земной поверхности, именно для этого применяется так называемая <b>Атмосферная коррекция</b>. Чтобы учесть влияние атмосферы, его нужно как-то смоделировать, или, выражаясь корректнее, смоделировать поведение отраженной солнечной радиации на пути от объекта до съемочной аппаратуры. В GRASS (модуль [i.atcorr](http://grass.osgeo.org/grass70/manuals/i.atcorr.html)) реализована довольно сложная и подробная модель 6S (Second Simulation of a Satellite Signal in the Solar Spectrum). [документация](http://6s.ltdri.org/pages/manual.html). Ей мы и попробуем воспользоваться.

Существует множество других методов атмосферной коррекции, из которых большим авторитетом пользуется FLAASH, реализованный в ENVI. Для хотя бы примерной оценки полученных в GRASS результатов мы сравним значения NDVI, рассчитанные по данным после коррекций методами 6S и FLAASH.

Хотелось бы отметить, что проведение процедуры атмосферной коррекции не является гарантом получения достоверных данных об объектах. Откровенно говоря, никто не может обещать, что результат не окажется ещё более искаженным, чем исходный. Но всё же обычно при аккуратной и внимательной настройке модуля атмосферной коррекции результат оказывается более приемлемым.

В соответствии с документацией к модулю <i>i.atcorr</i> для начала необходимо создать конфигурационный файл для метода 6S. Для улучшения результатов предварительно добудем данные по рельефу и атмосферным условиям на исследуемую территорию (модель 6S во многом опирается на эти данные, хотя они и являются опциональными).

Данные о рельефе можно брать, например, [отсюда](http://srtm.csi.cgiar.org/SELECTION/inputCoord.asp) или [отсюда](/qa/srtm/) (SRTM). Импортируем их как обычные растровые слои. В примере использованы наборы данных [srtm_21_08](/data/srtm-tif/srtm_21_08.zip) и [srtm_21_09](/data/srtm-tif/srtm_21_09.zip).

Оценку состояния атмосферы можно посмотреть [здесь](http://aeronet.gsfc.nasa.gov/cgi-bin/type_piece_of_map_opera_v2_new) и [здесь](https://giovanni.gsfc.nasa.gov/giovanni/#service=TmAvMp&amp;starttime=&amp;endtime=&amp;variableFacets=dataFieldDiscipline%3AAerosols%3BdataFieldMeasurement%3AAerosol%20Optical%20Depth%3BdataProductTimeInterval%3Adaily%3BdataFieldWavelength%3A550.0%3B). В частности, нам нужен параметр оптической толщины аэрозолей для диапазона 550 нм (только число, наборы данных не нужны). В нашем случае значение параметра 0.120.

В качестве одного из параметров необходимо будет указать среднюю высоту (помимо самой ЦМР). Рассчитаем её с помощью модуля [r.univar](http://grass.osgeo.org/grass70/manuals/r.univar.html). Запускаем его через меню <i>Raster - Reports and statistics - Univariate raster statistics</i> или через командную строку во вкладке <i>Command Console</i>:

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_21.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_21.png" decoding="async" width="500" height="115" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_21.png" class="internal" title="Увеличить"></a></div>Запуск модуля r.univar</div></div></div>

В появившемся окне выбираем слой с рельефом (ЦМР).

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_22.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_22.png" decoding="async" width="500" height="400" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_22.png" class="internal" title="Увеличить"></a></div>Модуль r.univar. Выбор растрового слоя с ЦМР</div></div></div>

```
r.univar map=Cuba_SRTM
```

Запускаем модуль и отслеживаем результат работы во вкладке <i>Command output</i>. Запоминаем (записываем) значение средней высоты (mean).

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_23.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_23.png" decoding="async" width="500" height="402" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_23.png" class="internal" title="Увеличить"></a></div>Результат работы модуля r.univar</div></div></div>

Также нам понадобятся координаты центра снимка. Если набор исходных данных был загружен с сайта EarthExplorer, то при выборе снимка указывались географические координаты центра сцены. Можете быстро найти свою сцену по имени.

<div class="thumb tnone"><div class="thumbinner" style="width:380px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_23_1.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_23_1.png" decoding="async" width="378" height="127" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_23_1.png" class="internal" title="Увеличить"></a></div>EarthExplorer. Координаты центра сцены</div></div></div>

Создаем файл с параметрами для 6S (например atcorr.txt). Это обыкновенный текстовый документ, где одна строка — один параметр (в жестком порядке). Разные каналы корректируются отдельно (то есть процедуру придется повторить несколько раз). Рассмотрим файл конфигурации для нашей сцены, для синего канала (B2).

```
18					— читаем следующую строку как положение спутника Landsat8
05 11 15.48 -75.722 20.187		— месяц | день | время GMT | долгота | широта
2					— атмосферная модель
1					— аэрозольная модель
0					— не указываем видимость
0.120					— параметр оптической толщины аэрозолей для диапазона 550 нм
-0.244					— средняя высота над уровнем моря в км (с обратным знаком)
-1000					— означает, что сенсор находится на борту спутника
116					— индекс соответствующего канала Landsat 8 (здесь - синий)
```

Первая строка — это "Geometrical conditions". В сущности, здесь — разные сенсоры. Landsat 7 (ETM+) имеет код <i>8</i>, а используемый нами Landsat 8 (OLI) — код <i>18</i>. В зависимости от указанного кода формат второй строки будет отличаться (см. таблицу в документации). Во второй строке (для Landsat 8) указывается время (в формате GMT) и координаты центра сцены в десятичных долях градусов с соответствующим знаком для широты и долготы. Время извлекается из файла метаданных (строка SCENE_CENTER_TIME):

```
SCENE_CENTER_TIME = 15:28:49.4315057Z
```

Координаты получаются указанным выше способом.

Далее следуют важные параметры, требующие от вас некоторой смекалки. Это атмосферная модель, выбираемая из семи стандартных вариантов:

```
0	Поглощение отсутствует
1	Тропики
2	Средние широты (лето)
3	Средние широты (зима)
4	Субарктические широты (лето)
5	Субарктические широты (зима)
6	Стандарт US 62
```

Существует возможность задать собственную модель на основе, к примеру, измерений радиозондом.

Следующая строка - аэрозольная модель. Ее также можно выбрать из семи стандартных вариантов:

```
0	Нет аэрозолей
1	Континентальная модель
2	Приморская модель
3	Модель для урбанизированных территорий
4	Модель для пустыни (Shettle)
5	Горение биомассы (biomass burning)
6	Стратосферная модель
```

Здесь тоже возможно задать собственную модель на основе различных параметров.

Понятно, что в подавляющем большинстве случаев придётся выбирать из стандартных и атмосферную, и аэрозольную модели.

Следующий параметр — <i>Aerosol concentration model (visibility)</i>, т.е. модель концентрации аэрозолей. Если у вас есть измеренный метеорологическими методами показатель оптической видимости, достаточно указать его (одно число). Если его нет (что вероятнее), следует указать в качестве параметра видимости "0", а в следующей строке записать параметр оптической толщины (optical depth), добытый ранее на порталах NASA.

Далее записывается средняя высота исследуемой местности над уровнем моря в километрах (с обратным знаком), извлеченная из ЦМР на предыдущем этапе.

Следующий параметр указывает положение съемочной аппаратуры. В случае спутниковых съемок параметр будет всегда иметь значение "-1000". Наземным наблюдениям соответствует "0".

Последний параметр — индекс используемого канала. Для основных каналов Landsat 8 (OLI) используются следующие индексы:

```
B2 - 116
B3 - 117
B4 - 118
B5 - 120
B6 - 122
B7 - 123
B8 - 119 (Панхроматический)
```

Подробнее обо всех этих параметрах можно прочесть в документации к модулю <i>i.atcorr</i>.

Теперь можно, собственно, запускать модуль <i>i.atcorr</i>. Для этого воспользуемся меню (<i>Imagery - Satellite images tools - Atmospheric correction) или вкладкой </i>Command Console<i>:</i>

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_24.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_24.png" decoding="async" width="500" height="116" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_24.png" class="internal" title="Увеличить"></a></div>Запуск модуля i.atcorr</div></div></div>

В поле указания входного растрового слоя будем поочередно записывать откалиброванные ранее снимки (рекомендуется использовать reflectance). Указываем путь к файлу <i>atcorr.txt</i>, нажимаем кнопку "Load", указываем соответствующий индекс канала (загруженный файл конфигурации можно редактировать прямо в окне <i>i.atcorr</i>). Это необходимо проделать со всеми каналами, которые в дальнейшем мы собираемся использовать для построения индексов и проведения классификаций (в рассматриваемом примере со 2 по 7).

<div class="thumb tnone"><div class="thumbinner" style="width:479px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_25.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_25.png" decoding="async" width="477" height="503" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_25.png" class="internal" title="Увеличить"></a></div>Модуль i.atcorr</div></div></div>

Во вкладке <i>Input</i> необходимо обратить внимание на параметр "Input range". По умолчанию он установлен в интервале от 0 до 255. Это минимальное и максимальное значения оптической плотности по всему растру (в нашем случае значение reflectance). Дело в том, что алгоритм 6S принимает в качестве входного параметра ограниченный диапазон значений, который в дальнейшем будет приведен к значениям \[0..1\]. Укажем его, используя метаданные соответствующего канала. Для этого в списке слоев в контекстном меню слоя выбираем <i>Metadata</i>, вызывая модуль [r.info](http://grass.osgeo.org/grass70/manuals/r.info.html).

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_26.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_26.png" decoding="async" width="500" height="377" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_26.png" class="internal" title="Увеличить"></a></div>Вызов метаданных через контекстное меню слоя</div></div></div>

```
r.info map=toar_refl_B2
```

Находим строку "Range of data".

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_27.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_27.png" decoding="async" width="500" height="401" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_27.png" class="internal" title="Увеличить"></a></div>Метаданные</div></div></div>

Обычно диапазон значений для reflectance близок к единице. Обратим внимание, что в случае, когда максимальное значение меньше 1, GRASS автоматически приведет входной интервал <i>i.atcorr</i> к виду "от 0 до 255". В нашем случае подобная ситуация происходит сразу с несколькими каналами. Опытным путем было установлено, что модуль осуществляет автоматические отбрасывание знаков после запятой, поэтому мы имеем полное право ввести сразу округленные целочисленные границы. Также не забываем отметить флаг атрибута (-r), <i>Input raster map converted to reflectance</i> ("исходные данные конвертированы в отражательную способность"). Соответственно, запускаем модуль без этого флага, если корректируем radiance.

<div class="thumb tnone"><div class="thumbinner" style="width:472px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_28.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_28.png" decoding="async" width="470" height="476" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_28.png" class="internal" title="Увеличить"></a></div>Настройки модуля i.atcorr</div></div></div>

```
i.atcorr -r --overwrite --verbose input=toar_refl_B2 range=0,1 elevation=Cuba_SRTM parameters=G:\data\image_proc\Cuba\atcorr.txt output=atcorr_refl_B2 rescale=0,255
```

Стоит отметить, что на выходе получаются значения, приведенные к диапазону, указанному в atcorr output.

<div class="thumb tnone"><div class="thumbinner" style="width:474px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_29.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_29.png" decoding="async" width="472" height="410" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_29.png" class="internal" title="Увеличить"></a></div>Настройки модуля i.atcorr - вкладка output</div></div></div>

Если сравнить результаты до и после коррекции, они будут значительно отличаться. Это необходимо учитывать, и каждый канал приводить к одинаковым диапазонам. Опытным путём было установлено, что результаты расчетов индексов и других производных не зависят от выбранного диапазона.

Аналогично следует поступить со всеми остальными каналами, проявив внимательность при указании диапазонов и создании конфигурационного файла 6S. Атмосферную коррекцию можно считать законченной.

## <a id="Расчет_индекса_NDVI"></a>Расчет индекса NDVI

О том, что такое NDVI и зачем нужен этот индекс, замечательно написано в [этой статье](/qa/ndvi/).

Существуют разные взгляды на то, как правильнее строить вегетационные индексы: по radiance или по reflectance (главное не в DN!). Вы можете поэкспериментировать. В примере мы воспользуемся полученными на прошлом шаге скорректированными с учётом атмосферы данными reflectance.

Для расчета индекса снова откроем растровый калькулятор <i>r.mapcalc</i>, в котором, для удобства используем разделы 'insert existing raster map' и 'operators' и вводим выражение, не забыв указать имя выходного слоя (в нашем случае "ndvi_refl").

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_30.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_30.png" decoding="async" width="500" height="386" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_30.png" class="internal" title="Увеличить"></a></div>Расчет NDVI в r.mapcalc</div></div></div>

```
r.mapcalc expression='ndvi_refl=(atcorr_refl_B5 - atcorr_refl_B4)/(atcorr_refl_B5 + atcorr_refl_B4)'
```

В сущности, результат получен. Для того, чтобы раскрасить растр NDVI в принятую для этого индекса цветовую схему, воспользуемся модулем [r.colors](http://grass.osgeo.org/grass70/manuals/r.colors.html) (запуск через <i>Command Console</i>, либо через контекстное меню слоя, пункт <i>Set Color Table</i> (Задать цветовую таблицу)). Убедитесь, что в основной вкладке указаны нужные наборы данных, т.е. рассчитанные NDVI.

<div class="thumb tnone"><div class="thumbinner" style="width:476px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_31.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_31.png" decoding="async" width="474" height="498" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_31.png" class="internal" title="Увеличить"></a></div>Окно модуля r.color</div></div></div>

Собственно цветовая шкала задается на вкладке <i>Define</i>. Поскольку индекс NDVI является классическим продуктом, в GRASS есть заранее заготовленная шкала ("ndvi").

<div class="thumb tnone"><div class="thumbinner" style="width:470px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_32.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_32.png" decoding="async" width="468" height="506" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_32.png" class="internal" title="Увеличить"></a></div>Выбор цветовой шкалы NDVI</div></div></div>

```
r.colors ndvi_refl,ndvi_FLAASH color=ndvi
```

В результате наше посчитанное по reflectance индексное изображение выглядит следующим образом:

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_33.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_33.png" decoding="async" width="500" height="373" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_33.png" class="internal" title="Увеличить"></a></div>Визуализированный с цветовой таблицей NDVI</div></div></div>

### <a id="Сравнение_результатов_с_расчетами_в_ENVI_после_FLAASH"></a>Сравнение результатов с расчетами в ENVI после FLAASH

Для проверки результатов мы посчитали индекс NDVI также в среде ENVI 5.1, предварительно применив к набору исходных данных алгоритм атмосферной коррекции FLAASH. В GRASS существует несколько возможностей сравнить растровые изображения, начиная от простого визуального или попиксельного сравнения и заканчивая расчетом корреляции через модуль [d.correlate](http://grass.osgeo.org/grass70/manuals/d.correlate.html). Мы воспользуемся модулем [r.what](http://grass.osgeo.org/grass70/manuals/r.what.html), который позволяет простым способом осуществить попиксельное сравнение. Запустить его, помимо консольной команды, можно через меню: <i>Raster - Query Raster Maps - Query values by coordinates</i>.

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_34.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_34.png" decoding="async" width="500" height="104" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_34.png" class="internal" title="Увеличить"></a></div>Запуск модуля r.what</div></div></div>

Выбираем слои для сравнения (соответственно NDVI, рассчитанный в GRASS по reflectance, и в ENVI).

<div class="thumb tnone"><div class="thumbinner" style="width:496px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_35.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_35.png" decoding="async" width="494" height="371" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_35.png" class="internal" title="Увеличить"></a></div>Выбор слоёв в модуле r.what</div></div></div>

```
r.what map=ndvi_refl,ndvi_FLAASH points=Cuba_check_pts
```

Результат выдается в консольном виде. Мы обойдемся визуальной оценкой, хотя понятно, что по двум рядам значений вполне можно посчитать статистику. Видно, что в целом результаты очень близкие (третья колонка - данные после FLAASH, четвертая - после ATCORR).

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_36.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_36.png" decoding="async" width="500" height="393" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_36.png" class="internal" title="Увеличить"></a></div>Попиксельное сравнение индексов после 6S и FLAASH</div></div></div>

## <a id="Паншарпенинг"></a>Паншарпенинг

Паншарпенинг (pan-sharpening, сокращение от "panchromatic sharpening") — процедура увеличения разрешения стандартных каналов (для Landsat 8 это каналы с разрешением 30 метров) по данным панхроматического канала (15 метров). Обычно используется для получения более детального изображения, синтезированного в естественных цветах. При работе с результатами паншарпенинга следует учитывать, что процедура существенно изменяет свойства изображения с точки зрения спектральных характеристик снимка, что, в свою очередь, ощутимо повлияет на результаты классификации. Обычно алгоритм используются для улучшения качества визуального дешифрирования, более точного создания обучающих выборок для классификаций, а также для иллюстрирования различных материалов.

Для начала, чтобы получить возможность визуально оценить эффективность этой и следующих процедур, создадим синтезированное изображение в естественных цветах для исходных 30-метровых каналов. Чтобы обеспечить более выразительную цветовую гамму, можно перед синтезом воспользоваться модулем [i.colors.enhance](http://grass.osgeo.org/grass70/manuals/i.colors.enhance.html), выполняющим автоматическую балансировку цветов для последующего синтеза в естественных цветах. При работе с ним можно поэкспериментировать с флагами и опциями (особое внимание следует уделить параметру <i>strength</i> (рекомендуемые значения от 90 до 99)). Модуль <i>i.colors.enhance</i> не создает новых наборов данных, модифицируя исходные, заданные в параметрах red, green и blue.

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_ice.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_ice.png" decoding="async" width="500" height="424" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_ice.png" class="internal" title="Увеличить"></a></div>Окно модуля i.colors.enhance</div></div></div>

```
i.colors.enhance red=LC80110462013131LGN01_B4 green=LC80110462013131LGN01_B3 blue=LC80110462013131LGN01_B2 strength=98
```

Собственно синтез осуществляется с применением модуля [r.composite](http://grass.osgeo.org/grass70/manuals/r.composite.html) (<i>Raster - Manage colors - Create RGB</i>), в котором достаточно указать растры соответствующих каналов (B2, B3, B4) и имя выходного слоя.

<div class="thumb tnone"><div class="thumbinner" style="width:533px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_composite_rgb.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_composite_rgb.png" decoding="async" width="531" height="467" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_composite_rgb.png" class="internal" title="Увеличить"></a></div>Окно модуля r.composite</div></div></div>

```
r.composite red=LC80110462013131LGN01_B4 green=LC80110462013131LGN01_B3 blue=LC80110462013131LGN01_B2 output=rgb
```

В результате синтеза исходных каналов, сбалансированных с помощью <i>i.color.enhance</i>, получается такое изображение:

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_composite_rgb_enhance.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_composite_rgb_enhance.png" decoding="async" width="700" height="558" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_composite_rgb_enhance.png" class="internal" title="Увеличить"></a></div>Сбалансированное исходное изображение. Синтез в естественных цветах</div></div></div>

Теперь приступим к работе с панхроматическим снимком. Для этого необходимо, в первую очередь, изменить регион нашего рабочего пространства, так как в нём устанавливается не только пространственный охват, но и размеры изображения (для 8-го канала оно вдвое больше, чем у остальных стандартных). Для этого с помощью уже знакомого модуля <i>g.region</i> (в меню <i>Region - Set Region</i>) нужно выбрать новый источник данных (B8). Либо просто воспользоваться командой:

```
g.region raster=LC80110462013131LGN01_B8
```

Будем работать с исходными файлами (автоматически сбалансированными, но без калибровки и коррекции). После того, как мы сменили регион, нужно изменить диапазон значений у всех предполагаемых к использованию файлов, т.е. у стандартных каналов (например, для синтеза в естественных цветах — B2,B3,B4), а также у канала B8, на единый диапазон \[0;255\]. Это связано с особенностями работы модуля [i.pansharpen](http://grass.osgeo.org/grass70/manuals/i.pansharpen.html), с помощью которого мы и будем осуществлять увеличение детализации. Согласно документации, в качестве исходных данных для него предполагается использование только 8-битных растров. Мы поэкспериментировали и убедились в том, что без предварительной процедуры изменения диапазона действительно ничего не выйдет. Поэтому запускаем модуль [r.rescale](http://grass.osgeo.org/grass70/manuals/r.rescale.html) через меню <i>Raster - Change category values and labels - rescale</i> и на вкладке <i>Required</i> указываем преобразуемые слои и диапазон.

<div class="thumb tnone"><div class="thumbinner" style="width:495px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_38.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_38.png" decoding="async" width="493" height="453" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_38.png" class="internal" title="Увеличить"></a></div>Модуль r.rescale</div></div></div>

```
r.rescale input=LC80110462013131LGN01_B2 output=255_B2 to=0,255
```

Далее запускаем модуль <i>i.pansharpen</i> (в меню <i>Imagery - Pan sharpening</i>). На вкладке <i>Required</i> указываем растры, которые будут использованы как красный, синий и зелёный каналы для результирующего изображения (в нашем случае B4, B3, B2), имя для выходных растров (их будет три), а также метод для паншарненинга. На вкладке <i>Optional</i> можно установить флаг <i>Rebalance</i>, что может дать интересные результаты, но в примере обойдемся без него. После нескольких экспериментов более приемлемым нам показался результат, полученный с помощью метода IHS.

<div class="thumb tnone"><div class="thumbinner" style="width:492px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_39.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_39.png" decoding="async" width="490" height="500" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_39.png" class="internal" title="Увеличить"></a></div>Модуль i.pansharpen</div></div></div>

```
i.pansharpen red=255_B4 green=255_B3 blue=255_B2 pan=255_B8 output=pansharp method=ihs
```

После выполнения команды будут созданы три одноканальных изображения, имеющих имена с ключами \_red, \_blue, \_green. Теперь нужно их объединить для синтезирования детального изображения в естественных цветах с помощью уже знакомого модуля <i>r.composite</i>.

<div class="thumb tnone"><div class="thumbinner" style="width:492px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_40.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_40.png" decoding="async" width="490" height="468" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_40.png" class="internal" title="Увеличить"></a></div>Модуль r.composite для синтеза результатов pan sharpening</div></div></div>

```
r.composite red=pansharp_red green=pansharp_green blue=pansharp_blue output=panrgb
```

Создание детализированного изображение окончено.

Сравним фрагмент исходного сбалансированного RGB с результатом процедуры паншарпенинга.

<div class="thumb tnone"><div class="thumbinner" style="width:902px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_rgb_pan_compar.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_rgb_pan_compar.png" decoding="async" width="900" height="247" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_rgb_pan_compar.png" class="internal" title="Увеличить"></a></div>Pan Sharpening. Исходное (слева) и результирующее (справа) изображения</div></div></div>

## <a id="Создание_масок_воды_и_облаков"></a>Создание масок воды и облаков

Процедура выделения воды и облаков может показаться ненужной или избыточной, однако подобная задача возникает часто. Такие маски помогают проводить процедуру классификации, оценивать площади недоступных из-за облаков территорий и территорий водоёмов. Существуют различные подходы к решению этой задачи, мы познакомимся с одним из них. Для выделения воды рассчитаем индекс "Water Ratio Index" (WRI) с помощью уже знакомого нам растрового калькулятора. Индекс WRI рассчитывается по формуле:

```
(GREEN + RED) / (NIR + SWIR)
```

Воспользуемся растровым калькулятором "r.mapcalc", а в качестве исходных данных используем откорректированные ранее методом 6S растры со значениями reflectance.

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_44.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_44.png" decoding="async" width="500" height="384" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_44.png" class="internal" title="Увеличить"></a></div>Расчет индекса WRI</div></div></div>

```
r.mapcalc expression=wri=(atcorr_refl_B3 + atcorr_refl_B4)/(atcorr_refl_B5 + atcorr_refl_B6)
```

Оценив полученный растр, выбираем диапазон значений, в который попадает вода. Индекс WRI очень явно выделяет её, в нашем случае это значения больше либо равные 1.0. Для выделения пикселей только со значением большим или равным 1.0 снова воспользуемся калькулятором растров.

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_45.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_45.png" decoding="async" width="500" height="387" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_45.png" class="internal" title="Увеличить"></a></div>Выделение пикселей со значениями >= 1.0</div></div></div>

```
r.mapcalc expression='wri_water=if(wri>=1.0,1,null())'
```

Также выделим в воду значения "No Data" с любого изображения, полученного после атмосферной коррекции (затем, при создании карты, мы почистим полученные векторные маски). В "No Data" после атмосферной коррекции обратились все пиксели, которые не попали на сушу и, соответственно, не имели значения рельефа из SRTM. Для снимков, целиком охваченных ЦМР, такой проблемы не возникнет. Осуществляем задуманное снова с помощью калькулятора растров.

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_46.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_46.png" decoding="async" width="500" height="386" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_46.png" class="internal" title="Увеличить"></a></div>Выделение пикселей со значением No Data</div></div></div>

```
r.mapcalc expression='wri_nodata=if(isnull(atcorr_refl_B2),1,null())'
```

Для создания маски облаков воспользуемся изображением с ключом \_BQA (в нашем случае LC80110462013131LGN01_BQA). Найдем в [таблице стандартных значений пикселей для Landsat 8](https://landsat.usgs.gov/qualityband) нужные значения для "Cloud" и "Cirrus", которые встречаются на нашем снимке, и создадим маску облаков через растровый калькулятор. Выражение выглядит следующим образом:

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_47.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_47.png" decoding="async" width="500" height="388" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_47.png" class="internal" title="Увеличить"></a></div>Выделение пикселей со стандартными значениями из документации Landsat 8 для _BQA</div></div></div>

```
r.mapcalc expression='cloudmask=if( LC80110462013131LGN01_BQA==53248,1,null()  ) ||| if( LC80110462013131LGN01_BQA==28672,1,null() ) ||| if( LC80110462013131LGN01_BQA==28704,1,null() )'
```

Примечание: при работе в командной строке в среде Windows оператор ||| может вызывать конфликт интерпретации. В таком случае вы можете воспользоваться ещё одним способом запуска команд в GRASS: создайте текстовый файл (например, "cloud.txt") и запишите в него команду:

```
expression=cloudmask=if( LC80110462013131LGN01_BQA==53248,1,null()  )||| if( LC80110462013131LGN01_BQA==28672,1,null() )||| if( LC80110462013131LGN01_BQA==28704,1,null() )
```

Затем из командной строки GRASS выполните команду, указав вместо "cloud.txt" абсолютный путь к созданному текстовому файлу:

```
r.mapcalc file=cloud.txt
```

Такой подход часто бывает полезным.

Итак, мы получили маски воды и облаков в растровом виде и отдельно друг от друга. Маска воды нам пригодится в векторном виде, поэтому следует конвертировать её в вектор. Затем объединим полученные слои и зададим результат в качестве векторной маски.

Для преобразования растра в вектор воспользуемся модулем [r.to.vect](http://grass.osgeo.org/grass70/manuals/r.to.vect.html) (<i>Raster - Map type conversions - Raster to vector</i>), задав соответствующие параметры. Проделывая эту процедуру дважды, получаем слои "water_mask" и "cloud_mask".

<div class="thumb tnone"><div class="thumbinner" style="width:477px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_48.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_48.png" decoding="async" width="475" height="448" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_48.png" class="internal" title="Увеличить"></a></div>Модуль r.to.vect</div></div></div>

```
r.to.vect input=wri_water output=water_mask type=area
```

Теперь объединяем эти векторные слои с помощью модуля [v.patch](http://grass.osgeo.org/grass70/manuals/v.patch.html) (<i>Vector - Overlay Vector maps - Patch Vector maps</i>) в слой <i>mask</i>.

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_50.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_50.png" decoding="async" width="500" height="459" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_50.png" class="internal" title="Увеличить"></a></div>Модуль v.patch</div></div></div>

```
v.patch input=water_mask,cloudmask,wri_nodata output=cw_mask
```

Полученный слой:

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_51.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_51.png" decoding="async" width="500" height="433" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_51.png" class="internal" title="Увеличить"></a></div>Векторная маска воды и облаков</div></div></div>

Если предполагается сразу перейти к процедуре классификации, следует установить полученный слой как маску через модуль [r.mask](http://grass.osgeo.org/grass70/manuals/r.mask.html) ("Raster - Mask"). Нужно выбрать вкладку <i>Vector</i>, указать слой <i>mask</i> в графе "Name of vector map to use as mask", а также на вкладке <i>Create</i> установить флаг <i>Create inverse mask</i> ("инвертировать маску") (-i), иначе нам останется доступным только то, что попадет под маску, хотя мы добиваемся обратного эффекта.

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_49.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_49.png" decoding="async" width="500" height="349" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_49.png" class="internal" title="Увеличить"></a></div>Модуль r.mask</div></div></div>

```
r.mask -i vector=cw_mask
```

## <a id="Классификация_без_обучения"></a>Классификация без обучения

Переходя к задаче классификации, начнём с метода неконтролируемой классификации как наиболее простого. Во-первых, необходимо создать группу и подгруппу снимков, по которым будет проводиться классификация. Запускаем модуль [i.group](http://grass.osgeo.org/grass70/manuals/i.group.html) (<i>Imagery - Develop images and groups - Create/edit group</i>). Создаем группу "atcorr_group", включая туда все растры, которые мы получили после атмосферной коррекции, а также любые другие, какие вам могут пригодиться в дальнейшей работе с группами. Нажимаем "Apply". Теперь создаем подгруппу, где выбираем (в нашем случае) все корректированные каналы со 2 по 7 — они будут использоваться как факторы классификации.

<div class="thumb tnone"><div class="thumbinner" style="width:434px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_group_1.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_group_1.png" decoding="async" width="432" height="396" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_group_1.png" class="internal" title="Увеличить"></a></div>Модуль i.group - Создание группы</div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:398px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_group_2.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_group_2.png" decoding="async" width="396" height="250" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_group_2.png" class="internal" title="Увеличить"></a></div>Модуль i.group - Добавление слоёв в группу</div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:433px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_group_3.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_group_3.png" decoding="async" width="431" height="396" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_group_3.png" class="internal" title="Увеличить"></a></div>Модуль i.group - Применение параметров новой группы</div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:434px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_group_4.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_group_4.png" decoding="async" width="432" height="395" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_group_4.png" class="internal" title="Увеличить"></a></div>Модуль i.group - Создание подгруппы и выбор слоёв</div></div></div>

```
i.group group=atcorr_group subgroup=atcorr_subgroup input=atcorr_refl_B2,atcorr_refl_B3,atcorr_refl_B4,atcorr_refl_B5,atcorr_refl_B6,atcorr_refl_B7
```

Сама неконтролируемая классификация выполняется в два этапа. Сначала необходимо сгенерировать так называемые сигнатуры с помощью модуля [i.cluster](http://grass.osgeo.org/grass70/manuals/i.cluster.html) ("Imagery - classify image - clustering input for unsupervised classification"). Задаем необходимые параметры на вкладках <i>Required</i> и <i>Settings</i>. Здесь все зависит от характера данных, многие параметры подбираются только через многочисленные эксперименты. Даже сами создатели модуля говорят о существовании "магических чисел" ("magic numbers"), которые подбираются чисто эмпирически (хотя, безусловно, они имеют конкретный алгоритмический смысл). Основной параметр — количество классов ("Initial number of classes").

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_53.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_53.png" decoding="async" width="500" height="419" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_53.png" class="internal" title="Увеличить"></a></div>Модуль i.cluster. Вкладка Required</div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_54.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_54.png" decoding="async" width="500" height="415" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_54.png" class="internal" title="Увеличить"></a></div>Модуль i.cluster. Вкладка Settings</div></div></div>

```
i.cluster group=atcorr_group subgroup=atcorr_subgroup signaturefile=cluster_sign classes=6
```

Далее запускаем модуль [i.maxlik](http://grass.osgeo.org/grass70/manuals/i.maxlik.html) (<i>Imagery - Classify image - Maximum likelihood classification (MLC)</i>). Настраивать здесь ничего не нужно, просто указываем имя файла сигнатур, сгенерированного на предыдущем шаге.

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_55.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_55.png" decoding="async" width="500" height="491" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_55.png" class="internal" title="Увеличить"></a></div>Модуль i.maxlik</div></div></div>

```
i.maxlik group=atcorr_group subgroup=atcorr_subgroup signaturefile=cluster_sign output=clusters_6
```

В результате получается классифицированное изображение, степень интерпретируемости которого сильно зависит от характера местности и подобранных параметров.

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_56.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_56.png" decoding="async" width="500" height="369" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_56.png" class="internal" title="Увеличить"></a></div>Результат классификации без обучения</div></div></div>

## <a id="Классификация_с_обучением"></a>Классификация с обучением

Классификация с обучением — более сложный метод, предполагающий создание обучающих выборок. Оговоримся, что качественная классификация предполагает широкое использование дополнительной информации: картографических материалов, данных полевых наблюдений, ландшафтных описаний и так далее. Даже создание базового набора обучающих выборок на совершенно незнакомую территорию вряд ли увенчается успехом. Кроме того, любые результаты перед использованием необходимо верифицировать. В примере демонстрируется техническая составляющая процесса, авторы не ставили перед собой задачи получения детального и высококачественного результата.

Итак, для проведения классификации с обучением нам понадобятся обучающие полигоны. Их можно как создать в GRASS, так и импортировать уже существующие. Главное, чтобы тип данных поля, отвечающего за разделение полигонов на классы, был числовым. Импортируются векторные данные аналогично растровым. Рассмотрим создание собственных полигонов в среде GRASS. Создадим векторный файл с помощью меню <i>Vector - Develop Vector maps - Create new vector map</i>. В открывшемся окне введем название слоя, атрибут менять не будем, для нашей задачи подойдут категории.

<div class="thumb tnone"><div class="thumbinner" style="width:434px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_57.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_57.png" decoding="async" width="432" height="178" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_57.png" class="internal" title="Увеличить"></a></div>Создание векторного слоя</div></div></div>

Созданный слой добавился в список слоев, отображаемых на экране.

Для удобства создания обучающих полигонов подгрузим полученный ранее растр с результатами паншарпенинга. Откроем режим <i>Digitize</i> в окне отображения и слева в маленьком окне выберем наш слой. Обратите внимание на наличие в этом окне пункта "New vector layer", использование которого является альтернативным способом создать векторный слой (откроется диалог, аналогичный вышеприведенному).

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_58.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_58.png" decoding="async" width="500" height="390" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_58.png" class="internal" title="Увеличить"></a></div>Режим Digitize</div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_59.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_59.png" decoding="async" width="500" height="388" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_59.png" class="internal" title="Увеличить"></a></div>Инструмент создания объектов и кнопка настроек</div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_new_vect.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_new_vect.png" decoding="async" width="500" height="96" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_new_vect.png" class="internal" title="Увеличить"></a></div>Выбор слоя или создание нового</div></div></div>

До начала векторизации зайдем в настройки. Нам нужно, чтобы полигоны замыкались по окончанию (флаг <i>Close boundary</i> на вкладке <i>General</i>), также нужно настроить присваивание категории созданному объекту (<i>Category mode - manual entry</i> на вкладке <i>Attributes</i>).

<div class="thumb tnone"><div class="thumbinner" style="width:434px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_60.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_60.png" decoding="async" width="432" height="615" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_60.png" class="internal" title="Увеличить"></a></div>Настройки векторизации. Вкладка General</div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:436px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_61.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_61.png" decoding="async" width="434" height="623" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_61.png" class="internal" title="Увеличить"></a></div>настройки векторизации. Вкладка Attributes</div></div></div>

При таком подходе удобно векторизовать по классам: устанавливаем в поле "category number" (вкладка <i>Attributes</i>) значение категории '1' и создадим столько, сколько нужно, полигонов, относящихся к данному классу. Затем изменяем category number на 2, векторизуем полигоны второго класса, и так далее. С количеством классов необходимо определиться заранее, руководствуясь объемами имеющейся вспомогательной информации и общим характером местности. Для примера мы выбрали всего пять общих категорий: урбанизированные территории, растительность, сельскохозяйственные угодья, земли без растительного покрова, не классифицируемые без вспомогательных данных территории. По окончанию нажмем кнопку выхода из режима векторизации, согласившись сохранить изменения, и получаем векторный слой.

Модуль классификации работает с обучающими полигонами в растровом формате. Поэтому нам нужно совершить преобразование с помощью модуля [v.to.rast](http://grass.osgeo.org/grass70/manuals/v.to.rast.html) (<i>Vector - Map type conversions - Vector to raster</i>). Никаких особенных настроек он не предполагает:

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_62.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_62.png" decoding="async" width="500" height="452" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_62.png" class="internal" title="Увеличить"></a></div>Модуль v.to.rast</div></div></div>

```
v.to.rast input=classes output=classes use=cat
```

Далее запускаем модуль [i.gensigset](http://grass.osgeo.org/grass70/manuals/i.gensigset.html) (<i>Imagery - Classify Image - Input for supervised SMAP</i>), который позволит сгенерировать сигнатуры для классификации с обучением. Особое внимание обратите на параметр <i>maximum number of sub-signtures in any class</i> на вкладке <i>Optional</i>, изменение которого существенно влияет на результат. Первоначальную классификацию можно провести с настройками по умолчанию, задав только опции на вкладке <i>Required</i>, а именно выбор слоя с обучающей выборкой, группы и подгруппы наборов классифицируемых данных и имени выходного файла. После получения первичного результата можно будет начать эксперименты с другими настройками.

<div class="thumb tnone"><div class="thumbinner" style="width:479px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_63.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_63.png" decoding="async" width="477" height="465" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_63.png" class="internal" title="Увеличить"></a></div>Модуль i.gensigset</div></div></div>

```
i.gensigset trainingmap=classes group=atcorr_group subgroup=atcorr_subgroup signaturefile=smap_sign
```

Теперь запускаем модуль [i.smap](http://grass.osgeo.org/grass70/manuals/i.smap.html) (<i>Imagery - Classify image - Sequential maximum a posteriori classification (SMAP)</i>). Задаем знакомые параметры на вкладке <i>General</i>. На вкладке <i>Optional</i> можно установить флаг "Use maximum likelihood estimation". Возможно, для ваших данных это будет решающим моментом (в любом случае поэкспериментируйте с флагом и без него).

<div class="thumb tnone"><div class="thumbinner" style="width:496px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_64.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_64.png" decoding="async" width="494" height="468" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_64.png" class="internal" title="Увеличить"></a></div>Модуль i.smap</div></div></div>

```
i.smap group=atcorr_group subgroup=atcorr_subgroup signaturefile=smap_sign output=smap_classify
```

Как только мы получаем удовлетворительный результат (путем всевозможных комбинаций доступных параметров), переходим к постклассификации. В процессе, возможно, вы поймете, что следует модифицировать обучающие выборки.

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_67.jpg" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_67.jpg" decoding="async" width="500" height="382" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_67.jpg" class="internal" title="Увеличить"></a></div>Классифицированное изображение</div></div></div>

## <a id="Постклассификация"></a>Постклассификация

Постклассификация — это во многом субъективный, но важный этап. Мы воспользуемся методом "скользящего окна" для того, чтобы избавиться от всевозможных "шумов" (отдельных пикселей) и генерализовать полученный результат. Запускаем модуль [r.neighbors](http://grass.osgeo.org/grass70/manuals/r.neighbors.html) (<i>Raster - Neighborhood analysis - Moving window</i>). Заполняем обязательные поля на вкладке <i>Required</i> (растр для фильтрации, имя для результирующего растра) и переходим к выбору фильтра (вкладка <i>Neighborhood</i>). В нашем случае, когда каждый пиксель имеет всего 5-7 (может быть меньше или больше, в зависимости от количества классов) возможных значений, определенных однозначно, и не может быть никаких промежуточных вариантов, больше всего подходит метод <i>mode</i>, который присваивает пикселю значение, которое чаще всего встречается среди его соседей. Результат сильно зависит от размера фильтра (кстати, значение может быть только нечетным, иначе будет ошибка). Для примера мы остановились на размере 7х7 (Neighborhood size = 7).

<div class="thumb tnone"><div class="thumbinner" style="width:474px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_65.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_65.png" decoding="async" width="472" height="497" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_65.png" class="internal" title="Увеличить"></a></div>Модуль r.neighbors. Вкладка Required</div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:479px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_66.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_66.png" decoding="async" width="477" height="498" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_66.png" class="internal" title="Увеличить"></a></div>Модуль r.neighbors. Вкладка Neighborhood</div></div></div>

```
r.neighbors input=smap_classify output=map_1 method=mode size=7
```

В результате получаем заметно отфильтрованное изображение:

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_70.jpg" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_70.jpg" decoding="async" width="500" height="381" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_70.jpg" class="internal" title="Увеличить"></a></div>Отфильтрованное изображение</div></div></div>

Также, если вы хотите сравнить результаты нескольких методов, то в <i>Name of output</i> можно через запятую перечислить несколько имен (по количеству используемых методов), а во вкладке <i>Neighborhood</i> установить несколько флагов (названия присваиваются соответственно по порядку методов). Конечный результат можно, при необходимости, перевести в вектор уже знакомыми вам методами,. Подгрузив на карту векторный слой воды, мы получим практически готовую карту.

## <a id="Карта"></a>Карта

В сущности, задача решена, остается только оформить карту на выходе (если это требуется, конечно). GRASS не является идеальной средой для оформления макетов карт, поэтому мы использовали для этих целей открытую ГИС [QGIS](http://qgis.org/ru/site/). В общем-то, можно использовать любой удобный для вас инструмент, вплоть до обыкновенного векторного редактора. Подразумевается, что мы произвели предварительное преобразование результатов постклассификации в векторный формат с помощью уже использовавшегося модуля <i>r.to.vect</i>. Далее из GRASS можно экспортировать (с помощью модуля [v.out.ogr](http://grass.osgeo.org/grass70/manuals/v.out.ogr.html) (<i>File - Export Vector map - Common Export formats</i>) этот векторный слой конечного результата постклассификации. При экспорте нежелательно устанавливать флаг напротив <i>Also export features without category…</i> (также экспортировать объекты без категории) на вкладке <i>Selection</i>, только если вы знаете, что полигоны без категорий вам тоже необходимы). Если вы экспортируете результаты в шейп-файл (ESRI SHP), то также не забудьте выгрузить и файл .prj, установив соответствующий флаг во вкладке <i>Creation</i>. Дополнительно мы экспортировали в шейп-файл слой воды, который создавался на этапе маскирования.

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_67.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_67.png" decoding="async" width="500" height="296" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_67.png" class="internal" title="Увеличить"></a></div>Модуль v.out.ogr. Вкладка Required</div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_68.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_68.png" decoding="async" width="500" height="296" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_68.png" class="internal" title="Увеличить"></a></div>Модуль v.out.ogr. Вкладка Selection</div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_69.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_69.png" decoding="async" width="500" height="296" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_69.png" class="internal" title="Увеличить"></a></div>Модуль v.out.ogr. Вкладка Creation</div></div></div>

```
v.out.ogr -e input=cuba_map output=cuba format=ESRI_Shapefile
```

Экспортированные данные оформляются в удобной для вас среде. В нашем случае в QGIS была получена карта такого вида:

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_74_new.jpg" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_74_new.jpg" decoding="async" width="500" height="424" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_74_new.jpg" class="internal" title="Увеличить"></a></div>Оформленная в QGIS карта</div></div></div>

В случае использования для оформления именно QGIS можно пропустить шаг с экспортом данных модулем <i>v.out.ogr</i> и воспользоваться штатным модулем поддержки GRASS (доступен в модулях QGIS по умолчанию). Он позволяет открыть набор геоданных и добавлять на карту векторные и растровые слои.

<div class="thumb tnone"><div class="thumbinner" style="width:302px;"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_grass_qgis.png" class="image"><img alt="" src="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_grass_qgis.png" decoding="async" width="300" height="135" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass7-landsat8-processing/Grass7_landsat8_processing_grass_qgis.png" class="internal" title="Увеличить"></a></div>Поддержка GRASS в QGIS. Инструменты добавления данных</div></div></div>
