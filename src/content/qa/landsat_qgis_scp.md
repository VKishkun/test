---
title: 'Опыт классификации космоснимка Landsat с помощью Semi-Automatic Classification Plugin в QGIS'
ann: 'Данная статья описывает опыт работы с Semi-Automatic Classification Plugin для QGIS для классификации снимка Landsat с целью выявления лесонарушений на примере НП "Орловское полесье", а также содержит пошаговую инструкцию для лесного дешифрирования снимка с помощью данного плагина.'
created: 2016-02-21
authors:
  - name: 'Zubr'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=16406'
forumThread: 20621
---

***Карпачев Андрей Петрович, научный сотрудник НП "Орловское полесье"***

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Цели проекта](#Цели_проекта)
- [2 Определение и формирование макроклассов, проведение классификации](#Определение_и_формирование_макроклассов,_проведение_классификации)
  - [2.1 1. Подготовка](#1._Подготовка)
  - [2.2 2. Начало работы](#2._Начало_работы)
  - [2.3 3.Формирование директорий](#3.Формирование_директорий)
  - [2.4 4. ROI и SIG](#4._ROI_и_SIG)
  - [2.5 5. Классификация](#5._Классификация)
- [3 Конкретизация и корректировка результатов классификации; представление результатов, вывод](#Конкретизация_и_корректировка_результатов_классификации;_представление_результатов,_вывод)
  - [3.1 Загрузка исходного снимка Landsat. Атмосферная коррекция](#Загрузка_исходного_снимка_Landsat._Атмосферная_коррекция)
- [4 Выводы](#Выводы)
- [5 Литература](#Литература)

## <a id=".D0.A6.D0.B5.D0.BB.D0.B8_.D0.BF.D1.80.D0.BE.D0.B5.D0.BA.D1.82.D0.B0"></a><a id="Цели_проекта"></a>Цели проекта

1\) Выявление участков усохшего и нарушенного леса на территории НП «Орловское полесье».

2\) Общее дешифрирование фрагмента территории Орловско-Брянско-Калужского региона.

Для реализации классификации были выбраны тестовые участки на основе материалов лесоустройства. Примеры этих участков показаны на рисунке ниже.

[<img alt="Отметка тестовых участков на местности: 1 - лиственный лес 2 - хвойный лес 3 - нарушенный лес, усыхание 4 - санитарная вырубка, голая почва 5 - пойма реки, голая почва" src="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_01.png" decoding="async" width="500" height="383">](/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_01.png "Отметка тестовых участков на местности: 1 - лиственный лес 2 - хвойный лес 3 - нарушенный лес, усыхание 4 - санитарная вырубка, голая почва 5 - пойма реки, голая почва")

## <a id=".D0.9E.D0.BF.D1.80.D0.B5.D0.B4.D0.B5.D0.BB.D0.B5.D0.BD.D0.B8.D0.B5_.D0.B8_.D1.84.D0.BE.D1.80.D0.BC.D0.B8.D1.80.D0.BE.D0.B2.D0.B0.D0.BD.D0.B8.D0.B5_.D0.BC.D0.B0.D0.BA.D1.80.D0.BE.D0.BA.D0.BB.D0.B0.D1.81.D1.81.D0.BE.D0.B2.2C_.D0.BF.D1.80.D0.BE.D0.B2.D0.B5.D0.B4.D0.B5.D0.BD.D0.B8.D0.B5_.D0.BA.D0.BB.D0.B0.D1.81.D1.81.D0.B8.D1.84.D0.B8.D0.BA.D0.B0.D1.86.D0.B8.D0.B8"></a><a id="Определение_и_формирование_макроклассов,_проведение_классификации"></a>Определение и формирование макроклассов, проведение классификации

### <a id="1._Подготовка"></a>1. Подготовка

а) На этом этапе мы должны подготовить область (тестовый участок) на базе космоснимка Landsat 8 за сентябрь 2014 года на территорию Орловско-Брянско-Калужского региона включая границы НП «Орловское полесье». Космоснимок можно "собрать" непосредственно в QGIS, как показано [здесь](/qa/qgis-landsat-merge/). Для данного проекта нам понадобятся 6 диапазонов: R, G, B, ближний ИК, коротковолновый ИК-1 и ИК-2. В работе необходимо использовать изображение, полученное из шести каналов (2-7), иначе плагин отказывается строить спектрограммы (однако, классификация выполнена будет), а этот момент важен для последующих расчётов и анализа.

### <a id="2._Начало_работы"></a>2. Начало работы

Полученный растр добавляем в QGIS с помощью соответствующей кнопки. [![Landsat qgis scp 02.png](/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_02.png)](/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_02.png)

Чтобы добавить наш космоснимок непосредственно в плагин, нажимаем на кнопку "обновить" в плагине (рисунок ниже).

[<img alt="Загрузка собранного изображения и загрузка его в плагин" src="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_03.png" decoding="async" width="500" height="66">](/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_03.png "Загрузка собранного изображения и загрузка его в плагин")

Для более точной визуализации объекта наблюдения можно использовать функцию "RGB: представить снимок в синтезированных и натуральных цветах".

<div class="thumb tnone"><div class="thumbinner" style="width:217px;"><a href="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_04.png" class="image"><img alt="" src="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_04.png" decoding="async" width="215" height="43" class="thumbimage"></a>  <div class="thumbcaption">Функция плагина RGB</div></div></div>

### <a id="3.Формирование_директорий"></a>3.Формирование директорий

После загрузки космоснимка нам необходимо сформировать директории, куда впоследствии запишутся файлы ROI и файлы сигнатур.

Переходим в раздел интерфейса плагина, отвечающего за регионы интереса (ROI):

<div class="thumb tnone"><div class="thumbinner" style="width:326px;"><a href="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_05.png" class="image"><img alt="" src="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_05.png" decoding="async" width="324" height="629" class="thumbimage"></a>  <div class="thumbcaption">Часть плагина, отвечающая за формирование, редактирование и запись ROI</div></div></div>

Нажимаем на кнопку "New shp" и задаём на рабочем столе папку с названием ROI, затем открываем и сохраняем документ с названием ROI (сюда будут записываться наши регионы интереса). Переходим в раздел интерфейса плагина, отвечающего за формирование сигнатур и классификацию.

Нажимаем на кнопку "SAVE" и на рабочем столе создаем папку SIG, в которой будет находиться документ с названием SIG. Здесь будут храниться наши сигнатуры для дальнейшей классификации.

### <a id="4._ROI_и_SIG"></a>4. ROI и SIG

Приступим к формированию файлов "регионов интереса" и сигнатур (рисунок 4).

<div class="thumb tnone"><div class="thumbinner" style="width:359px;"><a href="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_06.png" class="image"><img alt="" src="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_06.png" decoding="async" width="357" height="656" class="thumbimage"></a>  <div class="thumbcaption">Раздел интерфейса, отвечающий за запись и редактирование SIG, а также за проведение классификации</div></div></div>

а) Для объектов с большой площадью, таких как зеркала озёр, используем кнопку полигонального захвата пикселей.

<div class="thumb tnone"><div class="thumbinner" style="width:414px;"><a href="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_07.png" class="image"><img alt="" src="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_07.png" decoding="async" width="412" height="306" class="thumbimage"></a>  <div class="thumbcaption">Кнопка для полигонального захвата пикселей. Пример захвата</div></div></div>

После задаём выбранному объекту id и название и нажимаем на "SAVE ROI".

<div class="thumb tnone"><div class="thumbinner" style="width:430px;"><a href="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_08.png" class="image"><img alt="" src="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_08.png" decoding="async" width="428" height="166" class="thumbimage"></a>  <div class="thumbcaption">Раздел плагина, предназначенный для присвоения информации и записи региона интереса</div></div></div>

После записи ROI автоматически изменится и лист сигнатур.

б) Теперь перейдём к захвату пикселей, характеризующих застройку населенных пунктов, и используем коэффициент радиуса захвата.

<div class="thumb tnone"><div class="thumbinner" style="width:406px;"><a href="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_09.png" class="image"><img alt="" src="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_09.png" decoding="async" width="404" height="433" class="thumbimage"></a>  <div class="thumbcaption">Визуальное представление населенного пункта</div></div></div>

В строчке "Range radius" меняем коэффициент на 2000, нажимаем на кнопку с плюсом и переходим к захвату пикселей на снимке.

<div class="thumb tnone"><div class="thumbinner" style="width:446px;"><a href="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_10.png" class="image"><img alt="" src="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_10.png" decoding="async" width="444" height="274" class="thumbimage"></a>  <div class="thumbcaption">Изменение range radius</div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:480px;"><a href="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_11.png" class="image"><img alt="" src="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_11.png" decoding="async" width="478" height="343" class="thumbimage"></a>  <div class="thumbcaption">Захваченные пиксели городской застройки + элементы дорог</div></div></div>

Даём id и название элементу ROI (2, Built-up / 2, Buildings) и нажимаем "save roi" (снова произойдёт отображение в листе сигнатур).

в) Теперь выделим участки голого грунта (с/х угодия) таким же образом. Ввиду большого разнообразия цветности открытого грунта (в примере от фиолетового до слабого марганцового) увеличим радиус захвата до 3500. Выбираем оптимальный вариант отображения.

<div class="thumb tnone"><div class="thumbinner" style="width:787px;"><a href="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_12.png" class="image"><img alt="" src="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_12.png" decoding="async" width="785" height="326" class="thumbimage"></a>  <div class="thumbcaption">Захваченные пиксели голой почвы и с/х</div></div></div>

Даём id и название элементу ROI (3, Bare soil / 3, sh) и нажимаем "save roi" (снова произойдёт отображение в листе сигнатур).

г) Теперь мы переходим непосредственно к главной задаче проекта: поиску и идентификации леса и участков нарушенного леса (Vegetation:Veg). В данном варианте нам нужно разбить территорию леса на хвойную составляющую (h), лиственную (l) и нарушенную (d: defect).

<div class="thumb tnone"><div class="thumbinner" style="width:346px;"><a href="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_13.png" class="image"><img alt="" src="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_13.png" decoding="async" width="344" height="490" class="thumbimage"></a>  <div class="thumbcaption">Фрагмент территории наблюдения НП "Орловское полесье":  у - усохшие участки; вырубка - проведенная в 2014 году санитарная вырубка</div></div></div>

Начнём с нарушенного леса. Выберем коэффициент радиуса захвата равным 550.

<div class="thumb tnone"><div class="thumbinner" style="width:362px;"><a href="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_14.png" class="image"><img alt="" src="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_14.png" decoding="async" width="360" height="431" class="thumbimage"></a>  <div class="thumbcaption">Отмеченный (захваченные пиксели) участок усохшего леса</div></div></div>

Даём id и название элементу ROI (4, Veg / 4, d) и нажимаем "save roi" (снова произойдёт отображение в листе сигнатур). Далее таким же образом захватываем тёмно-зеленые пиксели, характерные для хвои (range radius = 1000), и светло-зелёные, характерные для листвы (range radius = 2000) Лиственный и хвойные лес в данном случае были отнесены к разным ROI путём изменения параметров записи регионов интереса и сохранения по порядку, т.е. 5, Veg / 5, h и 6, Veg / 6, l соответственно.

д) Переходим в лист сигнатур.

<div class="thumb tnone"><div class="thumbinner" style="width:294px;"><a href="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_15.png" class="image"><img alt="" src="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_15.png" decoding="async" width="292" height="309" class="thumbimage"></a>  <div class="thumbcaption">Лист сигнатур. Записанные сигнатуры в авто-цветах</div></div></div>

По мере записи ROI в листе SIG сформировались строчки с соответствующими названиями и классами регионов интереса, а также задался цвет. Теперь мы должны изменить цвет для финальной визуализации классифицированного изображения. Изменяем цвета примерно вот так:

<div class="thumb tnone"><div class="thumbinner" style="width:332px;"><a href="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_16.png" class="image"><img alt="" src="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_16.png" decoding="async" width="330" height="274" class="thumbimage"></a>  <div class="thumbcaption">Изменение цветовых характеристик в листе сигнатур ( цвета изменены на более привычные)</div></div></div>

### <a id="5._Классификация"></a>5. Классификация

Теперь выбираем метод классификации (в разделе интерфейса плагина, отвечающего за сигнатуры), выбираем "Spectral Angle Mapping", "Size = 500" и наводим курсор на космоснимок.

<div class="thumb tnone"><div class="thumbinner" style="width:383px;"><a href="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_17.png" class="image"><img alt="" src="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_17.png" decoding="async" width="381" height="257" class="thumbimage"></a>  <div class="thumbcaption">Выбор метода классификации (пример)</div></div></div>

После нажимаем на кнопку "perform classification", создаем папку "classification" и называем в ней документ "classification.tif". Классификация выполнена.

Хочется отметить следующее: если для демонстрации результатов классификации более ничего не требуется (т.е. визуализация проекта отвечает реальным полевым объектам), то дальнейшую более углубленную обработку проводить необязательно. Что касается пиксельного захвата – то можно посоветовать пользоваться кнопкой "show", т.е. определить пиксели, отметить их и далее посмотреть, как они ложатся и не втягиваются ли лишние. Поэтому с коэффициентом захвата можно "поиграть" до определения оптимального отображения (не обязательно использовать числа, указанные в руководстве). Также нелишним, если позволяет снимок (т.е. без проведения атмосферной коррекции), будет отметить дороги и травянистые сообщества. Ошибки, связанные с втягиванием пикселей в какой-то другой класс, предлагается не исправлять, а добавить новый (по очереди в соответствии с id) класс, корректно отображающий объект. Появление жёлтой строчки в QGIS (предупреждение) будет свидетельствовать о пересечении выбранных классов; проверку можно осуществить по графику спектральных кривых. Тот класс, который получился ошибочным, предлагается просто забелить (изменить цвет на белый): так как в проекте нас интересует нарушенная и ненарушенная растительность, белым у нас будет: почва, застройка; воду оставляем без изменений.

## <a id=".D0.9A.D0.BE.D0.BD.D0.BA.D1.80.D0.B5.D1.82.D0.B8.D0.B7.D0.B0.D1.86.D0.B8.D1.8F_.D0.B8_.D0.BA.D0.BE.D1.80.D1.80.D0.B5.D0.BA.D1.82.D0.B8.D1.80.D0.BE.D0.B2.D0.BA.D0.B0_.D1.80.D0.B5.D0.B7.D1.83.D0.BB.D1.8C.D1.82.D0.B0.D1.82.D0.BE.D0.B2_.D0.BA.D0.BB.D0.B0.D1.81.D1.81.D0.B8.D1.84.D0.B8.D0.BA.D0.B0.D1.86.D0.B8.D0.B8.3B_.D0.BF.D1.80.D0.B5.D0.B4.D1.81.D1.82.D0.B0.D0.B2.D0.BB.D0.B5.D0.BD.D0.B8.D0.B5_.D1.80.D0.B5.D0.B7.D1.83.D0.BB.D1.8C.D1.82.D0.B0.D1.82.D0.BE.D0.B2.2C_.D0.B2.D1.8B.D0.B2.D0.BE.D0.B4"></a><a id="Конкретизация_и_корректировка_результатов_классификации;_представление_результатов,_вывод"></a>Конкретизация и корректировка результатов классификации; представление результатов, вывод

*Для этого раздела нам нужно будет подготовить shp-файл (квадрат) тренировочной территории, т.е. часть территории, на которой мы будет проводить дальнейшую классификацию. Шейп-файл лучше сразу же подготовить в QGIS; обратите внимание на проекцию, используемую в проекте (в данном проекте проекция EPSG: 32636, WGS 84/ UTM zone 36N).*

### <a id="Загрузка_исходного_снимка_Landsat._Атмосферная_коррекция"></a>Загрузка исходного снимка Landsat. Атмосферная коррекция

а) Вызовем панель загрузки снимка иконкой [![Landsat qgis scp 18.png](/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_18.png)](/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_18.png) или так:

<div class="thumb tnone"><div class="thumbinner" style="width:431px;"><a href="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_19.png" class="image"><img alt="" src="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_19.png" decoding="async" width="429" height="339" class="thumbimage"></a>  <div class="thumbcaption">Вариант открытия панели загрузки снимка Landsat</div></div></div>

Далее мы оказываемся на вкладке параметров снимка, здесь нам предлагается создать или выбрать директорию загрузки снимка. Сделать это можно, нажав на кнопку "Select Landsat database directory" и выбрав путь к папке (или создать). Hазовём папку "LandsatDB", нажмём "OK". Теперь ставим галочку в графе "Only Landsat 8" и жмём "Update database" для обновления (ОК). Далее мы должны ввести Image ID (смотрим из предыдущей части анализа на номер архива космоснимка, это оно и есть; в данном проекте это "LC81790232014255LGN00"). Продвинутый пользователь может внести координаты интересующей территории. Нажимаем "Find images". В "image list" появится строчка с записью о космоснимке. Нажимаем на "display image preview" для отображения снимка.

<div class="thumb tnone"><div class="thumbinner" style="width:572px;"><a href="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_20.png" class="image"><img alt="" src="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_20.png" decoding="async" width="570" height="410" class="thumbimage"></a>  <div class="thumbcaption">Preview  снимка</div></div></div>

При увеличении масштаба мы видим: качество детализации низкое. Теперь нам необходимо задать параметры загрузки космоснимка. Карточка параметров загрузки должна выглядеть вот так (в нашем примере):

<div class="thumb tnone"><div class="thumbinner" style="width:633px;"><a href="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_21.png" class="image"><img alt="" src="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_21.png" decoding="async" width="631" height="165" class="thumbimage"></a>  <div class="thumbcaption">Параметры загрузки снимка (выбор каналов)</div></div></div>

Нажимаем на "download images from list" (выбираем рабочий стол) и ждём загрузки. В зависимости от особенностей вашего компьютера и подключения к Интернету загрузка может занять разное (иногда значительное) время. Ход загрузки мы можем наблюдать в интерфейсе QGIS.

<div class="thumb tnone"><div class="thumbinner" style="width:483px;"><a href="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_22.png" class="image"><img alt="" src="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_22.png" decoding="async" width="481" height="91" class="thumbimage"></a>  <div class="thumbcaption">Ход загрузки снимка</div></div></div>

Конец загрузки будет сопровождаться звуковым эффектом. Удаляем из QGIS слой космоснимка.

Нажимаем на иконку [![Landsat qgis scp 23.png](/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_23.png)](/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_23.png), в открывшейся форме заходим на вкладку "Landsat". Жмём на кнопку "Select directory" и на рабочем столе ищем и открываем папку со снимком (ОК) – в форме откроются строчки с каналами. Далее ставим галочку в "Apply DOS1 atmospheric correction". Форма должна иметь следующий вид:

<div class="thumb tnone"><div class="thumbinner" style="width:559px;"><a href="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_24.png" class="image"><img alt="" src="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_24.png" decoding="async" width="557" height="419" class="thumbimage"></a>  <div class="thumbcaption">Заполненная карточка (вкладка) по снимку Landsat, preprocessing</div></div></div>

Жмём на "perform conversion"; в папке со снимком создаём папку с названием "REF" (ok-ok). Ждём окончания процесса (звуковой сигнал).

<div class="thumb tnone"><div class="thumbinner" style="width:490px;"><a href="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_25.png" class="image"><img alt="" src="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_25.png" decoding="async" width="488" height="353" class="thumbimage"></a>  <div class="thumbcaption">RT-снимок после коррекции</div></div></div>

В данном проекте выполнение атмосферной коррекции имеет характер проверки (демонстрационный характер). Было необходимым проверить работу данной функции плагина.

В QGIS отобразятся 7 каналов с префиксом "RT". Далее нам будет необходимо открыть заранее подготовленный shp-файл тренировочной территории и произвести прикрепление этого квадрата к снимку (clip).

Кнопкой [![Landsat qgis scp 26.png](/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_26.png)](/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_26.png) добавляем shp-файл (в текущем проекте этот файл назван "test_location").

<div class="thumb tnone"><div class="thumbinner" style="width:432px;"><a href="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_27.png" class="image"><img alt="" src="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_27.png" decoding="async" width="430" height="445" class="thumbimage"></a>  <div class="thumbcaption">Снимок + территория наблюдения (shp-файл)</div></div></div>

В форме плагина [![Landsat qgis scp 23.png](/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_23.png)](/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_23.png) нажимаем на вкладку "Clip multiple rasters". Далее нажимаем на "refresh list" – "select all". Ставим галочку на "use shapefile for clipping", жмём "refresh list" - в строчке отобразится шейп-файл. Теперь нажимаем "Clip selected rasters" (на рабочем столе создаем папку "clip"; ок-ок) – звуковой сигнал. Полученный вид в QGIS:

<div class="thumb tnone"><div class="thumbinner" style="width:348px;"><a href="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_28.png" class="image"><img alt="" src="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_28.png" decoding="async" width="346" height="349" class="thumbimage"></a>  <div class="thumbcaption">Clip-изображение:снимок + территория наблюдения (шейп-файл)</div></div></div>

Нажимаем на любой слой с префиксом "clip_RT", правой кнопкой выходим в свойства и нажимаем "увеличить до слоя". Таким образом, мы ограничиваем территорию исследования. Далее мы отключаем и удаляем все слои с префиксом "RT".

Следующим этапом мы создаем "band set", т.е. набор каналов. Нажимаем на иконку [![Landsat qgis scp 29.png](/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_29.png)](/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_29.png) (открывается форма) – нажимаем "select all", потом "add rasters to set". Справа будут кнопки со стрелочками (control bands) – ими можно передвигать порядок каналов. В строчке "quick wavelength settings" выбираем Landsat 8 Oli \[bands 2, 3, 4, 5, 6, 7\].

[<img alt="Функция band set" src="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_30.png" decoding="async" width="700" height="35">](/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_30.png "Функция band set")

В плагине у нас теперь отобразился набор каналов, и в дальнейшем процессе в строчке RGB мы сможем составить свою комбинацию каналов для наилучшей визуализации объектов (ну или воспользоваться предложенными). Теперь, после настройки дополнительных параметров, мы можем продолжить классификацию. Иконкой [![Landsat qgis scp 26.png](/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_26.png)](/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_26.png) открываем shp-файл из папки ROI (из предыдущего раздела классификации) и загружаем регионы интереса. В разделе интерфейса плагина, отвечающем за регионы интереса, нажимаем на кнопку [![Landsat qgis scp 31.png](/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_31.png)](/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_31.png) выбираем файл. В ROI list отобразились записи. В разделе интерфейса плагина, отвечающем за сигнатуры, нажимаем "open", ищем папку из предыдущего раздела классификации (SIG) и из неё открываем XML-файл. В списке отобразятся сигнатуры. Теперь настроим цвета композита (в примере каналы 5-4-6). После окраски визуально определим травянистые сообщества и, выбрав оптимально отражающий объект (коэффициент захвата), так же, как в предыдущем разделе классификации, создадим и сохраним новый регион интереса. Важный момент: теперь к макроклассу Veg (vegetation) добавим новый ROI (grassland). В "MC ID" ставим "4" (в предыдущей части так мы назвали класс вегетации); в "MC Info" ставим "Veg"; в "C ID" ставим номер по порядку (в данном случае это номер 14, потому что ранее автор проводил несколько раз классификацию для закрепления навыка); в "C Info" вписываем название "grassland" и жмём "Save ROI".

Нажмём на строчку "grassland", далее на кнопку [![Landsat qgis scp 32.png](/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_32.png)](/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_32.png). Отобразится спектральная кривая:

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_33.png" class="image"><img alt="" src="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_33.png" decoding="async" width="600" height="335" class="thumbimage"></a>  <div class="thumbcaption">Кривая травы в графике</div></div></div>

Проведя курсором по снимку, мы также сможем отметить некоторые закономерности: если выбрать все строки в листе сигнатур и нажать на кнопку [![Landsat qgis scp 32.png](/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_32.png)](/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_32.png) то мы получим спектральный график, который в дальнейшем можно использовать в математическом объяснении результатов.

<div class="thumb tnone"><div class="thumbinner" style="width:739px;"><a href="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_34.png" class="image"><img alt="" src="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_34.png" decoding="async" width="737" height="203" class="thumbimage"></a>  <div class="thumbcaption">ROI, представленные в форме графика</div></div></div>

Следующим пунктом выделим дороги и добавим их к классу застройки "Built-up" (2), в "C ID" ставим номер по порядку - 15, в "C Info" вписываем название "road" и жмём "Save ROI". В листе ROI при нажатии "C ID" стрелочками можно поправить нумерацию.

<div class="thumb tnone"><div class="thumbinner" style="width:262px;"><a href="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_35.png" class="image"><img alt="" src="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_35.png" decoding="async" width="260" height="145" class="thumbimage"></a>  <div class="thumbcaption">Фрагменты дорожного полотна</div></div></div>

Осталось финализировать классификацию (дополнительную). По желанию (и для поиска наилучшего отображения результата классификации) можно выбрать другой классификационный алгоритм и размер окна. Нажимаем +. В конце процесса нажимаем "perform classification", выбираем папку для сохранения. Данный способ (второй раздел) позволяет нам конкретизировать объекты городской застройки. В ходе данного проекта, когда требовалось провести анализ вегетационной составляющей территории, способ имел ведущее значение. Как отмечалось выше, элементы голой почвы, застройки и некоторые погрешности в определении класса были окрашены белым цветом.

<div class="thumb tnone"><div class="thumbinner" style="width:628px;"><a href="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_36.png" class="image"><img alt="" src="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_36.png" decoding="async" width="626" height="480" class="thumbimage"></a>  <div class="thumbcaption">Результат классификации</div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:522px;"><a href="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_37.png" class="image"><img alt="" src="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_37.png" decoding="async" width="520" height="496" class="thumbimage"></a>  <div class="thumbcaption">Полученное классифицированное изображение. Вариант с закраской белым цветом</div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:733px;"><a href="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_38.png" class="image"><img alt="" src="/images/wiki/landsat_qgis_scp/Landsat_qgis_scp_38.png" decoding="async" width="731" height="488" class="thumbimage"></a>  <div class="thumbcaption">Сравнение исходного и классифицированного снимка</div></div></div>

## <a id=".D0.92.D1.8B.D0.B2.D0.BE.D0.B4.D1.8B"></a><a id="Выводы"></a>Выводы

Semi-Automatic Classification Plugin для QGIS успешно справился с поставленной задачей классификации космического снимка Landsat с целью выявления усыханий леса. Поэтому ее можно использовать в качестве свободной альтернативы платному специализированному ПО. Кроме того, одним из плюсов плагина является его тесная интерграция с QGIS, что облегчает визуализацию и анализ результатов классификации.

## <a id=".D0.9B.D0.B8.D1.82.D0.B5.D1.80.D0.B0.D1.82.D1.83.D1.80.D0.B0"></a><a id="Литература"></a>Литература

1.<http://semiautomaticclassificationmanual-v4.readthedocs.org/en/latest/Tutorials.html>

2.Крылов А. М., Соболев А. А., Владимирова Н. А. Выявление очагов короеда-типографа в Московской области с использованием снимков Landsat //Вестник Московского государственного университета леса - Лесной вестник. – 2011. – №. 4. – С. 54-60

3.Крылов А.М., Владимирова Н.А., Малахова Е.Г. Использование свободных ГИС в системе дистанционного лесопатологического мониторинга // Вестник Московского государственного университета леса - Лесной Вестник, №1 2012. С. 148-152

4.Крылов А.М., Владимирова Н.А. Дистанционный мониторинг состояния лесов по данным космической съемки // "ГЕОМАТИКА" №3(12), 2011 г. с. 53-57
