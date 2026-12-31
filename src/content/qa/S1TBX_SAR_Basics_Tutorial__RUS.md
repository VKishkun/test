---
title: 'Sentinel-1 Toolbox. Основы SAR. Учебник (перев. S1TBX SAR Basics Tutorial)'
created: 2015-11-25
authors:
  - name: 'gisprogrammer'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=17597'
forumThread: 20519
---

*Перевод оригинального учебника [SAR Basics with the Sentinel-1 Toolbox](http://sentinel1.s3.amazonaws.com/docs/S1TBX%20SAR%20Basics%20Tutorial.pdf) Copyright © 2015 Array Systems Computing Inc. <http://www.array.ca/> <https://sentinel.esa.int/web/sentinel/toolboxes>*

*При переводе скриншоты и названия элементов управления программного обеспечения приведены в соответствие с ESA SNAP Desktop версии 2.0 с установленным набором инструментов Sentinel-1 Toolbox (S1TBX) версии 2.0. Перевод выполнен максимально приближенно к оригиналу, из-за чего некоторые формулировки могут выглядеть "коряво"*.

Целью этого учебника является обеспечение начинающих и опытных пользователей дистанционного зондирования пошаговыми инструкциями по работе с данными [РСА](https://ru.wikipedia.org/wiki/%D0%A0%D0%B0%D0%B4%D0%B8%D0%BE%D0%BB%D0%BE%D0%BA%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%BD%D0%BE%D0%B5_%D1%81%D0%B8%D0%BD%D1%82%D0%B5%D0%B7%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5_%D0%B0%D0%BF%D0%B5%D1%80%D1%82%D1%83%D1%80%D1%8B) в Sentinel-1 Toolbox.

Для получения более подробной информации о параметрах оператора и алгоритмических описаний, пожалуйста, обратитесь к онлайн-помощи, доступной непосредственно в программном обеспечении.

С помощью этого учебника вы научитесь калибровать, выполнять процедуру некогерентного накопления (англ. multilook), фильтровать спекл-шум и делать поправку на местность для данных, полученных с РСА.

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Пример данных](#Пример_данных)
- [2 Открытие продукта](#Открытие_продукта)
- [3 Калибровка данных](#Калибровка_данных)
- [4 Некогерентное накопление (multilooking)](<#Некогерентное_накопление_(multilooking)>)
- [5 Фильтрация спекл-шума](#Фильтрация_спекл-шума)
- [6 Корректировка по местности](#Корректировка_по_местности)

## <a id="Пример_данных"></a>Пример данных

Примеры данных для продукта RADARSAT-2 Fine Quad-Pol, поставляемых MDA, можно найти по адресу:

- [ftp://rsat2:yvr578MM@ftp.mda.ca/Vancouver Dataset](ftp://rsat2:yvr578MM@ftp.mda.ca/Vancouver%20Dataset)

В этом учебнике мы будем использовать набор данных "Vancouver Fine Quad2 SLC". Город Ванкувер в Британской Колумбии является третьим по величине мегаполисом в Канаде, расположенным на побережье Тихого океана.

<div class="thumb tnone"><div class="thumbinner" style="width:807px;"><a href="/images/wiki/S1TBX_SAR_Basics_Tutorial__RUS/Vancouver_Fine_Quad_Frame_1_Location_in_World_Map.jpg" class="image"><img alt="" src="/images/wiki/S1TBX_SAR_Basics_Tutorial__RUS/Vancouver_Fine_Quad_Frame_1_Location_in_World_Map.jpg" decoding="async" width="805" height="249" class="thumbimage"></a>  <div class="thumbcaption">Расположение области покрытия на карте мира</div></div></div>

Скачайте и распакуйте продукт **Vancouver_R2_FineQuad2_HH_VV_HV_VH_SLC**.

*Все права на продукты и данные RADARSAT-2 принадлежат MacDonald, Dettwiler and Associates.*

## <a id="Открытие_продукта"></a>Открытие продукта

**Шаг 1 — открытие продукта:** Используйте кнопку [![Open folder.jpg](/images/wiki/S1TBX_SAR_Basics_Tutorial__RUS/Open_folder.jpg)](/images/wiki/S1TBX_SAR_Basics_Tutorial__RUS/Open_folder.jpg)**Open Product** на панели инструментов и откройте папку с продуктом **Vancouver Fine Quad RADARSAT-2**.

Выберите файл **product.xml** и нажмите **Open Product**.

Если вы не распаковывали архив, то можно открыть продукт, просто выбрав файл архива.

<div class="thumb tnone"><div class="thumbinner" style="width:754px;"><a href="/images/wiki/S1TBX_SAR_Basics_Tutorial__RUS/Open_the_product.jpg" class="image"><img alt="" src="/images/wiki/S1TBX_SAR_Basics_Tutorial__RUS/Open_the_product.jpg" decoding="async" width="752" height="435" class="thumbimage"></a>  <div class="thumbcaption">Открываем файл product.xml</div></div></div>

Во вкладке **Product Explorer** вы увидите открытые продукты. Каждый продукт состоит из метаданных и растровых каналов, а также может содержать дополнительную информацию, такую как сеть точек геодезической привязки или векторные данные.

<div class="thumb tnone"><div class="thumbinner" style="width:404px;"><a href="/images/wiki/S1TBX_SAR_Basics_Tutorial__RUS/Product_explorer.jpg" class="image"><img alt="" src="/images/wiki/S1TBX_SAR_Basics_Tutorial__RUS/Product_explorer.jpg" decoding="async" width="402" height="405" class="thumbimage"></a>  <div class="thumbcaption">Вкладка <b>Product Explorer</b></div></div></div>

Дважды щелкните на канале Intensity_VH для просмотра растровых данных.

<div class="thumb tnone"><div class="thumbinner" style="width:267px;"><a href="/images/wiki/S1TBX_SAR_Basics_Tutorial__RUS/Intensity_VH_Band.png" class="image"><img alt="" src="/images/wiki/S1TBX_SAR_Basics_Tutorial__RUS/Intensity_VH_Band.png" decoding="async" width="265" height="780" class="thumbimage"></a>  <div class="thumbcaption">Канал Intensity_VH</div></div></div>

Продукт представляет собой данные RADARSAT-2 Single Look Complex (SLC). Это изображение наклонной дальности, содержащее комплексные данные, для которых не была выполнена процедура некогерентного накопления (multilook).

Изображение может выглядеть растянутым в направлении азимута (ось у) и содержит много шума.

## <a id="Калибровка_данных"></a>Калибровка данных

Для правильной работы с данным РСА эти данные сначала должны быть откалиброваны. Это особенно необходимо при подготовке данных для мозаик, где у вас могут быть несколько продуктов данных на различных углах съемки и относительных уровнях яркости.

Калибровка радиометрически исправляет РСА изображение таким образом, чтобы значения пикселов действительно представляли значение обратного рассеяния луча радара от отражающей поверхности.

Поправки, применяемые в процессе калибровки, являются специфичными для конкретной миссии, поэтому программное обеспечение автоматически определяет на основе метаданных продукта, какой входной продукт у вас есть и то, какие поправки должны быть применены. Калибровка необходима для последующего использования данных РСА.

**Шаг 2 - Калибровка данных:** Из меню **Radar** перейдите в пункт **Radiometric** и выберете **Calibrate**.

<div class="thumb tnone"><div class="thumbinner" style="width:433px;"><a href="/images/wiki/S1TBX_SAR_Basics_Tutorial__RUS/Calibrate.png" class="image"><img alt="" src="/images/wiki/S1TBX_SAR_Basics_Tutorial__RUS/Calibrate.png" decoding="async" width="431" height="284" class="thumbimage"></a>  <div class="thumbcaption">Выбор пункта меню Calibrate</div></div></div>

Исходный продукт должен быть вновь созданным подмножеством. Результирующим продуктом будет новый файл, который вы создадите. Также необходимо выбрать каталог, в котором результирующий продукт будет сохранен.

<div class="thumb tnone"><div class="thumbinner" style="width:904px;"><a href="/images/wiki/S1TBX_SAR_Basics_Tutorial__RUS/Calibration_Dialog.jpg" class="image"><img alt="" src="/images/wiki/S1TBX_SAR_Basics_Tutorial__RUS/Calibration_Dialog.jpg" decoding="async" width="902" height="454" class="thumbimage"></a>  <div class="thumbcaption">Диалог инструмента калибровки</div></div></div>

Если вы не выберете какой-либо канал, то оператор калибровки автоматически выберет все реальные и мнимые (i, q) каналы. Снимите флажок "Сохранить в комплексе", чтобы оператор смог производить калибровку единого Sigma0-канала для реальной и мнимой пары. Вам необходимо откалибровать и хранить данные как комплексное значение в случае выполнения поляриметрической обработки.

## <a id="Некогерентное_накопление_(multilooking)"></a>Некогерентное накопление (multilooking)

Некогерентное накопление (multilooking) может быть использовано для получения продукта с условным размером пикселей изображения.

Некогерентное накопление может быть сформировано путем усреднения разрешения пикселов по дальности и/или по азимуту, повышая радиометрическое разрешение, но ухудшая пространственное разрешение.

В результате, изображение содержит меньше шума и приблизительное квадратный размер пикселя после преобразования от наклонной дальности к дальности до поверхности земли.

Некогерентное накопление является необязательным этапом, поскольку оно не требуется, когда изображения корректируется по местности.

<div class="thumb tnone"><div class="thumbinner" style="width:942px;"><a href="/images/wiki/S1TBX_SAR_Basics_Tutorial__RUS/Multilooking.jpg" class="image"><img alt="" src="/images/wiki/S1TBX_SAR_Basics_Tutorial__RUS/Multilooking.jpg" decoding="async" width="940" height="500" class="thumbimage"></a>  <div class="thumbcaption">Некогерентное накопление (multilooking) SLC продукта</div></div></div>

**Шаг 3 — Некогерентное накопление канала Intensity_VH:** Из меню **Radar**, выберите пункт **Multilooking**

<div class="thumb tnone"><div class="thumbinner" style="width:203px;"><a href="/images/wiki/S1TBX_SAR_Basics_Tutorial__RUS/Multilooking_menu.jpg" class="image"><img alt="" src="/images/wiki/S1TBX_SAR_Basics_Tutorial__RUS/Multilooking_menu.jpg" decoding="async" width="201" height="283" class="thumbimage"></a>  <div class="thumbcaption">Выбор процедуры некогерентного накопления</div></div></div>

В диалоге Multilook, выберете канал Intensity_VH для того, чтобы обрабатывать только его.

Укажите число видов по дальности, при этом число видов по азимуту будет вычислено на основе расстояния до земли и расстояния по азимуту.

<div class="thumb tnone"><div class="thumbinner" style="width:453px;"><a href="/images/wiki/S1TBX_SAR_Basics_Tutorial__RUS/Multilooking_dialog.jpg" class="image"><img alt="" src="/images/wiki/S1TBX_SAR_Basics_Tutorial__RUS/Multilooking_dialog.jpg" decoding="async" width="451" height="451" class="thumbimage"></a>  <div class="thumbcaption">Выбор канала Intensity_VH</div></div></div>

Процедура некогерентного накопления создаст квадратный пиксель дальности до земли, используя 1 вид в дальности и 3 вида по азимуту. В результате средний размер пикселя дальности до земли будет 13.95 м.

Нажмите **Run**, чтобы начать обработку.

После завершения будет создан и доступен новый продукт в **Product Explorer**.

В новом продукте откройте канал **Intensity_VH**.

<div class="thumb tnone"><div class="thumbinner" style="width:379px;"><a href="/images/wiki/S1TBX_SAR_Basics_Tutorial__RUS/Multilooked_Intensity_VH_Band.jpg" class="image"><img alt="" src="/images/wiki/S1TBX_SAR_Basics_Tutorial__RUS/Multilooked_Intensity_VH_Band.jpg" decoding="async" width="377" height="774" class="thumbimage"></a>  <div class="thumbcaption">Результирующий канал Intensity_VH</div></div></div>

Изображение выглядит более пропорционально, однако, оно по прежнему содержит большое количество шума.

## <a id="Фильтрация_спекл-шума"></a>Фильтрация спекл-шума

Спекл вызван случайной конструктивной и деструктивной интерференцией, порождающей шум как "соль и перец" по всему изображению.

Спекл-фильтры могут быть применены к данным для уменьшения количества спекл-шума за счет размытия деталей или уменьшения разрешения.

**Шаг 3 — Фильтрация спекл-шума:** Выберите продукт с некогерентным накоплением, а затем выберите **Speckle Filtering/Single Product Speckle Filter** из меню **Radar**.

<div class="thumb tnone"><div class="thumbinner" style="width:422px;"><a href="/images/wiki/S1TBX_SAR_Basics_Tutorial__RUS/Select_Single_Product_Speckle_Filtering.jpg" class="image"><img alt="" src="/images/wiki/S1TBX_SAR_Basics_Tutorial__RUS/Select_Single_Product_Speckle_Filtering.jpg" decoding="async" width="420" height="280" class="thumbimage"></a>  <div class="thumbcaption">Выбор фильтрации спекл шума для единичного продукта</div></div></div>

В диалоговом окне **Speckle Filtering** выберите спекл-фильтр Refined Lee. Фильтр Refined Lee усредняет изображение, сохраняя края.

<div class="thumb tnone"><div class="thumbinner" style="width:452px;"><a href="/images/wiki/S1TBX_SAR_Basics_Tutorial__RUS/Select_Refined_Lee.jpg" class="image"><img alt="" src="/images/wiki/S1TBX_SAR_Basics_Tutorial__RUS/Select_Refined_Lee.jpg" decoding="async" width="450" height="450" class="thumbimage"></a>  <div class="thumbcaption">Диалог фильтрации спекл шума для единичного продукта</div></div></div>

Нажмите **Run** для обработки.

Откройте вновь созданный продукт с отфильтрованным спекл-шумом.

<div class="thumb tnone"><div class="thumbinner" style="width:346px;"><a href="/images/wiki/S1TBX_SAR_Basics_Tutorial__RUS/Speckle_Filtered_Result.jpg" class="image"><img alt="" src="/images/wiki/S1TBX_SAR_Basics_Tutorial__RUS/Speckle_Filtered_Result.jpg" decoding="async" width="344" height="712" class="thumbimage"></a>  <div class="thumbcaption">Результат использования спекл-фильтра</div></div></div>

Заключительной обработкой, которую мы произведем над этим продуктом, будет корректировка по местности.

## <a id="Корректировка_по_местности"></a>Корректировка по местности

Корректировка по местности геокодирует изображение, исправляя геометрические искажения РСА с использованием цифровой модели высот (DEM) и производит продукт в картографической проекции.

Геокодирование корректирует изображение из геометрии наклонной дальности или расстояния до земли в картографическую систему координат. Геокодирование по местности включает в себя использование цифровой модели высот (DEM) для коррекции геометрических эффектов, присущих РСА, таких как **эффект складки** (foreshortening), **переналожение** (layover) и **тени** (shadow).

**Эффект складки**

- Период времени, в котором склон облучается передаваемым импульсом энергии радара, определяет длину уклона на радарном снимке.
- Это приводит к сокращению склона местности на радарном снимке во всех случаях за исключением, когда локальный угол склонения (θ) близок к 90°.

**Переналожение**

- Когда верхняя часть склона местности ближе к радарной платформе, чем нижняя, она будет записана раньше.
- Последовательность, в которой изображаются точки вдоль местности, производит изображение, которое получается перевернутым.
- Переналожение радара зависит от разницы в расстоянии наклонной дальности между верхней и нижней частями элемента.

**Тени**

- Задняя часть склона загораживается от отраженного луча, порождая отсутствие возвращаемой области, т.е. радарную тень.

Последствия этих искажений можно увидеть ниже. Расстояние между 1 и 2 могут оказаться короче, чем следует, и возврат для 4 может произойти до возврата для 3 из-за высоты.

<div class="thumb tnone"><div class="thumbinner" style="width:694px;"><a href="/images/wiki/S1TBX_SAR_Basics_Tutorial__RUS/SAR_Geometric_Effects.png" class="image"><img alt="" src="/images/wiki/S1TBX_SAR_Basics_Tutorial__RUS/SAR_Geometric_Effects.png" decoding="async" width="692" height="496" class="thumbimage"></a>  <div class="thumbcaption">Геометрические эффекты РСА</div></div></div>

**Шаг 4 — Корректировка по местности:** Выберите продукт с некогерентным накоплением и спекл-фильтрованный продукт, а затем выберите **Range-Doppler Terrain Correction** из меню **Radar/Geometric/Terrain Correction**.

<div class="thumb tnone"><div class="thumbinner" style="width:802px;"><a href="/images/wiki/S1TBX_SAR_Basics_Tutorial__RUS/Select_Range-Doppler_Terrain_Correction.png" class="image"><img alt="" src="/images/wiki/S1TBX_SAR_Basics_Tutorial__RUS/Select_Range-Doppler_Terrain_Correction.png" decoding="async" width="800" height="345" class="thumbimage"></a>  <div class="thumbcaption">Выбор инструмента корректировки по местности</div></div></div>

По умолчанию, для корректировки по местности используется SRTM 3-sec DEM. Программа автоматически определит необходимые тайлы DEM и скачает их автоматически с интернет-серверов.

Картографическая проекция по умолчанию - Географическая Широта/Долгота.

<div class="thumb tnone"><div class="thumbinner" style="width:620px;"><a href="/images/wiki/S1TBX_SAR_Basics_Tutorial__RUS/Terrain_Correction_Dialog.png" class="image"><img alt="" src="/images/wiki/S1TBX_SAR_Basics_Tutorial__RUS/Terrain_Correction_Dialog.png" decoding="async" width="618" height="725" class="thumbimage"></a>  <div class="thumbcaption">Диалог корректировки по местности</div></div></div>

Нажмите **Run** для обработки.

<div class="thumb tnone"><div class="thumbinner" style="width:797px;"><a href="/images/wiki/S1TBX_SAR_Basics_Tutorial__RUS/Terrain_Corrected_Image.png" class="image"><img alt="" src="/images/wiki/S1TBX_SAR_Basics_Tutorial__RUS/Terrain_Corrected_Image.png" decoding="async" width="795" height="855" class="thumbimage"></a>  <div class="thumbcaption">Откорректированное по местности изображение</div></div></div>

Для просмотра изображения в шкале децибелов кликните правой кнопкой мыши на скорректированный по местности канал **Intensity_VH** и выберите **Linear to/from dB** для конвертации данных, используя виртуальный канал.

<div class="thumb tnone"><div class="thumbinner" style="width:486px;"><a href="/images/wiki/S1TBX_SAR_Basics_Tutorial__RUS/Select_Linear_to_from_dB.png" class="image"><img alt="" src="/images/wiki/S1TBX_SAR_Basics_Tutorial__RUS/Select_Linear_to_from_dB.png" decoding="async" width="484" height="423" class="thumbimage"></a>  <div class="thumbcaption">Выбор Linear to/from dB</div></div></div>

Будет создан новый канал, основанный на выражении 10\*log10(Intensity_VH)

<div class="thumb tnone"><div class="thumbinner" style="width:487px;"><a href="/images/wiki/S1TBX_SAR_Basics_Tutorial__RUS/New_Intensity_VH_dB_band.png" class="image"><img alt="" src="/images/wiki/S1TBX_SAR_Basics_Tutorial__RUS/New_Intensity_VH_dB_band.png" decoding="async" width="485" height="114" class="thumbimage"></a>  <div class="thumbcaption">Новый канал Intensity_VH_dB</div></div></div>

Дважды кликните на канале Intensity_VH_dB для того, чтобы открыть его.

<div class="thumb tnone"><div class="thumbinner" style="width:803px;"><a href="/images/wiki/S1TBX_SAR_Basics_Tutorial__RUS/Terrain_Corrected_Band_in_dB.png" class="image"><img alt="" src="/images/wiki/S1TBX_SAR_Basics_Tutorial__RUS/Terrain_Corrected_Band_in_dB.png" decoding="async" width="801" height="843" class="thumbimage"></a>  <div class="thumbcaption">Откорректированный по местности канал в децибелах</div></div></div>
