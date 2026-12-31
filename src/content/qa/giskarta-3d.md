---
title: 'Создание 3D модели средствами ГИС Карта 2008'
created: 2012-03-08
authors:
  - name: 'Сергей Петрухин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=11252'
forumThread: 10024
---

В статье изложен порядок действий при создании 3d модели в **ГИС Карта 2008** (Panorama 10).Также даны краткие разъяснения по поводу форматов применяемых в ГИС Карта 2008.

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Необходимые пояснения](#Необходимые_пояснения)
- [2 Необходимые данные](#Необходимые_данные)
  - [2.1 Векторная карта в формате SXF](#Векторная_карта_в_формате_SXF)
  - [2.2 Векторная карта в формате SIT](#Векторная_карта_в_формате_SIT)
  - [2.3 Цифровой классификатор карты в формате RSC](#Цифровой_классификатор_карты_в_формате_RSC)
  - [2.4 Библиотека трехмерных изображений P3D](#Библиотека_трехмерных_изображений_P3D)
  - [2.5 Матрица высот MTW](#Матрица_высот_MTW)
  - [2.6 Формат растровой информации RSW](#Формат_растровой_информации_RSW)
- [3 Создание 3D модели](#Создание_3D_модели)
  - [3.1 Создание матрицы высот](#Создание_матрицы_высот)
  - [3.2 Назначение 3D моделей объектам](#Назначение_3D_моделей_объектам)
- [4 Ссылки](#Ссылки)

## <a id="Необходимые_пояснения"></a>Необходимые пояснения

В начале сразу необходимо пояснить, что в работе будет использоваться стандартная библиотека трехмерных изображений. Она поставляется вместе с **ГИС Картой**. Процесс создания пользовательских трехмерных изображений включает в себя, наряду с другими, и полевые работы, а конкретно фотографирование необходимых объектов или их частей и в статье не рассматривается.

## <a id="Необходимые_данные"></a>Необходимые данные

Исходными данными для оперативного создания 3d моделей в **ГИС Карта 2008** являются:

- векторная карта в формате .SXF или .SIT
- классификатор карты в формате .RSC
- библиотека трехмерных изображений в формате .P3D

возможно также использование:

- матрицы высот .MTW
- растровой информации .RSW

### <a id="Векторная_карта_в_формате_SXF"></a>Векторная карта в формате SXF

SXF позиционируется как открытый формат цифровой информации о местности и является обменным форматом используемым в линейке ГИС "Карта". Рамки листа в формате SXF имеют строгую привязку к разграфке и номенклатуре листов топографических карт в принятых в РФ. [SXF на Wikipedia](http://ru.wikipedia.org/wiki/Sxf)

<div class="thumb tnone"><div class="thumbinner" style="width:701px;"><a href="/images/wiki/giskarta-3d/Pasport_Karty.png" class="image"><img alt="" src="/images/wiki/giskarta-3d/Pasport_Karty.png" decoding="async" width="699" height="347" class="thumbimage"></a>  <div class="thumbcaption">Заполнение паспорта карты</div></div></div>

При создании ТК необходимой номенклатуры на экране появляется рамка номенклатурного листа. Нанесение объектов за рамкой не осуществляется.

<div class="thumb tnone"><div class="thumbinner" style="width:540px;"><a href="/images/wiki/giskarta-3d/%D0%A0%D0%B0%D0%BC%D0%BA%D0%B0_%D0%BB%D0%B8%D1%81%D1%82%D0%B0.png" class="image"><img alt="" src="/images/wiki/giskarta-3d/%D0%A0%D0%B0%D0%BC%D0%BA%D0%B0_%D0%BB%D0%B8%D1%81%D1%82%D0%B0.png" decoding="async" width="538" height="600" class="thumbimage"></a>  <div class="thumbcaption">Рамка листа карты</div></div></div>

Строгая зависимость векторных ТК в формате SXF от номенклатуры и разграфки является одной из претензий к формату.([дискуссия на портале ГИС Ассоциации](http://www.gisa.ru/opros_po_formatu.html)). В тоже время существует возможность сохранения в формате SXF пользовательских карт.

### <a id="Векторная_карта_в_формате_SIT"></a>Векторная карта в формате SIT

Для работы на неограниченную рамкой листа территорию применяется пользовательская карта.(Начиная с версии **ГИС Карта 2011** карта не обязана иметь рамку и номенклатуру.) Пользовательская векторная карта (SIT) состоит из одного листа карты, который не имеет постоянных размеров, также пользовательская карта может иметь классификатор, который не зависит от классификатора основной карты. Это необходимо при создании тематических карт, нанесения специальной обстановки и т.п. задач. Количество пользовательских карт не ограничивается.

<div class="thumb tnone"><div class="thumbinner" style="width:783px;"><a href="/images/wiki/giskarta-3d/Dobavit_SIT.png" class="image"><img alt="" src="/images/wiki/giskarta-3d/Dobavit_SIT.png" decoding="async" width="781" height="444" class="thumbimage"></a>  <div class="thumbcaption">Добавление пользовательской карты</div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:527px;"><a href="/images/wiki/giskarta-3d/Sozdat_SIT.png" class="image"><img alt="" src="/images/wiki/giskarta-3d/Sozdat_SIT.png" decoding="async" width="525" height="409" class="thumbimage"></a>  <div class="thumbcaption">Создание пользовательской карты</div></div></div>

Пользовательская карта может отображаться совместно с векторной картой местности, а также растровыми и матричными картами.

### <a id="Цифровой_классификатор_карты_в_формате_RSC"></a>Цифровой классификатор карты в формате RSC

Цифровой классификатор электронной карты (RSC) - это совокупность описания слоев векторной карты, видов объектов и их условных обозначений, видов семантических (атрибутивных) характеристик и принимаемых ими значений, представленных в цифровом виде. Описания слоев, объектов, семантических характеристик и некоторых видов значений характеристик должны содержать цифровой код. Данная информация систематизирована в комплекте документов под общим названием "Информационное картографическое обеспечение" (ИКО) раздел "Классификатор картографической информации" (ККИ).

<div class="thumb tnone"><div class="thumbinner" style="width:599px;"><a href="/images/wiki/giskarta-3d/RSC_sloy.png" class="image"><img alt="" src="/images/wiki/giskarta-3d/RSC_sloy.png" decoding="async" width="597" height="455" class="thumbimage"></a>  <div class="thumbcaption">Вкладка Слои</div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:599px;"><a href="/images/wiki/giskarta-3d/RSC_objekt.png" class="image"><img alt="" src="/images/wiki/giskarta-3d/RSC_objekt.png" decoding="async" width="597" height="455" class="thumbimage"></a>  <div class="thumbcaption">Вкладка Объекты</div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:599px;"><a href="/images/wiki/giskarta-3d/RSC_semantika.png" class="image"><img alt="" src="/images/wiki/giskarta-3d/RSC_semantika.png" decoding="async" width="597" height="455" class="thumbimage"></a>  <div class="thumbcaption">Вкладка Семантика</div></div></div>

Условные знаки объектов представляются в двух видах-для отображения карты на мониторе и для вывода на печатающие устройства.

Для нанесения на карту графической информации (пояснительные надписи, вспомогательные линии, полигоны и т.д.) возможно применять произвольные графические объекты отсутствующие в классификаторе.

<div class="thumb tnone"><div class="thumbinner" style="width:674px;"><a href="/images/wiki/giskarta-3d/Grafika_objekt.png" class="image"><img alt="" src="/images/wiki/giskarta-3d/Grafika_objekt.png" decoding="async" width="672" height="490" class="thumbimage"></a>  <div class="thumbcaption">Создание графического объекта</div></div></div>

### <a id="Библиотека_трехмерных_изображений_P3D"></a>Библиотека трехмерных изображений P3D

Стандартная библиотека трехмерных изображений содержит описания объемного вида объектов. Трехмерные изображения и текстуры для них хранятся в отдельных файлах с расширением .P3D

### <a id="Матрица_высот_MTW"></a>Матрица высот MTW

Матрица высот – трехмерная растровая модель местности, получаемая путем преобразования исходных векторных данных района в растровый вид и дальнейшего дополнения растровой модели методом интерполяции. (Справка для "Карта 2008"). Если же принять за данность

<div class="thumb tnone"><div class="thumbinner" style="width:357px;"><a href="/images/wiki/giskarta-3d/Dannye_GIS.png" class="image"><img alt="" src="/images/wiki/giskarta-3d/Dannye_GIS.png" decoding="async" width="355" height="87" class="thumbimage"></a>  <div class="thumbcaption">Измерения данных в ГИС</div></div></div>

то модель необходимо называть "псевдотрехмерной" или 2.5-мерной. [Словарь GRASS](/docs/grass/glossary.html).

Система **Карта 2008** обрабатывает матричные данные о местности, представленные в открытом формате MTW. Матрицы высот могут содержать абсолютные высоты рельефа местности, относительные высоты объектов местности или сумму названных высот.

### <a id="Формат_растровой_информации_RSW"></a>Формат растровой информации RSW

В **ГИС Карта 2008** растровая информация конвертируется во внутренний формат RSW. Возможно конвертирование из следующих растровых форматов (PCX, BMP, TIFF(GeoTiff), JPEG). При добавлении растрового документа (снимка, отсканированной карты) существует возможность географической привязки по world-файлу, файлу привязки OziExplorer, файлу настроек MapInfo и внутреннему файлу привязки INI.

<div class="thumb tnone"><div class="thumbinner" style="width:398px;"><a href="/images/wiki/giskarta-3d/Dobavit_JPEG.png" class="image"><img alt="" src="/images/wiki/giskarta-3d/Dobavit_JPEG.png" decoding="async" width="396" height="416" class="thumbimage"></a>  <div class="thumbcaption">Загрузка растровой карты</div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:350px;"><a href="/images/wiki/giskarta-3d/Ugly_ramki.png" class="image"><img alt="" src="/images/wiki/giskarta-3d/Ugly_ramki.png" decoding="async" width="348" height="319" class="thumbimage"></a>  <div class="thumbcaption">Углы рамки</div></div></div>

Топографические карты трансформируются (привязываются), в самом простейшем случае, по углам рамки (масштаб создаваемой карты 1:100000 и крупнее). Трансформирование всегда начинается с юго-западного угла рамки.

## <a id="Создание_3D_модели"></a>Создание 3D модели

Для примера были взяты: участок карты на территорию Черноморского побережья масштаба 1:100тыс. в формате SIT(Гудаута_100.sit), открытый классификатор 100otkr.rsc и библиотека трехмерных изображений topo100. p3d. Дополнительно будет построена матрица высот по векторизованному рельефу и на полученную матрицу будет наложен растровый файл необходимого цвета.

В ГИС Карта 2008 открываем файл Гудаута_100.sit

<div class="thumb tnone"><div class="thumbinner" style="width:761px;"><a href="/images/wiki/giskarta-3d/Gudauta_100.png" class="image"><img alt="" src="/images/wiki/giskarta-3d/Gudauta_100.png" decoding="async" width="759" height="445" class="thumbimage"></a>  <div class="thumbcaption">ЭК Гудаута.sit</div></div></div>

### <a id="Создание_матрицы_высот"></a>Создание матрицы высот

Следующим шагом создаем матрицу высот. Для этого во вкладке **Вывести список электронной карты** выбираем **Матрицы-Добавить-Файл матриц**.

<div class="thumb tnone"><div class="thumbinner" style="width:761px;"><a href="/images/wiki/giskarta-3d/Dobavit_matrizu.png" class="image"><img alt="" src="/images/wiki/giskarta-3d/Dobavit_matrizu.png" decoding="async" width="759" height="445" class="thumbimage"></a>  <div class="thumbcaption">Добавить матрицу высот</div></div></div>

Называем файл Гудаута_100, после этого нажимаем открыть. Появляется окно **Создание матрицы**. Существует несколько вариантов выбора области ввода. По контуру, по объекту, по координатам. Мы назначаем прямоугольный район на который будет создаваться модель с помощью кнопки **Выбрать**.

<div class="thumb tnone"><div class="thumbinner" style="width:668px;"><a href="/images/wiki/giskarta-3d/Postroit_matrizu.png" class="image"><img alt="" src="/images/wiki/giskarta-3d/Postroit_matrizu.png" decoding="async" width="666" height="573" class="thumbimage"></a>  <div class="thumbcaption">Создать матрицу высот</div></div></div>

Тип матрицы выставляем суммарные высоты. Есть возможность выбрать только абсолютную высоту. Тогда в построении не будут принимать участие относительные высоты объектов взятые из семантики. Размер элемента матрицы выставляем 20м. Нажимаем **Построить**.

В указанном каталоге появится файл с расширением mtw.

<div class="thumb tnone"><div class="thumbinner" style="width:653px;"><a href="/images/wiki/giskarta-3d/Matriza_wysot.png" class="image"><img alt="" src="/images/wiki/giskarta-3d/Matriza_wysot.png" decoding="async" width="651" height="477" class="thumbimage"></a>  <div class="thumbcaption">Матрица высот</div></div></div>

Для большей наглядности возможно сверху наложить растр и придать матрице высот более приемлемый вид.

<div class="thumb tnone"><div class="thumbinner" style="width:765px;"><a href="/images/wiki/giskarta-3d/Sit_mtw.png" class="image"><img alt="" src="/images/wiki/giskarta-3d/Sit_mtw.png" decoding="async" width="763" height="407" class="thumbimage"></a>  <div class="thumbcaption">Вектор и матрица высот</div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:765px;"><a href="/images/wiki/giskarta-3d/Sit_mtw_rsw.png" class="image"><img alt="" src="/images/wiki/giskarta-3d/Sit_mtw_rsw.png" decoding="async" width="763" height="407" class="thumbimage"></a>  <div class="thumbcaption">Вектор, матрица высот и наложенный сверху растр</div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:505px;"><a href="/images/wiki/giskarta-3d/Operazii_MTW.png" class="image"><img alt="" src="/images/wiki/giskarta-3d/Operazii_MTW.png" decoding="async" width="503" height="102" class="thumbimage"></a>  <div class="thumbcaption">Операции с матрицей высот</div></div></div>

После загрузки матрицы высот во вкладке **Задачи - расчеты по карте** (горячая клавиша **F5**) появляются расчетные задачи выполняемые по MTW.

### <a id="Назначение_3D_моделей_объектам"></a>Назначение 3D моделей объектам

После проделанной подготовительной работы приступаем к назначению 3D моделей местным предметам. Для этого используем стандартную библиотеку трехмерных изображений в формате p3d. Необходимо чтобы файл библиотеки находился в одном каталоге с файлом классификатора. Во вкладке **Задачи** выбираем **Редактор классификатора**, а потом во вкладке **3D** добавляем topo100.p3d.

<div class="thumb tnone"><div class="thumbinner" style="width:334px;"><a href="/images/wiki/giskarta-3d/Dobavit_P3D.png" class="image"><img alt="" src="/images/wiki/giskarta-3d/Dobavit_P3D.png" decoding="async" width="332" height="253" class="thumbimage"></a>  <div class="thumbcaption">Добавление трехмерной библиотеки</div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:410px;"><a href="/images/wiki/giskarta-3d/Wybrat_P3D.png" class="image"><img alt="" src="/images/wiki/giskarta-3d/Wybrat_P3D.png" decoding="async" width="408" height="311" class="thumbimage"></a>  <div class="thumbcaption">Выбор трехмерной библиотеки</div></div></div>

Теперь остается только "назначить" условному знаку необходимый 3D вид. Для этого выбираем объект, и в закладке 3D назначаем ему трехмерный вид из библиотеки трехмерных изображений.

<div class="thumb tnone"><div class="thumbinner" style="width:799px;"><a href="/images/wiki/giskarta-3d/Wybrat_3Dwid.png" class="image"><img alt="" src="/images/wiki/giskarta-3d/Wybrat_3Dwid.png" decoding="async" width="797" height="467" class="thumbimage"></a>  <div class="thumbcaption">Выбор 3D вида объекта</div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:341px;"><a href="/images/wiki/giskarta-3d/Soxranit_3Dwid.png" class="image"><img alt="" src="/images/wiki/giskarta-3d/Soxranit_3Dwid.png" decoding="async" width="339" height="480" class="thumbimage"></a>  <div class="thumbcaption">Сохраненный 3D вид объекта</div></div></div>

Повторяем операцию для всех необходимых объектов, не забывая сохранять 3D вид.

После присвоения всем необходимым местным предметам 3D вида просматриваем полученный результат с помощью кнопки **Навигатор трехмерной карты**. Есть одна особенность: если надо выбрать район построения модели, то после нажатия

<div class="thumb tnone"><div class="thumbinner" style="width:76px;"><a href="/images/wiki/giskarta-3d/Nawigator_3d.jpg" class="image"><img alt="" src="/images/wiki/giskarta-3d/Nawigator_3d.jpg" decoding="async" width="74" height="45" class="thumbimage"></a>  <div class="thumbcaption">Построение трехмерной карты</div></div></div>

во время процедуры "формирования текстуры местности" нажимаем ESC и выбираем район.

После построения модели в этом же окне настраивается вид модели,параметры, осуществляется перемещение и сохранение в графических и в видеоформатах.

<div class="thumb tnone"><div class="thumbinner" style="width:799px;"><a href="/images/wiki/giskarta-3d/3d_model.png" class="image"><img alt="" src="/images/wiki/giskarta-3d/3d_model.png" decoding="async" width="797" height="461" class="thumbimage"></a>  <div class="thumbcaption">3D модель</div></div></div>

Необходимо добавить, что для создания 3d моделей по крупномасштабным планам целесообразно использовать библиотеку Standard.p3d. Тогда модель может выглядеть примерно так:

<div class="thumb tnone"><div class="thumbinner" style="width:811px;"><a href="/images/wiki/giskarta-3d/3D_wid_Plan.png" class="image"><img alt="" src="/images/wiki/giskarta-3d/3D_wid_Plan.png" decoding="async" width="809" height="457" class="thumbimage"></a>  <div class="thumbcaption">Крупномасштабная 3D модель</div></div></div>

## <a id="Ссылки"></a>Ссылки

1\. [Технология создания библиотеки трехмерных знаков тактической, оперативно-тактической обстановки](http://www.youtube.com/watch?v=3kB6_SGIvu0&amp;feature=youtu.be)
