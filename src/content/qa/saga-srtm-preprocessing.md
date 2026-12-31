---
title: 'Первичная обработка данных SRTM в ГИС SAGA'
ann: 'Возможная последовательность шагов по подготовке данных SRTM к тематическому анализу в ГИС SAGA.'
created: 2013-06-13
authors:
  - name: 'Дарья Свидзинская'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=13162'
forumThread: 13909
---

Глобальная цифровая модель высот Shuttle Radar Topography Mission (далее – ЦМВ SRTM), находящаяся в открытом доступе с 2003 года, — общедоступный набор геоданных, активно применяющийся в прикладных исследованиях различной направленности. Ее популярность обуславливается простотой получения, практически глобальным охватом и соответствием запросам среднемасштабного картографирования. По разным оценкам, <sup id="cite_ref-1" class="reference"><a href="#cite_note-1">&#91;1&#93;</a></sup> детальность рельефа, представленного данными SRTM, в целом соответствует таковой на топографических картах масштабов 1:100 000 — 1:50 000.

Четвертое поколение данных SRTM<sup id="cite_ref-2" class="reference"><a href="#cite_note-2">&#91;2&#93;</a></sup> прошло несколько стадий обработки, позволивших повысить исходное качество. Основной целью этих улучшений было заполнение пробелов, характерных для территорий со сложным рельефом, поверхностей занятых водными объектами и прочих типов местностей, плохо поддающихся радарной съемке (например, пустынь). Для этого применялись несколько интерполяционных алгоритмов, а в роли вспомогательных источников использовались локальные и национальные ЦМР более высокого разрешения.

