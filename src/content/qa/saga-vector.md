---
title: 'Работа с векторными данными в ГИС SAGA'
ann: 'Описание инструментария SAGA для работы с шейп-файлами на примере векторизации фрагмента топографической карты'
created: 2013-03-29
authors:
  - name: 'Дарья Свидзинская'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=13162'
forumThread: 13543
---

Несмотря на аналитическое назначение и направленность на работу с растрами, SAGA содержит необходимый набор инструментов для создания, редактирования и базового анализа векторных данных.

В качестве основы для векторизации в данной статье будет использован фрагмент листа топографический карты [М-37-121](http://sunsite.berkeley.edu/EART/x-ussr/100k/M-37-121.jpg) в ПСК UTM WGS 84, [процедура привязки](/qa/georef-saga/) которого была рассмотрена в предыдущей статье.

<span style="color:red"><b>NB</b></span> Обратите внимание, что в создаваемые векторные слои проекция растровой подложки, на основе которой они создаются, закладывается по умолчанию, но не присваивается автоматически. Чтобы дополнить файл информацией о проекции воспользуйтесь модулем `Projection – Proj.4 => Set Coordinate Reference System`, работа которого рассматривалась [ранее](/qa/georef-saga/#.D0.9D.D0.B0.D0.B7.D0.BD.D0.B0.D1.87.D0.B5.D0.BD.D0.B8.D0.B5_.D0.B8.D0.B7.D0.B2.D0.B5.D1.81.D1.82.D0.BD.D0.BE.D0.B9_.D1.81.D0.B8.D1.81.D1.82.D0.B5.D0.BC.D1.8B_.D0.BA.D0.BE.D0.BE.D1.80.D0.B4.D0.B8.D0.BD.D0.B0.D1.82_.28.D0.93.D0.A1.D0.9A_Pulkovo_1942.29).

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Создание и редактирование векторных данных](#Создание_и_редактирование_векторных_данных)
  - [1.1 Полигоны](#Полигоны)
  - [1.2 Линии](#Линии)
  - [1.3 Точки](#Точки)
- [2 Заполнение атрибутивной таблицы](#Заполнение_атрибутивной_таблицы)
- [3 Расчет пространственных характеристик объектов](#Расчет_пространственных_характеристик_объектов)
- [4 Настройка параметров отображения слоев в соответствии с атрибутивными данными](#Настройка_параметров_отображения_слоев_в_соответствии_с_атрибутивными_данными)
- [5 Ссылки по теме](#Ссылки_по_теме)

## <a id="Создание_и_редактирование_векторных_данных"></a>Создание и редактирование векторных данных

Для удобства работы сначала ограничим полигоном область интереса, а затем векторизируем горизонтали и точечные высотные отметки, лежащие в ее пределах.

### <a id="Полигоны"></a>Полигоны

На вкладке `Modules` двойным щелчком мыши запускаем модуль `Shapes – Tools => Create New Shapes Layer`. В диалоговом окне модуля задаем имя нового шейп-файла `Name` – *area_plg*, а в поле `Shape Type` из выпадающего списка выбираем `Polygon`. Прочие параметры (`Number of Attributes, Attributes`) пока оставляем без изменений и нажимаем `Okay`. Перейдя на вкладку `Data` можно видеть, что в списке слоев данных появился новый элемент группы `Shapes` – полигон *area_plg*.

<div class="thumb tnone"><div class="thumbinner" style="width:452px;"><a href="/images/wiki/saga-vector/Saga_vector_01.png" class="image"><img alt="Saga vector 01.png" src="/images/wiki/saga-vector/Saga_vector_01.png" decoding="async" width="450" height="195" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-vector/Saga_vector_01.png" class="internal" title="Увеличить"></a></div></div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:252px;"><a href="/images/wiki/saga-vector/Saga_vector_02.png" class="image"><img alt="Saga vector 02.png" src="/images/wiki/saga-vector/Saga_vector_02.png" decoding="async" width="250" height="104" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-vector/Saga_vector_02.png" class="internal" title="Увеличить"></a></div></div></div></div>

Пока что этот слой не содержит ни одного элемента и прежде чем приступить к редактированию, его нужно добавить на карту. Для этого двойным щелчком по имени файла в списке слоев запустим диалог и выберем карту, в которую хотим добавить данные. Если все сделано верно, то при переходе на вкладку `Maps` вы увидите, что карта `M-37-121_utm` содержит два элемента – растровый слой *M-37-121_utm* (подложка по которой будет производиться векторизация) и векторный полигональный слой *area_plg*.

[![Saga vector 03.png](/images/wiki/saga-vector/Saga_vector_03.png)](/images/wiki/saga-vector/Saga_vector_03.png)

[![Saga vector 04.png](/images/wiki/saga-vector/Saga_vector_04.png)](/images/wiki/saga-vector/Saga_vector_04.png)

Для начала редактирования вернитесь на вкладку `Data` и щелкнув по имени слоя *area_plg* правой кнопкой мыши из контекстного меню выберите пункт `Edit => Add Shape`.

<div class="thumb tnone"><div class="thumbinner" style="width:402px;"><a href="/images/wiki/saga-vector/Saga_vector_05.png" class="image"><img alt="Saga vector 05.png" src="/images/wiki/saga-vector/Saga_vector_05.png" decoding="async" width="400" height="422" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-vector/Saga_vector_05.png" class="internal" title="Увеличить"></a></div></div></div></div>

Воспользовавшись инструментами [![Saga georef zoom.png](/images/wiki/_shared/Saga_georef_zoom.png)](/images/wiki/_shared/Saga_georef_zoom.png) `Zoom` и [![Saga georef pan.png](/images/wiki/_shared/Saga_georef_pan.png)](/images/wiki/_shared/Saga_georef_pan.png) `Pan`, увеличьте и удобно расположите в окне участок топокарты размером, например, 5×5 квадратов. Определившись с фрагментом для векторизации, на панели инструментов выберите [![Saga georef action.png](/images/wiki/_shared/Saga_georef_action.png)](/images/wiki/_shared/Saga_georef_action.png) `Action`. Фиксируя узлы по углам (щелчок левой кнопкой мыши), нарисуйте соответствующий квадрат. Для остановки процесса редактирования полигона в последнем узле сделайте также щелчок правой кнопкой мыши.

<div class="thumb tnone"><div class="thumbinner" style="width:402px;"><a href="/images/wiki/saga-vector/Saga_vector_06.png" class="image"><img alt="Saga vector 06.png" src="/images/wiki/saga-vector/Saga_vector_06.png" decoding="async" width="400" height="348" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-vector/Saga_vector_06.png" class="internal" title="Увеличить"></a></div></div></div></div>

В месте правого щелчка появится контекстное меню, в котором нужно убрать галочку рядом с `Edit Selected Shape`. Когда программа предложит сохранить изменения, согласитесь и нажмите `Да`. При этом внешний вид нарисованного полигона изменится - он станет непрозрачным.

[![Saga vector 07.png](/images/wiki/saga-vector/Saga_vector_07.png)](/images/wiki/saga-vector/Saga_vector_07.png)

[![Saga vector 08.png](/images/wiki/saga-vector/Saga_vector_08.png)](/images/wiki/saga-vector/Saga_vector_08.png)

Сохраните созданный файл: из контекстного меню *area_plg* выберите `Save As…` и укажите путь к папке на диске. Обратите внимание, что созданный векторный файл по умолчанию сохраняется в формате ESRI Shape Files с расширением `*.shp`.

<div class="thumb tright"><div class="thumbinner" style="width:302px;"><a href="/images/wiki/saga-vector/Saga_vector_09.png" class="image"><img alt="Saga vector 09.png" src="/images/wiki/saga-vector/Saga_vector_09.png" decoding="async" width="300" height="341" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-vector/Saga_vector_09.png" class="internal" title="Увеличить"></a></div></div></div></div>

<div class="thumb tright"><div class="thumbinner" style="width:402px;"><a href="/images/wiki/saga-vector/Saga_vector_10.png" class="image"><img alt="Saga vector 10.png" src="/images/wiki/saga-vector/Saga_vector_10.png" decoding="async" width="400" height="116" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-vector/Saga_vector_10.png" class="internal" title="Увеличить"></a></div></div></div></div>

После сохранения файла настроим параметры отображения слоя. Для начала щелчком инструмента [![Saga georef action.png](/images/wiki/_shared/Saga_georef_action.png)](/images/wiki/_shared/Saga_georef_action.png) `Action` в любом месте за пределами полигона, снимем выделение элемента. В окне свойств объекта (справа) в блоке `Display` изменим параметр `Fill Style` на `Transparent` (это сделает полигон прозрачным внутри), а потом определим свойства границы `Outline`, установив параметры цвета `Color – Red` и толщины линии `Size – 2`. Для применения внесенных изменений нажимаем `Apply`.

<div class="thumb tnone"><div class="thumbinner" style="width:202px;"><a href="/images/wiki/saga-vector/Saga_vector_11.png" class="image"><img alt="" src="/images/wiki/saga-vector/Saga_vector_11.png" decoding="async" width="200" height="433" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-vector/Saga_vector_11.png" class="internal" title="Увеличить"></a></div>последовательность шагов настройки параметров отображения</div></div></div>

### <a id="Линии"></a>Линии

На вкладке `Modules` двойным щелчком мыши запускаем модуль `Shapes – Tools => Create New Shapes Layer`. В диалоговом окне модуля задаем имя нового шейп-файла `Name` – *relief_pln*, а в поле `Shape Type` из выпадающего списка выбираем `Lines`. Прочие параметры (`Number of Attributes, Attributes`) оставляем без изменений и нажимаем `Okay`. Перейдя на вкладку `Data` можно видеть, что в списке слоев данных появился новый элемент группы `Shapes` – линия *relief_pln*.

<div class="thumb tnone"><div class="thumbinner" style="width:452px;"><a href="/images/wiki/saga-vector/Saga_vector_12.png" class="image"><img alt="Saga vector 12.png" src="/images/wiki/saga-vector/Saga_vector_12.png" decoding="async" width="450" height="201" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-vector/Saga_vector_12.png" class="internal" title="Увеличить"></a></div></div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:252px;"><a href="/images/wiki/saga-vector/Saga_vector_13.png" class="image"><img alt="Saga vector 13.png" src="/images/wiki/saga-vector/Saga_vector_13.png" decoding="async" width="250" height="165" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-vector/Saga_vector_13.png" class="internal" title="Увеличить"></a></div></div></div></div>

Двойным щелчком добавим новый слой на карту. Перейдя на вкладку `Maps` убедимся, что карта `M-37-121_utm` содержит уже три элемента – растровый слой *M-37-121_utm*, созданный ранее векторный полигональный слой *area_plg* и новый линейный слой *relief_pln*.

[![Saga vector 03.png](/images/wiki/saga-vector/Saga_vector_03.png)](/images/wiki/saga-vector/Saga_vector_03.png)

[![Saga vector 14.png](/images/wiki/saga-vector/Saga_vector_14.png)](/images/wiki/saga-vector/Saga_vector_14.png)

Для начала редактирования слоя вернемся на вкладку `Data` и в контекстном меню слоя *relief_pln* выберем пункт `Edit => Add Shape`.

<div class="thumb tnone"><div class="thumbinner" style="width:402px;"><a href="/images/wiki/saga-vector/Saga_vector_15.png" class="image"><img alt="Saga vector 15.png" src="/images/wiki/saga-vector/Saga_vector_15.png" decoding="async" width="400" height="436" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-vector/Saga_vector_15.png" class="internal" title="Увеличить"></a></div></div></div></div>

При помощи инструментов [![Saga georef zoom.png](/images/wiki/_shared/Saga_georef_zoom.png)](/images/wiki/_shared/Saga_georef_zoom.png) `Zoom` и [![Saga georef pan.png](/images/wiki/_shared/Saga_georef_pan.png)](/images/wiki/_shared/Saga_georef_pan.png) `Pan` увеличьте и удобно расположите в окне часть рабочего фрагмента топокарты. Определившись с начальной горизонталью, перейдите в режим [![Saga georef action.png](/images/wiki/_shared/Saga_georef_action.png)](/images/wiki/_shared/Saga_georef_action.png) `Action` и фиксируя узлы в перегибах (левый щелчок мыши) отрисуйте соответствующую линию. Чтобы остановить процесс редактирования в последнем узле сделайте правый щелчок мышью. В месте правого щелчка появится контекстное меню, в котором нужно убрать галочку рядом с `Edit Selected Shape`. Когда программа предложит сохранить изменения, согласитесь и нажмите `Да`. Повторяя предыдущие действия, т.е. добавляя новый элемент для каждой изолинии, векторизируйте все горизонтали выбранного фрагмента (и основные, и дополнительные).

Процесс редактирования векторных слоев в SAGA упрощается возможностями:

- <u>параллельного использования инструментов</u>. Например, в процессе проведения линии может возникнуть необходимость подвинуть карту или увеличить/ уменьшить ее. Для этого не нужно останавливать редактирование – просто выберите необходимый инструмент ([![Saga georef pan.png](/images/wiki/_shared/Saga_georef_pan.png)](/images/wiki/_shared/Saga_georef_pan.png) `Pan`, [![Saga georef zoom.png](/images/wiki/_shared/Saga_georef_zoom.png)](/images/wiki/_shared/Saga_georef_zoom.png) `Zoom` или [![Saga georef fullext.png](/images/wiki/_shared/Saga_georef_fullext.png)](/images/wiki/_shared/Saga_georef_fullext.png) `Zoom To Full Extent`). Воспользуйтесь им, чтобы, например, переместить карту, а затем снова нажмите [![Saga georef action.png](/images/wiki/_shared/Saga_georef_action.png)](/images/wiki/_shared/Saga_georef_action.png) `Action` – курсор автоматически перейдет в режим редактирования в том самом месте, где вы вынуждены были прерваться;

- <u>повторного редактирования элементов</u>. В том случае, если вы хотите модифицировать фрагмент уже проведенной линии, выделите ее [![Saga georef action.png](/images/wiki/_shared/Saga_georef_action.png)](/images/wiki/_shared/Saga_georef_action.png) `Action` - протяните курсор по линии, удерживая нажатой левую кнопку мыши, и она подсветится красным цветом. После этого из контекстного меню слоя выберите `Edit => Edit Selected Shape`.

<div class="thumb tnone"><div class="thumbinner" style="width:402px;"><a href="/images/wiki/saga-vector/Saga_vector_16.png" class="image"><img alt="Saga vector 16.png" src="/images/wiki/saga-vector/Saga_vector_16.png" decoding="async" width="400" height="397" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-vector/Saga_vector_16.png" class="internal" title="Увеличить"></a></div></div></div></div>

Вид выбранной линии изменится таким образом, что станут видимыми узловые точки. Для их редактирования воспользуйтесь [![Saga georef action.png](/images/wiki/_shared/Saga_georef_action.png)](/images/wiki/_shared/Saga_georef_action.png) `Action`, который в зависимости от объекта наведения, может работать в режимах:

[<img alt="Saga vector 17.png" src="/images/wiki/saga-vector/Saga_vector_17.png" decoding="async" width="25" height="25">](/images/wiki/saga-vector/Saga_vector_17.png)

\- выделение узла левым щелчком мыши, изменение его местоположения при движении мыши с нажатой левой кнопкой, удаление `Delete`'ом с клавиатуры;

[<img alt="Saga vector 18.png" src="/images/wiki/saga-vector/Saga_vector_18.png" decoding="async" width="25" height="25">](/images/wiki/saga-vector/Saga_vector_18.png)

\- добавление узловых точек.

Для сохранения внесенных изменений из контекстного меню слоя выберите пункт `Edit` и снимите галочку с `Edit Selected Shape`;

- <u>добавления части объекта</u>. Иногда возникает необходимость создания так называемых составных объектов (multipart fetaures): например, когда горизонталь прерывается или выходит за границы векторизируемого участка и возвращается. В таком случае из пункта редактирования контекстного меню слоя следует выбрать `Edit => Add Part`.

<span style="color:red"><b>NB</b></span> Элемент к которому добавляется часть, должен находиться в режиме редактирования.

<div class="thumb tnone"><div class="thumbinner" style="width:402px;"><a href="/images/wiki/saga-vector/Saga_vector_19.png" class="image"><img alt="Saga vector 19.png" src="/images/wiki/saga-vector/Saga_vector_19.png" decoding="async" width="400" height="381" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-vector/Saga_vector_19.png" class="internal" title="Увеличить"></a></div></div></div></div>

В результате будет создан объект, состоящий из нескольких фрагментов, но ГИС будет воспринимать его как единый элемент шейп-файла, представленный одной строкой атрибутивной таблицы.

- <u>удаления элементов</u>. Для этого выделите изолинию [![Saga georef action.png](/images/wiki/_shared/Saga_georef_action.png)](/images/wiki/_shared/Saga_georef_action.png) `Action` и нажмите `Delete` с клавиатуры.

По окончании редактирования сохраните файл: из контекстного меню *relief_pln* выберите `Save As…` и укажите путь к рабочей папке проекта на диске.

### <a id="Точки"></a>Точки

На вкладке `Modules` двойным щелчком мыши запускаем модуль `Shapes – Tools => Create New Shapes Layer`. В диалоговом окне модуля задаем имя нового шейп-файла `Name` – *relief_pnt*, а в поле `Shape Type` из выпадающего списка выбираем `Point`. Прочие параметры (`Number of Attributes, Attributes`) оставляем без изменений и нажимаем `Okay`. Перейдя на вкладку `Data` можно видеть, что в списке слоев данных появился новый элемент группы `Shapes` – точки *relief_pnt*.

<div class="thumb tnone"><div class="thumbinner" style="width:452px;"><a href="/images/wiki/saga-vector/Saga_vector_20.png" class="image"><img alt="Saga vector 20.png" src="/images/wiki/saga-vector/Saga_vector_20.png" decoding="async" width="450" height="190" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-vector/Saga_vector_20.png" class="internal" title="Увеличить"></a></div></div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:252px;"><a href="/images/wiki/saga-vector/Saga_vector_21.png" class="image"><img alt="Saga vector 21.png" src="/images/wiki/saga-vector/Saga_vector_21.png" decoding="async" width="250" height="189" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-vector/Saga_vector_21.png" class="internal" title="Увеличить"></a></div></div></div></div>

Двойным щелчком добавим новый слой на карту. Перейдя на вкладку `Maps` увидим, что карта `M-37-121_utm` содержит уже четыре элемента – растровый слой *M-37-121_utm*, созданные ранее векторные слои *area_plg*, *relief_pln* и новый точечный слой *relief_pnt*.

[![Saga vector 03.png](/images/wiki/saga-vector/Saga_vector_03.png)](/images/wiki/saga-vector/Saga_vector_03.png)

[![Saga vector 22.png](/images/wiki/saga-vector/Saga_vector_22.png)](/images/wiki/saga-vector/Saga_vector_22.png)

Для начала редактирования слоя вернемся во вкладку `Data` и в контекстном меню слоя *relief_pnt* выберем пункт `Edit => Add Shape`.

<div class="thumb tnone"><div class="thumbinner" style="width:402px;"><a href="/images/wiki/saga-vector/Saga_vector_23.png" class="image"><img alt="Saga vector 23.png" src="/images/wiki/saga-vector/Saga_vector_23.png" decoding="async" width="400" height="401" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-vector/Saga_vector_23.png" class="internal" title="Увеличить"></a></div></div></div></div>

При помощи [![Saga georef zoom.png](/images/wiki/_shared/Saga_georef_zoom.png)](/images/wiki/_shared/Saga_georef_zoom.png) `Zoom` и [![Saga georef pan.png](/images/wiki/_shared/Saga_georef_pan.png)](/images/wiki/_shared/Saga_georef_pan.png) `Pan` увеличьте и удобно расположите в окне часть рабочего фрагмента топокарты. Определившись с высотной отметкой, [![Saga georef action.png](/images/wiki/_shared/Saga_georef_action.png)](/images/wiki/_shared/Saga_georef_action.png) `Action` поставьте точку.

<span style="color:red"><b>NB</b></span> Если вы не хотите создавать составной объект (multipart feature), после постановки каждой точки необходимо отключать галочку рядом с `Edit Selected Shape`.

<div class="thumb tnone"><div class="thumbinner" style="width:402px;"><a href="/images/wiki/saga-vector/Saga_vector_24.png" class="image"><img alt="Saga vector 24.png" src="/images/wiki/saga-vector/Saga_vector_24.png" decoding="async" width="400" height="374" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-vector/Saga_vector_24.png" class="internal" title="Увеличить"></a></div></div></div></div>

Таким образом, для корректного представления всех высотных отметок нам необходимо каждый раз добавлять новый элемент. Когда программа предложит сохранить изменения, согласитесь и нажмите `Да`. По окончании редактирования сохраните файл: из контекстного меню *relief_pnt* выберите `Save As…` и укажите путь к рабочей папке проекта на диске.

## <a id="Заполнение_атрибутивной_таблицы"></a>Заполнение атрибутивной таблицы

Чтобы открыть атрибутивную таблицу слоя, выберите из его контекстного меню пункт `Attributes => Show`.

<div class="thumb tright"><div class="thumbinner" style="width:302px;"><a href="/images/wiki/saga-vector/Saga_vector_25.png" class="image"><img alt="Saga vector 25.png" src="/images/wiki/saga-vector/Saga_vector_25.png" decoding="async" width="300" height="305" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-vector/Saga_vector_25.png" class="internal" title="Увеличить"></a></div></div></div></div>

[![Saga vector 26.png](/images/wiki/saga-vector/Saga_vector_26.png)](/images/wiki/saga-vector/Saga_vector_26.png)

Внешний вид панели инструментов изменится в соответствии с основными задачами редактирования атрибутивных таблиц:

[![Saga vector add field.png](/images/wiki/saga-vector/Saga_vector_add_field.png)](/images/wiki/saga-vector/Saga_vector_add_field.png)

\- добавить поле;

[![Saga vector delete fields.png](/images/wiki/saga-vector/Saga_vector_delete_fields.png)](/images/wiki/saga-vector/Saga_vector_delete_fields.png)

\- удалить поле/я;

[![Saga vector add record.png](/images/wiki/saga-vector/Saga_vector_add_record.png)](/images/wiki/saga-vector/Saga_vector_add_record.png)

\- добавить запись;

[![Saga vector insert record.png](/images/wiki/saga-vector/Saga_vector_insert_record.png)](/images/wiki/saga-vector/Saga_vector_insert_record.png)

\- вставить запись;

[![Saga vector delete selected records.png](/images/wiki/saga-vector/Saga_vector_delete_selected_records.png)](/images/wiki/saga-vector/Saga_vector_delete_selected_records.png)

\- удалить выбранные записи;

[![Saga vector delete all records.png](/images/wiki/saga-vector/Saga_vector_delete_all_records.png)](/images/wiki/saga-vector/Saga_vector_delete_all_records.png)

\- удалить все записи.

Первичная структура таблицы задавалась на этапе создания шейп-файла, поэтому сейчас она содержит лишь два поля по умолчанию: служебное поле *ID* и текстовое *NAME*. Поскольку мы не планируем вносить информацию в поле *NAME*, его лучше удалить инструментом [![Saga vector delete fields.png](/images/wiki/saga-vector/Saga_vector_delete_fields.png)](/images/wiki/saga-vector/Saga_vector_delete_fields.png) `Delete Fields`. В диалоговом окне `Delete Fields` отмечаем поле, которое хотим удалить (*NAME*) и нажимаем `Okay`.

[![Saga vector 27.png](/images/wiki/saga-vector/Saga_vector_27.png)](/images/wiki/saga-vector/Saga_vector_27.png)

Для добавления нового поля используем [![Saga vector add field.png](/images/wiki/saga-vector/Saga_vector_add_field.png)](/images/wiki/saga-vector/Saga_vector_add_field.png) `Add Field`. В появившемся диалоговом окне прописываем следующие свойства поля: название `Name` – *ABS_HEIGHT*, тип переменной `Field Type – 2 byte integer` (поскольку потенциально на карте могут встретится значения высоты горизонталей больше 255 м), прочие параметры диалога – `Insert Position` (поле относительно которого размещается новая колонка) и `Insert Method – after` (ее местоположение после/ до определенного поля) оставляем без изменений и нажимаем `Okay`.

[![Saga vector 28.png](/images/wiki/saga-vector/Saga_vector_28.png)](/images/wiki/saga-vector/Saga_vector_28.png)

В результате в атрибутивной таблице появится новое поле, в которое мы занесем значения абсолютной высоты для векторизированных горизонталей. Для удобства работы расположим рядом в рабочем окне карту и атрибутивную таблицу – это можно сделать через меню `Window => Tile Horizontally / Tile Vertically`. В результате при выделении строки таблицы мы одновременно будем видеть соответствующую горизонталь, что облегчит процесс ввода значений.

<div class="thumb tright"><div class="thumbinner" style="width:302px;"><a href="/images/wiki/saga-vector/Saga_vector_29.png" class="image"><img alt="Saga vector 29.png" src="/images/wiki/saga-vector/Saga_vector_29.png" decoding="async" width="300" height="238" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-vector/Saga_vector_29.png" class="internal" title="Увеличить"></a></div></div></div></div>

<div class="thumb tright"><div class="thumbinner" style="width:402px;"><a href="/images/wiki/saga-vector/Saga_vector_30.png" class="image"><img alt="Saga vector 30.png" src="/images/wiki/saga-vector/Saga_vector_30.png" decoding="async" width="400" height="294" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-vector/Saga_vector_30.png" class="internal" title="Увеличить"></a></div></div></div></div>

Чтобы добавить к атрибутивной таблице информацию про тип изолиний, снова воспользуемся [![Saga vector add field.png](/images/wiki/saga-vector/Saga_vector_add_field.png)](/images/wiki/saga-vector/Saga_vector_add_field.png) `Add Field`. В появившемся диалоге введем следующие значения: название `Name` – *LINE_TYPE*, тип переменной `Field Type – 1 byte integer` (будем вводить простые числовые коды), прочие параметры диалога – `Insert Position` (поле относительно которого размещается новая колонка) и `Insert Method – after` (ее местоположение после/ до определенного поля) оставляем без изменений и нажимаем `Okay`. Теперь в новое поле *LINE_TYPE* введем значения-коды, описывающие тип горизонтали – 0 (вспомогательная), 1 (основная), 2 (утолщенная). По окончании, атрибутивная таблица будет иметь примерно следующий вид:

[![Saga vector 31.png](/images/wiki/saga-vector/Saga_vector_31.png)](/images/wiki/saga-vector/Saga_vector_31.png)

Повторяя ту же последовательность шагов, дополним атрибутивную таблицу векторного точечного слоя. Для введения отметок значений абсолютной высоты создадим поле *ABS_HEIGHT* типа `4 byte floating point` (поскольку для точек отметки абсолютных высот представлены в виде десятичных дробей).

<span style="color:red"><b>NB</b></span> Заполняя поле, в качестве знака-разделителя используйте <span style="color:red"><b>.</b></span> «точку», а не **,** «~~запятую~~».

Для описания типа высотной отметки создадим поле *POINT_TYPE* типа `1 byte integer`, присваивая код 0 точкам местности, а 1 – пунктам государственной геодезической сети.

## <a id="Расчет_пространственных_характеристик_объектов"></a>Расчет пространственных характеристик объектов

Как и большинство современных ГИС SAGA дает возможность автоматически рассчитывать пространственные характеристики для объектов векторных слоев, находящихся в спроецированной СК. В данном случае это ПСК UTM WGS84, поэтому результирующие величины будут представлены в единицах измерения используемой проекции, т.е. м и м<sup>2</sup>.

Для расчета пространственных характеристик полигонального слоя выберите модуль `Shapes – Polygons => Polygons Properties`<sup id="cite_ref-1" class="reference"><a href="#cite_note-1">&#91;1&#93;</a></sup>. В диалоговом окне в качестве обрабатываемого слоя укажите *area_plg*. Строку `<Polygons with Property Attributes` можно оставить без изменений, чтобы сразу добавить результаты в атрибутивную таблицу слоя.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/saga-vector/Saga_vector_36.png" class="image"><img alt="Saga vector 36.png" src="/images/wiki/saga-vector/Saga_vector_36.png" decoding="async" width="700" height="291" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-vector/Saga_vector_36.png" class="internal" title="Увеличить"></a></div></div></div></div>

После появления сообщения <span style="color:green"><i>Module execution succeeded</i></span>, откроем атрибутивную таблицу слоя, в которой появятся два новых поля:

[![Saga vector 37.png](/images/wiki/saga-vector/Saga_vector_37.png)](/images/wiki/saga-vector/Saga_vector_37.png)

Зная, что линии километровой сетки на карте проведены через каждые 2 000 м, а размер нашего полигона задавался участком 5×5 квадратов, несложно проверить результат. При одной стороне полигона в 10 000 м (10 км) его периметр будет 40 000 м (40 км), а площадь – 100 000 000 м<sup>2</sup> (100 км<sup>2</sup>). Как видим, рассчитанные по векторному слою значения близки к приведенным. Незначительные расхождения объясняются тем, что границы территории по карте проводились «на глаз», а не фиксировались по точкам с четко определенными координатами.

<div class="mw-references-wrap"><ol class="references">
<li id="cite_note-1"><span class="mw-cite-backlink"><a href="#cite_ref-1">↑</a></span> <span class="reference-text">Аналогичным образом пространственные характеристики могут быть рассчитаны и для полилинейного шейп-файла с помощью модуля <tt>Shapes – Lines => Lines Properties</tt> (длина линий, количество узлов и сегментов между ними). Геометрические характеристики точечного слоя не рассчитываются, но для добавления координат точек можно воспользоваться модулем <tt>Shapes – Points => Add coordinates to points</tt>.</span>
</li>
</ol></div>

## <a id="Настройка_параметров_отображения_слоев_в_соответствии_с_атрибутивными_данными"></a>Настройка параметров отображения слоев в соответствии с атрибутивными данными

Для слоя изолиний на вкладке `Object Properties` (справа), определившись с видом линии (`Line Style`), типом (`Type`) и цветом (`Сolor`), воспользуемся дополнительными возможностями визуализации. В пункте `Size` выберем атрибут, которым будет определяться размер символа (толщина линий) – `Attribute: LINE_TYPE:` количественное значение в данном случае будет связано с «важностью» горизонтали. Соответственно, установка параметров `Size Range: Minumum/ Maximum` в диапазоне `0-3`, будет изменять толщину линии пропорционально ее типу (самые тонкие – для промежуточных, а жирные – для утолщенных горизонталей).

Пункт `Labels` добавляет подписи к объектам на карте. Выберем поле, на основании которого будут делаться подписи `Attribute:` *ABS_HEIGHT*. Параметры шрифта подписей (тип, размер, цвет) определяются пунктом `Font`. Чтобы все внесенные изменения вступили в силу, не забудьте нажать `Apply`.

<div class="thumb tnone"><div class="thumbinner" style="width:202px;"><a href="/images/wiki/saga-vector/Saga_vector_32.png" class="image"><img alt="" src="/images/wiki/saga-vector/Saga_vector_32.png" decoding="async" width="200" height="432" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-vector/Saga_vector_32.png" class="internal" title="Увеличить"></a></div>последовательность шагов настройки параметров отображения</div></div></div>

Настроим параметры отображения точечного слоя. Чтобы разные типы точек отображались разными цветами, в пункте `Colors` из выпадающего списка `Type` выберите `Lookup Table`. Далее в параметрах `Lookup Table` сначала установите `Attribute:` *POINT_TYPE*, а затем перейдите в саму `Table` и установите следующие параметры:

<div class="thumb tnone"><div class="thumbinner" style="width:402px;"><a href="/images/wiki/saga-vector/Saga_vector_33.png" class="image"><img alt="Saga vector 33.png" src="/images/wiki/saga-vector/Saga_vector_33.png" decoding="async" width="400" height="295" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-vector/Saga_vector_33.png" class="internal" title="Увеличить"></a></div></div></div></div>

Далее задайте параметры отображения точечного слоя, например, так:

<div class="thumb tnone"><div class="thumbinner" style="width:202px;"><a href="/images/wiki/saga-vector/Saga_vector_34.png" class="image"><img alt="" src="/images/wiki/saga-vector/Saga_vector_34.png" decoding="async" width="200" height="384" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-vector/Saga_vector_34.png" class="internal" title="Увеличить"></a></div>последовательность шагов настройки параметров отображения</div></div></div>

После применения всех настроек и отключения слоя растровой подложки, карта будет выглядеть следующим образом:

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/saga-vector/Saga_vector_35.png" class="image"><img alt="Saga vector 35.png" src="/images/wiki/saga-vector/Saga_vector_35.png" decoding="async" width="500" height="487" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/saga-vector/Saga_vector_35.png" class="internal" title="Увеличить"></a></div></div></div></div>

## <a id="Ссылки_по_теме"></a>Ссылки по теме

Больше про работу с SAGA:\
[Olaya, V. A gentle introduction to SAGA GIS. 2004.](http://volaya.es/pdf/SagaManual.pdf)<br>
[Cimmery, V. User Guide for SAGA. Vol. 1,2. 2010](http://sourceforge.net/projects/saga-gis/files/SAGA%20-%20Documentation/SAGA%202%20User%20Guide/)

Векторизация в другом ПО ГИС:\
[Создание и редактирование векторных слоев средствами QGIS](/qa/qgis-vector/)\
[Векторизация в GRASS (п. 11.6)](/docs/grass/tutorial60/11r.html)\
[Работа с векторными данными в ArcGIS](/docs/giscourse/19-vectorwork.html)