Однако, чтобы оценить пригодность ЦМВ для целей геоморфометрического анализа, рекомендуется дать ответы на следующие вопросы ([Reuter et al., 2008](http://www.sciencedirect.com/science/article/pii/S0166248108000044)):

- насколько точно представлены неровности поверхности (микро- и мезорельеф)?
- насколько точно представлена «гидрологическая» форма земной поверхности (вогнутые/ выпуклые формы рельефа, эрозия/ аккумуляция, дивергентность/ конвергентность потока воды)?
- насколько точно могут быть определены реальные тальвеги и водоразделы?
- насколько согласованы измерения высотных отметок по всей территории исследования?

Оценив с таких позиций данные SRTM можно сделать вывод, что их практическое применение все еще усложняется наличием погрешностей, связанных с технологией получения, т.к. обработка не была направлена на их устранение. К таким в первую очередь следует отнести искажения связанные с неоднородностью земного покрова (растительность, застройка), высокочастотный шум (флуктуации отраженного сигнала) и ложные впадины – их совокупное влияние искажает представление о реальном рельефе местности и усложняет моделирование процессов перераспределения вещества и энергии. Поэтому прежде чем приступить к анализу данных SRTM, рекомендуется провести их предварительную обработку, направленную на ([Reuter et al., 2008](http://www.sciencedirect.com/science/article/pii/S0166248108000044)):

- удаление грубых ошибок и артефактов;
- улучшение аппроксимации рельефа;
- улучшение аппроксимации гидрологических/ экологических процессов (таких как перераспределение поверхностного стока, солнечной радиации, отложений и т.д.).

Рассмотрим более детально одну из возможных последовательностей шагов первичной подготовки данных SRTM в ГИС SAGA. В качестве примера используем фрагмент данных [SRTM 44_03](http://srtm.csi.cgiar.org/SRT-ZIP/SRTM_V41/SRTM_Data_GeoTiff/srtm_44_03.zip), полученный из каталога [CGIAR-CSI](http://srtm.csi.cgiar.org/) для листа топокарты масштаба 1:100 000 [M-37-121](http://sunsite.berkeley.edu/EART/x-ussr/100k/M-37-121.jpg), предварительно прошедшего процедуру [привязки](/qa/georef-saga/).

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Импорт данных](#Импорт_данных)
- [2 Обрезка фрагмента](#Обрезка_фрагмента)
- [3 Перепроецирование и ресэмплинг](#Перепроецирование_и_ресэмплинг)
- [4 Фильтрация](#Фильтрация)
- [5 Гидрологическая коррекция](#Гидрологическая_коррекция)
- [6 Ссылки по теме](#Ссылки_по_теме)

## <a id="Импорт_данных"></a>Импорт данных

SAGA использует собственный формат растровых данных SAGA Grid – \*.sgrd, поэтому данные GeoTIFF для начала нужно импортировать с помощью модуля `Import/ Export – GDAL/ OGR => GDAL: Import Raster`. В диалоговом окне укажем путь к основному файлу с расширением \*.tif и нажмем `Okay`.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_01.png" class="image"><img alt="Saga dem prep 01.png" src="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_01.png" decoding="async" width="700" height="244" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_01.png" class="internal" title="Увеличить"></a></div></div></div></div>

По окончании работы модуля на вкладке `Data` появится новый элемент – откройте его в карте двойным щелчком мыши по имени *srtm_44_03*. Обратите внимание на такие свойства растра как охват по широте/ долготе, количество строк и столбцов, значения NoData, минимальные и максимальные отметки высот.

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_02.png" class="image"><img alt="Saga dem prep 02.png" src="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_02.png" decoding="async" width="500" height="379" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_02.png" class="internal" title="Увеличить"></a></div></div></div></div>

Через контекстное меню слоя сохраните импортированный файл в формате SAGA Grid (\*.sgrd).

<div class="thumb tright"><div class="thumbinner" style="width:302px;"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_03.png" class="image"><img alt="Saga dem prep 03.png" src="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_03.png" decoding="async" width="300" height="348" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_03.png" class="internal" title="Увеличить"></a></div></div></div></div> <div class="thumb tright"><div class="thumbinner" style="width:402px;"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_04.png" class="image"><img alt="Saga dem prep 04.png" src="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_04.png" decoding="async" width="400" height="116" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_04.png" class="internal" title="Увеличить"></a></div></div></div></div>

## <a id="Обрезка_фрагмента"></a>Обрезка фрагмента

Поскольку область нашего интереса ограничивается одним листом топокарты, который по охвату намного меньше фрагмента ЦМВ SRTM 5°×5°, для удобства дальнейшей работы обрежем его в соответствии с координатами листа. Для этого воспользуемся модулем `Grid – Tools => Cutting [interactive]`. Для запуска этого интерактивного модуля в диалоговом окне необходимо указать растр, над которым будут производиться манипуляции.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_05.png" class="image"><img alt="Saga dem prep 05.png" src="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_05.png" decoding="async" width="700" height="242" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_05.png" class="internal" title="Увеличить"></a></div></div></div></div>

После активации модуля в окне сообщений появится уведомление <span style="color:green"><i>Interactive module execution has been started</i></span>. Для начала ввода координат инструментом [![Saga georef action.png](/images/wiki/_shared/Saga_georef_action.png)](/images/wiki/_shared/Saga_georef_action.png) – `Action` щелкните в любой точке карты. В появившемся окне можно ввести координаты прямоугольника, охватывающего область интереса, – в нашем случае введем координаты углов листа топокарты в десятичных градусах.

<span style="color:red"><b>NB</b></span> По мере ввода значения координат автоматически корректируются программой в соответствии с разрешением (рядами и колонками) растра. Также нужный участок можно выделить, щелкнув и протянув по нужной области мышью.

Нажав `Okay`, вы увидите, что на вкладке `Data` появился новый растр – обратите внимание, как отличаются его координаты, число рядов и колонок от исходного.

<div class="thumb tright"><div class="thumbinner" style="width:302px;"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_06.png" class="image"><img alt="Saga dem prep 06.png" src="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_06.png" decoding="async" width="300" height="274" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_06.png" class="internal" title="Увеличить"></a></div></div></div></div> <div class="thumb tright"><div class="thumbinner" style="width:302px;"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_07.png" class="image"><img alt="Saga dem prep 07.png" src="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_07.png" decoding="async" width="300" height="186" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_07.png" class="internal" title="Увеличить"></a></div></div></div></div>

Теперь остановите работу модуля, убрав галочку в пункте меню `Modules => Cutting [interactive]`. Согласившись с окончанием работы модуля, вы получите уведомление <span style="color:green"> <i>Interactive module execution has been stopped</i></span>.

[<img alt="Saga dem prep 08.png" src="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_08.png" decoding="async" width="200" height="307">](/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_08.png)

Сохраните новый растр через контекстное меню слоя `Save As…` под удобным именем, например *srtm_m-37-121_gcs.sgrd*. Исходный фрагмент теперь можно закрыть, воспользовавшись контекстным меню `Close`.

Двойным щелчком откроем новый растр: чтобы отрегулировать цветовую шкалу изображения в соответствии с диапазоном значений слоя выберите из контекстного меню пункт `Classification => Set Range to Minimum/ Maximum`.

[<img alt="Saga dem prep 09.png" src="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_09.png" decoding="async" width="600" height="404">](/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_09.png)

## <a id="Перепроецирование_и_ресэмплинг"></a>Перепроецирование и ресэмплинг

Данные SRTM распространяются в географической СК на основе эллипсоида WGS-84, поэтому для дальнейшего анализа их необходимо перевести в спроецированную СК. Для этого воспользуемся уже знакомым по привязке топокарт модулем `Projection – Proj.4 => Proj.4 (Dialog, Grid)`. В его диалоговом окне сначала введем параметры исходной проекции `Source Projection Parameters`: выберем географическую СК и датум WGS-84, оставив без изменений прочее.

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_10.png" class="image"><img alt="Saga dem prep 10.png" src="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_10.png" decoding="async" width="500" height="593" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_10.png" class="internal" title="Увеличить"></a></div></div></div></div>

В качестве исходного растра выберем *srtm_m-37-121_gcs* и перейдем к диалогу параметров результирующей проекции.

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_11.png" class="image"><img alt="Saga dem prep 11.png" src="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_11.png" decoding="async" width="500" height="308" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_11.png" class="internal" title="Увеличить"></a></div></div></div></div>

В нем стандартными средствами опишем соответствующую зону проекции UTM по аналогии с тем, как это делалось во время привязки листа топокарты.

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_12.png" class="image"><img alt="Saga dem prep 12.png" src="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_12.png" decoding="async" width="500" height="623" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_12.png" class="internal" title="Увеличить"></a></div></div></div></div>

После нажатия `Okay`, мы вернемся в основной диалог, где в качестве метода передискретации значений выберем билинейную интерполяцию. Данный способ хорошо подходит для континуальных данных (в каковым относится и поле высот), поскольку определяет новое значение ячейки на основе средневзвешенного расстояния от центров 4-х ближайших исходных ячеек, что, в свою очередь, приводит к незначительному сглаживанию данных.

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_13.png" class="image"><img alt="Saga dem prep 13.png" src="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_13.png" decoding="async" width="500" height="309" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_13.png" class="internal" title="Увеличить"></a></div></div></div></div>

В результате перед вам появится окно, в котором нужно будет ввести номер зоны UTM, а после — окно с параметрами растра в новой СК (охват, пространственное разрешение, соответствующее количество строк и столбцов матрицы). При этом по умолчанию предлагается размер ячейки ≈90 м, как это и заявлено для данных SRTM. Но для дальнейшего анализа такое пространственное разрешение не очень удобно, поэтому воспользуемся диалогом для его изменения.

Один из простых способов определиться с размером ячейки рассмотрен в статье [Hengl, 2006](http://champs.cecs.ucf.edu/Library/Journal_Articles/pdfs/Hengl_Finding%20the%20right%20pixel%20size.pdf). Согласно предложенному правилу, размер ячейки должен быть равен 0,5 мм аналоговой карты в масштабе исследования. Т.е., если в качестве рабочего масштаба мы выберем масштаб топокарты 1:100 000 (кроме того, именно этому масштабу согласно большинству выводов соответствуют данные SRTM), размер ячейки растра составит 50 м. Обратите внимание, что при вводе числа автоматически пересчитываются и другие значения.

<div class="thumb tright"><div class="thumbinner" style="width:302px;"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_14.png" class="image"><img alt="Saga dem prep 14.png" src="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_14.png" decoding="async" width="300" height="300" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_14.png" class="internal" title="Увеличить"></a></div></div></div></div> <div class="thumb tright"><div class="thumbinner" style="width:302px;"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_15.png" class="image"><img alt="Saga dem prep 15.png" src="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_15.png" decoding="async" width="300" height="279" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_15.png" class="internal" title="Увеличить"></a></div></div></div></div>

После сообщения <span style="color:green"><i>Module execution succeeded</i></span> на вкладке `Data` появится новый элемент, который через контекстное меню слоя `Save As…` следует сохранить в рабочую папку проекта под именем *srtm_m-37-121_utm.sgrd*. Исходный растр *srtm_m-37-121_gcs* теперь можно закрыть через контекстное меню слоя `Close`.

Для проверки результатов, загрузите рабочий лист топографической карты М-37-121 в проекции UTM и двойным щелчком откройте его в новом окне, в качестве параметра цветового отображения в свойствах объекта установите `Type: RGB`. В этой же карте откройте слой *srtm_m-37-121_utm*. Если все сделано верно, то благодаря тому, что лист топокарты и растр ЦМВ имеют общую проекцию и отвечают одной и той же территории, слои наложатся. На вкладке свойств объекта (справа) в разделе `Display` установите значение `Transparency [%]: 50`, нажмите `Apply` – это сделает слой ЦМВ наполовину прозрачным и вы сможете лучше оценить взаимное соответствие топокарты и данных SRTM.

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_16.png" class="image"><img alt="Saga dem prep 16.png" src="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_16.png" decoding="async" width="600" height="421" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_16.png" class="internal" title="Увеличить"></a></div></div></div></div>

Для удобства дальнейшей работы можно объединить данные в проект, воспользовавшись меню `File => Project => Save Project As…`.

## <a id="Фильтрация"></a>Фильтрация

Для начала с помощью модуля `Shapes – Grid => Contour Lines from Grid` построим изолинии на основе ЦМВ. В диалоговом окне модуля выберем соответствующую систему координат и растр ЦМВ, а также укажем высоту сечения рельефа – 5 м.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_17.png" class="image"><img alt="Saga dem prep 17.png" src="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_17.png" decoding="async" width="700" height="270" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_17.png" class="internal" title="Увеличить"></a></div></div></div></div>

После сообщения <span style="color:green"><i>Module execution succeeded</i></span> на вкладке `Data` появится новый элемент – полилинейный шейп-файл: сохраните его в рабочую папку проекта через контекстное меню слоя `Save As…` под именем *srtm_5m_pln*, а после этого двойным щелчком добавьте в окно карты. Для смены цвета изолиний на более привычный в свойствах объекта установите `Color: Maroon` и нажмите `Apply`.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_18.png" class="image"><img alt="Saga dem prep 18.png" src="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_18.png" decoding="async" width="700" height="451" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_18.png" class="internal" title="Увеличить"></a></div></div></div></div>

Рисунок изолиний хорошо передает общие черты рельефа, даже в сравнении с топографической картой, но он содержит много мелких неровностей. Они как раз и являются шумовой компонентой, речь о которой шла ранее. Прежде чем проводить анализ ЦМВ, шум необходимо устранить с помощью фильтрации. Из-за сложности характера распределения полностью избавиться от шума не удастся, поэтому главная задача фильтрации – максимальная элиминация шумовой компоненты без утраты характерных черт рельефа местности.

Воспользуемся простым однородным фильтром `Grid – Filter => Simple Filter`. Суть работы фильтра состоит в следующем: он получает новые значения ячеек растра в соответствии с некоторым математическим выражением, т.е. пересчитывает значения центральной ячейки на основе значений ее соседей. Результат фильтрации зависит от параметров скользящего окна, представленных в группе `Options` пунктами `Search Mode`, `Filter` и `Radius`. `Search Mode` и `Radius` совместно контролируют число соседних ячеек растра, которые будут учитываться при расчете нового значения центральной ячейки.

<table class="wikitable">
<tbody><tr>
<th>Пункт меню группы <tt>Options</tt></th>
<th>Что определяет</th>
<th>Варианты</th>
<th>Что означает
</th></tr>
<tr>
<td rowspan="2"><tt>Search Mode</tt></td>
<td rowspan="2">окно поиска – форма матрицы для пересчета значений центральной ячейки</td>
<td><tt>Circle</tt></td>
<td>сферическая матрица
</td></tr>
<tr>
<td><tt>Square</tt></td>
<td>квадратная матрица
</td></tr>
<tr>
<td rowspan="3"><tt>Filter</tt></td>
<td rowspan="3">тип фильтра, который будет применяться для пересчета значений</td>
<td><tt>Smooth</tt></td>
<td>сглаживание – усреднит разницу между центральной ячейкой и ее окружением; новое значение рассчитывается по формуле <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle z&#x27;={\bar {z}}}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<msup>
<mi>z</mi>
<mo>′</mo>
</msup>
<mo>=</mo>
<mrow class="MJX-TeXAtom-ORD">
<mrow class="MJX-TeXAtom-ORD">
<mover>
<mi>z</mi>
<mo stretchy="false">¯</mo>
</mover>
</mrow>
</mrow>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle z'={\bar {z}}}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/4084e06ad52ad252cc4d91e89f302216db335d27.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.338ex; width:6.17ex; height:2.509ex;" alt="{\displaystyle z&#x27;={\bar {z}}}"></span>, где <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle {\bar {z}}}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<mrow class="MJX-TeXAtom-ORD">
<mrow class="MJX-TeXAtom-ORD">
<mover>
<mi>z</mi>
<mo stretchy="false">¯</mo>
</mover>
</mrow>
</mrow>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle {\bar {z}}}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/52dd0599595d539f7d757ec21da6c6e6ac3ad427.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.338ex; width:1.296ex; height:2.009ex;" alt="{\displaystyle {\bar {z}}}"></span>  – среднее арифметическое значение в окне анализа
</td></tr>
<tr>
<td><tt>Sharpen</tt></td>
<td>заострение – имеет противоположный по сравнению с предыдущим эффект, поскольку усиливает различия в значениях ячеек; новое значение рассчитывается по формуле <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle z&#x27;=2z-{\bar {z}}}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<msup>
<mi>z</mi>
<mo>′</mo>
</msup>
<mo>=</mo>
<mn>2</mn>
<mi>z</mi>
<mo>−</mo>
<mrow class="MJX-TeXAtom-ORD">
<mrow class="MJX-TeXAtom-ORD">
<mover>
<mi>z</mi>
<mo stretchy="false">¯</mo>
</mover>
</mrow>
</mrow>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle z'=2z-{\bar {z}}}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/8eb4beba1ed1412ac7a7bc4e4aad7a6ff0992312.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.505ex; width:11.261ex; height:2.676ex;" alt="{\displaystyle z&#x27;=2z-{\bar {z}}}"></span>
</td></tr>
<tr>
<td><tt>Edge</tt></td>
<td>усиление кромок – выделение линий с высокой вариативность значений (например, линий перегиба рельефа); новое значение рассчитывается по формуле <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle z&#x27;=z-{\bar {z}}}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<msup>
<mi>z</mi>
<mo>′</mo>
</msup>
<mo>=</mo>
<mi>z</mi>
<mo>−</mo>
<mrow class="MJX-TeXAtom-ORD">
<mrow class="MJX-TeXAtom-ORD">
<mover>
<mi>z</mi>
<mo stretchy="false">¯</mo>
</mover>
</mrow>
</mrow>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle z'=z-{\bar {z}}}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/5cc409bb2b3d59baa8ec3e564c6e273ac45d9e54.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.505ex; width:10.098ex; height:2.676ex;" alt="{\displaystyle z&#x27;=z-{\bar {z}}}"></span>
</td></tr>
<tr>
<td><tt>Radius</tt></td>
<td>размер матрицы, которая будет использована для пересчета значений</td>
<td>количество ячеек</td>
<td>чем больше значение – тем сильнее выражен эффект выбранного фильтра
</td></tr></tbody></table>

Установим параметры фильтрации в окне модуля следующим образом:

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_19.png" class="image"><img alt="Saga dem prep 19.png" src="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_19.png" decoding="async" width="700" height="339" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_19.png" class="internal" title="Увеличить"></a></div></div></div></div>

После завершения работы модуля и появления сообщения <span style="color:green"><i>Module execution succeeded</i></span> на вкладке `Data` появится новый элемент. Через контекстное меню слоя `Save As…` сохраните его в рабочую папку проекта под именем *srtm_simple_fltr.sgrd* и двойным щелчком откройте в окно новой карты.

Для оценки полученного результата уже известным способом с помощью модуля `Shapes – Grid => Contour Lines from Grid` построим изолинии для растра *srtm_simple_fltr*. Через меню `Save As…` сохраним векторный слой изолиний в рабочую папку проекта под именем *srtm_simple_fltr_5m_pln.shp* и двойным щелчком откроем в окно карты с профильтрованной ЦМВ. Чтобы визуальное сопоставление результатов было более удобным, поместим карты рядом с помощью пункта меню `Window – Tile Vertically` и синхронизируем их с помощью инструмента панели меню `Synchronise Map Extents`.

<div class="thumb tright"><div class="thumbinner" style="width:302px;"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_20.png" class="image"><img alt="Saga dem prep 20.png" src="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_20.png" decoding="async" width="300" height="251" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_20.png" class="internal" title="Увеличить"></a></div></div></div></div> <div class="thumb tright"><div class="thumbinner" style="width:402px;"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_21.png" class="image"><img alt="Saga dem prep 21.png" src="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_21.png" decoding="async" width="400" height="83" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_21.png" class="internal" title="Увеличить"></a></div></div></div></div>

В результате мы можем изменяя масштаб отображения и перемещая карту в одном окне, получать идентичное изображение в другом.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_22.png" class="image"><img alt="" src="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_22.png" decoding="async" width="700" height="382" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_22.png" class="internal" title="Увеличить"></a></div><center>Данные SRTM до и после обработки простым фильтром</center></div></div></div>

Поскольку в данном случае нам удалось получить удовлетворительный для учебных целей результат с первого раза, дальнейшая фильтрация проводиться не будет. В более сложных случаях допускается многоразовое использование фильтраций, когда в качестве исходного на каждом последующем этапе используется слой, полученный на предыдущем.

Кроме того, мы использовали самый простой вариант фильтра, но библиотеки `SAGA Grid – Filter` и `Grid – Filter (Perego 2009)` содержат 20 различных модулей фильтров, которые могут использоваться как по отдельности, так и совместно в зависимости от особенностей распределения шумовой компоненты, типов артефактов, характера рельефа и т.д. <sup id="cite_ref-3" class="reference"><a href="#cite_note-3">&#91;3&#93;</a></sup>

## <a id="Гидрологическая_коррекция"></a>Гидрологическая коррекция

Модули гидрологической коррекции объединены библиотекой `Terrain Analysis – Preprocessing`, которая содержит различные инструменты для заполнения локальных впадин (sinks) для облегчения дальнейшего гидрологического анализа. Воспользуемся модулем `Terrain Analysis – Preprocessing => Fill Sinks (Planchon/ Darboux, 2001)`<sup id="cite_ref-4" class="reference"><a href="#cite_note-4">&#91;4&#93;</a></sup>. Принцип его действия состоит в следующем: вместо постепенного заполнения локальных понижений, вся поверхность сначала «заливается» слоем воды, а после ее излишек удаляется, оставляя после себя заполненные понижения. Гибкости алгоритму дает возможность заполнять впадины как до горизонтальной поверхности, так и с сохранением незначительного уклона (например, 0,01°). Первый вариант удобен в том случае, если нужно оценить объем впадины, второй – для оконтуривания дренажной сети. Если в дальнейшем планируется проводить гидрологический анализ ЦМР, то следует выбрать второй вариант.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_23.png" class="image"><img alt="Saga dem prep 23.png" src="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_23.png" decoding="async" width="700" height="208" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_23.png" class="internal" title="Увеличить"></a></div></div></div></div>

После завершения работы модуля и сообщения <span style="color:green"><i>Module execution succeeded</i></span> во вкладке `Data` появится новый элемент *srtm_simple_fltr \[no sinks\]*, который следует через контекстное меню слоя `Save As…` следует сохранить в рабочую папку проекта под именем *srtm_nosinks.sgrd*. Двойным щелчком по имени слоя откройте его в новую карту.

Для оценки полученного результата уже известным способом с помощью модуля `Shapes – Grid => Contour Lines from Grid` построим изолинии для растра *srtm_nosinks*. Через меню `Save As…` сохраним векторный слой изолиний в рабочую папку проекта под именем *srtm_nosinks_5m_pln.shp*, после чего двойным щелчком откроем в окно карты с гидрологически откорректированной ЦМВ.

Еще один способ оценить и визуализировать результаты гидрологической коррекции – провести количественную оценку отличий между ЦМВ до и после нее. Для этого воспользуемся калькулятором растров `Grid – Calculus => Grid Calculator`. Для начала в его диалоговом окне из выпадающего списка `Grid System` выберем систему координат растров для которых будут проводиться расчеты. После этого в поле `>>Grids` нужно указать те растровые слои, которые войдут в формулу (в нашем случае *srtm_simple_fltr* и *srtm_nosinks*).

<div class="thumb tnone"><div class="thumbinner" style="width:402px;"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_24.png" class="image"><img alt="Saga dem prep 24.png" src="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_24.png" decoding="async" width="400" height="262" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_24.png" class="internal" title="Увеличить"></a></div></div></div></div>

Вернувшись в основное окно модуля, вводим формулу. Чтобы узнать, где именно расположены заполненные впадины, следует просто отнять от *srtm_nosinks* (растр `g2`) слой *srtm_simple_fltr* (растр `g1`), т.е. формула будет выглядеть как `g2–g1`. Для присвоения новому растру удобного содержательного имени (а не формулы, как предлагается по умолчанию), вводим название *filled_sinks* в поле `Name` и убираем галочку в поле `Take Formula`.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_25.png" class="image"><img alt="Saga dem prep 25.png" src="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_25.png" decoding="async" width="700" height="258" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_25.png" class="internal" title="Увеличить"></a></div></div></div></div>

После завершения работы модуля и сообщения <span style="color:green"><i>Module execution succeeded</i></span> во вкладке `Data` появится новый элемент *filled_sinks*, который через контекстное меню слоя `Save As…` следует сохранить в рабочую папку проекта под именем *filled_sinks.sgrd*. Двойным щелчком по имени слоя откройте его в новую карту.

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_26.png" class="image"><img alt="Saga dem prep 26.png" src="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_26.png" decoding="async" width="500" height="510" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_26.png" class="internal" title="Увеличить"></a></div></div></div></div>

В результате, вы увидите, что гидрологическая коррекция в основном была проведена для участков, расположенных в речной долине и днищ эрозионных форм.

Сравним между собой результаты каждого этапа. Перейдем на вкладку `Data`, для каждого из четырех растров ЦМВ на вкладке `Settings` справа активизируем параметр `Show Cell Values`, нажмем `Apply` – в результате при увеличении фрагмента будут отображаться значения в каждом пикселе и нам будет легче оценить насколько в процессе обработки изменились данные.

<div class="thumb tright"><div class="thumbinner" style="width:302px;"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_27.png" class="image"><img alt="Saga dem prep 27.png" src="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_27.png" decoding="async" width="300" height="140" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_27.png" class="internal" title="Увеличить"></a></div></div></div></div> <div class="thumb tright"><div class="thumbinner" style="width:302px;"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_28.png" class="image"><img alt="Saga dem prep 28.png" src="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_28.png" decoding="async" width="300" height="278" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_28.png" class="internal" title="Увеличить"></a></div></div></div></div>

Разместим все карты в рабочем окне через меню `Window – Tile Vertically` и синхронизируем экстенты с помощью инструмента [![Saga sync mapext.png](/images/wiki/saga-srtm-preprocessing/Saga_sync_mapext.png)](/images/wiki/saga-srtm-preprocessing/Saga_sync_mapext.png) – `Synchronise Map Extents`. Это позволит сопоставить результаты как визуально

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_29.png" class="image"><img alt="Saga dem prep 29.png" src="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_29.png" decoding="async" width="700" height="387" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_29.png" class="internal" title="Увеличить"></a></div></div></div></div>

так и количественно с отображением значений пикселей при увеличении отдельных участков

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_30.png" class="image"><img alt="Saga dem prep 30.png" src="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_30.png" decoding="async" width="700" height="379" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-srtm-preprocessing/Saga_dem_prep_30.png" class="internal" title="Увеличить"></a></div></div></div></div>

Теперь наши данные готовы к дальнейшему полноценному морфометрическому и гидрологическому анализу.

## <a id="Ссылки_по_теме"></a>Ссылки по теме

<div class="mw-references-wrap"><ol class="references">
<li id="cite_note-1"><span class="mw-cite-backlink"><a href="#cite_ref-1">↑</a></span> <span class="reference-text">Соотношение между точностью данных SRTM и различными картографическими масштабами детально рассмотрено в публикациях:<br>
<ul><li>Карионов Ю.И. <a rel="nofollow" class="external text" href="http://www.geoprofi.ru/default.aspx?mode=binary&#x26;amp;id=1168">Оценка точности матрицы высот SRTM</a> // Геопрофи. – 2010, №10, c.48-51<br></li>
<li>Jarvis, A. <a rel="nofollow" class="external text" href="http://srtm.csi.cgiar.org/PDF/Jarvis4.pdf">Practical use of SRTM data in the tropics: Comparisons with digital elevation models generated from cartographic data</a> / A. Jarvis, J. Rubiano, A. Nelson, A. Farrow and M. Mulligan. – Cali, CO: Centro Internacional de Agricultura Tropical (CIAT), 2004.– 32 p. (Working document no. 198) <br></li>
<li>Karwel, A., Ewiak, I. <a rel="nofollow" class="external text" href="http://www.isprs.org/proceedings/XXXVII/congress/7_pdf/2_WG-VII-2/19.pdf">Estimation of the accuracy of the SRTM terrain model on the area of Poland</a> // The International Archives of the Photogrammetry, Remote Sensing and Spatial Information Sciences. – Vol. XXXVII, Part B7. – Beijing, 2008. – p. 169-172 <br></li>
<li>Ozah, A.P., Kufoniyi, O. <a rel="nofollow" class="external text" href="http://www.isprs.org/proceedings/XXXVII/congress/7_pdf/7_WG-VII-7/09.pdf">Accuracy assessment of contour interpolation from 1:50 000 topographical maps and SRTM data for 1:25 000 topographical mapping</a> // The International Archives of the Photogrammetry, Remote Sensing and Spatial Information Sciences. – Vol. XXXVII, Part B7. – Beijing, 2008 – p. 1347-1353</li></ul>
</span></li>
<li id="cite_note-2"><span class="mw-cite-backlink"><a href="#cite_ref-2">↑</a></span> <span class="reference-text">Jarvis A., Reuter H., Nelson A., Guevara E. Hole-filled seamless SRTM data V.4. International Centre for Tropical Agriculture (CIAT). – 2008. – <a rel="nofollow" class="external free" href="http://srtm.csi.cgiar.org">http://srtm.csi.cgiar.org</a></span>
</li>
<li id="cite_note-3"><span class="mw-cite-backlink"><a href="#cite_ref-3">↑</a></span> <span class="reference-text">Подробнее о работе некоторых фильтров:<br>
<ol><li><tt><a rel="nofollow" class="external text" href="http://www.webalice.it/alper78/saga_mod/saga_mod.html">Grid – Filter (Perego 2009)</a></tt><br></li>
<li><tt><a rel="nofollow" class="external text" href="http://www.isprs.org/proceedings/XXXIII/congress/part3/935_XXXIII-part3.pdf">Grid – Filter => DTM-Filter (slope-based)</a></tt>, <a rel="nofollow" class="external text" href="http://ssrebelious.blogspot.com/2013/03/dsm-to-dem-conversion.html">пример</a><br></li>
<li><tt><a rel="nofollow" class="external text" href="http://switch.dl.sourceforge.net/project/saga-gis/SAGA%20-%20Documentation/GGA115/gga115_09.pdf">Grid-Filter => Multi Direction Lee Filter</a></tt><br></li>
<li><tt><a rel="nofollow" class="external text" href="http://www.cs.cf.ac.uk/meshfiltering/">Grid-Filter => Mesh Denoise</a></tt>, <a rel="nofollow" class="external text" href="http://personalpages.manchester.ac.uk/staff/neil.mitchell/mdenoise/">пример</a></li></ol>
</span></li>
<li id="cite_note-4"><span class="mw-cite-backlink"><a href="#cite_ref-4">↑</a></span> <span class="reference-text">Ознакомиться с использованным алгоритмом гидрологической коррекции можно в оригинальной публикации Planchon O., Darboux F. <a rel="nofollow" class="external text" href="https://www.rocq.inria.fr/estime/DYNAS/PDF/planchon01b.pdf">A fast, simple and versatile algorithm to fill the depressions of digital elevation models</a> // Catena, 2002, № 46(2-3), р. 159-176</span>
</li>
</ol></div>

[Описание и получение данных SRTM](/qa/srtm/)\
[Открытая настольная ГИС SAGA - общая характеристика](/qa/saga-intro/)\
[Olaya, V. A gentle introduction to SAGA GIS. 2004.](http://volaya.es/pdf/SagaManual.pdf)\
[Cimmery, V. User Guide for SAGA. Vol. 1,2. 2010](http://sourceforge.net/projects/saga-gis/files/SAGA%20-%20Documentation/SAGA%202%20User%20Guide/)
