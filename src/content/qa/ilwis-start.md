---
title: 'Знакомство с открытой ГИС ILWIS'
ann: 'Описание открытой ГИС ILWIS.'
created: 2015-02-01
authors:
  - name: 'grozhentsov'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=12369'
forumThread: 16944
---

[ILWIS (Integrated Land and Water Information System)](http://52north.org/communities/ilwis/about) - это открытый программный продукт для работы с векторными и растровыми данными. На протяжении нескольких лет он широко используется при исследованиях Географическим и Почвоведческим факультетами МГУ им.М.В.Ломоносова.

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Введение](#Введение)
- [2 Установка](#Установка)
- [3 Первые шаги](#Первые_шаги)
  - [3.1 Импорт данных](#Импорт_данных)
  - [3.2 Просмотр данных](#Просмотр_данных)
- [4 Решение отдельных задач](#Решение_отдельных_задач)
  - [4.1 Расчет индексов](#Расчет_индексов)
  - [4.2 Квантование](#Квантование)
  - [4.3 Обрезка](#Обрезка)
  - [4.4 Пересчет значений растра](#Пересчет_значений_растра)
  - [4.5 Склеивание](#Склеивание)
  - [4.6 Проецирование растра](#Проецирование_растра)
  - [4.7 Контролируемая классификация](#Контролируемая_классификация)
  - [4.8 Фильтрация](#Фильтрация)
  - [4.9 Кластеризация](#Кластеризация)
  - [4.10 Оверлей](#Оверлей)
  - [4.11 Векторизация](#Векторизация)
  - [4.12 Экспорт данных](#Экспорт_данных)
  - [4.13 Работа с DEM](#Работа_с_DEM)
- [5 Выводы](#Выводы)
- [6 Благодарности](#Благодарности)

## <a id=".D0.92.D0.B2.D0.B5.D0.B4.D0.B5.D0.BD.D0.B8.D0.B5"></a><a id="Введение"></a>Введение

ILWIS - это геоинформационная система, предназначенная для векторной и растровой обработки материалов ДЗЗ. Программный продукт поддерживает все основные функции, которые входят в современные системы обработки дистанционной информации, и обеспечивает выполнение следующих и многих других процедур:

- геометрическая коррекция
- повышение визуального качества изображений
- извлечение информации
- многозональная классификация
- редактирование и дополнение результатов обработки снимков картографическими элементами

Для успешного анализа снимков предназначены процедуры повышения визуального качества изображений. Два самых распространенных метода – это синтез цветного изображения из трех зональных и контрастирование изображения путем растяжения гистограммы.

Методы извлечения информации из снимков представляют собой сочетание визуального анализа и автоматического выявления признаков, в частности, выполнение математических операций, имеющих целью получение как геометрических, так и яркостных количественных характеристик.

В системе ILWIS возможно применение различных методов работы со значениями яркостей в разных зонах спектра: метод главных компонент, факторный анализ, вычисление коэффициентов, в частности, нормализованного вегетационного индекса NDVI.

В системе ILWIS, как и в любой системе обработки изображений, предусмотрено выполнение обоих видов классификации: контролируемой на основе статистики признаков в обучающей выборке с использованием максимум восьми зональных снимков и кластеризация на основе спектральных признаков – максимум четыре канала.

Проведение контролируемой классификации возможно по трем наиболее распространенным методам – минимального расстояния, параллелепипеда и максимального правдоподобия. Считается, что последний дает наилучшие результаты, так как используется вероятностный подход к решению задачи классификации.

Функциональных возможностей ПО ILWIS достаточно, чтобы полноценно работать с векторными данными и производить оформление карт для вывода. Программный пакет поддерживает импорт наиболее распространенных векторных и растровых форматов, подключение баз данных и WMS-сервисов. В дополнение, программа поддерживает работу библиотеки GDAL, что позволяет ей работать с более широким списком форматов данных.

## <a id=".D0.A3.D1.81.D1.82.D0.B0.D0.BD.D0.BE.D0.B2.D0.BA.D0.B0"></a><a id="Установка"></a>Установка

Установочные файлы можно получить с сайта [ILWIS 3.8 Download](http://52north.org/downloads/ilwis/ilwis-3-08-02/n52-ilwis-v3-08-02) Обзор интерфейса и рабочих возможностей составлен под актуальную версию программы 3.8.2. На том же сайте Вы можете найти подробную [документацию по ILWIS](http://52north.org/communities/ilwis/ilwis-userguide) на разных языках. После успешной установки желательно скачать файл [Файл:Ilwis DATUM DEF.zip](/images/wiki/ilwis-start/Ilwis_DATUM_DEF.zip "Файл:Ilwis DATUM DEF.zip"), распаковать и поместить в директорию C:\\Program Files\\n52\\ILWIS38\\Resources\\Def. В противном случае, программа может работать нестабильно.

## <a id=".D0.9F.D0.B5.D1.80.D0.B2.D1.8B.D0.B5_.D1.88.D0.B0.D0.B3.D0.B8"></a><a id="Первые_шаги"></a>Первые шаги

В целом, после установки и первого запуска интерфейс приложения будет выглядеть примерно так:

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/ilwis-start/Ilwis_interface.JPG" class="image"><img alt="" src="/images/wiki/ilwis-start/Ilwis_interface.JPG" decoding="async" width="700" height="453" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/ilwis-start/Ilwis_interface.JPG" class="internal" title="Увеличить"></a></div>Интерфейс</div></div></div>

Сверху открывается стандартный тулбар и строка состояния, слева открывается дерево операций - список стандартных операций с данными (список можно расширять, создавая свои скриптовые операции). По центру открывается список имеющихся файлов в папке ILWIS. Следует отметить, что файловая система ILWIS требует импорта данных, иначе операции просмотра и редактирования данных не будут поддерживаться.

### <a id="Импорт_данных"></a>Импорт данных

В нашем обзоре, мы будем пользоваться данными Landsat. Стандартная сборка файлов после распаковки архива одного снимка выглядит так:

[![Данные Ландсат 7](/images/wiki/ilwis-start/Ilwis_landsat_data.JPG)](/images/wiki/ilwis-start/Ilwis_landsat_data.JPG "Данные Ландсат 7")

Эти файлы нужно импортировать во внутренний формат данных ILWIS. Для этого нажимаем в стандартной строке: File/Import и откроется окно импорта данных, в котором задаем путь к tiff-файлам сборки Landsat и имя файла на выходе

[![Окно импорта](/images/wiki/ilwis-start/Ilwis_import_data.JPG)](/images/wiki/ilwis-start/Ilwis_import_data.JPG "Окно импорта")

После нажатия ОК, программа выполнит перевод файла во внутренний формат ILWIS и на экране появится изображение импортированного файла в черно-белом цвете. Так же, вместе с файлом изображения, в каталоге появляются файлы привязки, датума и диаграмма распределения яркостей.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/ilwis-start/Ilwis_first_image.JPG" class="image"><img alt="" src="/images/wiki/ilwis-start/Ilwis_first_image.JPG" decoding="async" width="700" height="441" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/ilwis-start/Ilwis_first_image.JPG" class="internal" title="Увеличить"></a></div>Импортированный снимок (одна съемочная зона Ландсат)</div></div></div>

С целью упрощения/ускорения импорта остальных файлов, скопируем команду импорта (Import tiff....) из строки состояния и найдем в дереве операцию Create - New Script. Для файла каждой съемочной зоны вставляем данный скрипт и переименовываем входные и выходные данные.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/ilwis-start/Ilwis_import_script.JPG" class="image"><img alt="" src="/images/wiki/ilwis-start/Ilwis_import_script.JPG" decoding="async" width="700" height="428" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/ilwis-start/Ilwis_import_script.JPG" class="internal" title="Увеличить"></a></div>Импорт снимков</div></div></div>

После запуска скрипта проимпортируются все необходимые файлы, и их можно будет объединить в единый Map List (операция Create - New Map List), для того чтобы иметь возможность быстро осуществлять композицию каналов.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/ilwis-start/Ilwis_map_list.JPG" class="image"><img alt="" src="/images/wiki/ilwis-start/Ilwis_map_list.JPG" decoding="async" width="700" height="417" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/ilwis-start/Ilwis_map_list.JPG" class="internal" title="Увеличить"></a></div>Map List</div></div></div>

Аналогичным образом, в программу можно импортировать различные форматы растровых, векторных и DEM-данных.

### <a id="Просмотр_данных"></a>Просмотр данных

Для того, чтобы открыть изображение с определенным набором каналов, нужно дважды щелкнуть на созданный вами Map List. Откроется окно просмотра карты. В таблице содержания этого окна нужно найти вкладку Display tools - Color Composite и выбрать её. Далее очень просто выбрать те каналы, синтез которых вам необходим.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/ilwis-start/Ilwis_color_composite.JPG" class="image"><img alt="" src="/images/wiki/ilwis-start/Ilwis_color_composite.JPG" decoding="async" width="700" height="496" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/ilwis-start/Ilwis_color_composite.JPG" class="internal" title="Увеличить"></a></div>Каналы для композиции растра</div></div></div>

В окно карты можно добавлять другие типы данных, которые будут отображаться в заданном пользователем порядке, а также можно выбирать разные способы отображения данных.

## <a id=".D0.A0.D0.B5.D1.88.D0.B5.D0.BD.D0.B8.D0.B5_.D0.BE.D1.82.D0.B4.D0.B5.D0.BB.D1.8C.D0.BD.D1.8B.D1.85_.D0.B7.D0.B0.D0.B4.D0.B0.D1.87"></a><a id="Решение_отдельных_задач"></a>Решение отдельных задач

В статье мы будем проводить обзор возможностей ILWIS при решении некоторых задач, встречающихся в деятельности любого специалиста по обработке данных дистанционного зондироания.

### <a id="Расчет_индексов"></a>Расчет индексов

NDVI. Расчет нормализованного вегетационного индекса вызывается из бокового дерева инструментов Script - NDVI. В программе отсутствует возможность так же быстро вызвать инструменты для расчета более широкого спектра индексов. Объясняется это, по-видимому, легкостью написания собственных скриптов. С помощью индекса NDVI мы можем заведомо точно отделить водную поверхность от любой другой. Для этого нам потребуются 4 и 3 съемочные зоны Landsat. NDVI на суше уверенно стремится к 1, а на воде к -1. Произведя расчет нормализованного вегетационного индекса, в дальнейшем мы можем создать маску для объектов суши при помощи квантования значений растра. Читайте об этом чуть ниже.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/ilwis-start/Ilwis_NDVI.JPG" class="image"><img alt="" src="/images/wiki/ilwis-start/Ilwis_NDVI.JPG" decoding="async" width="700" height="456" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/ilwis-start/Ilwis_NDVI.JPG" class="internal" title="Увеличить"></a></div>NDVI</div></div></div>

### <a id="Квантование"></a>Квантование

Квантование - это процесс представления непрерывного изображения в виде дискретных ступеней яркости (значений). Каждой ступени яркости можно придать свой цвет в зависимости от наших потребностей. Выберем команду Image Processing - Slicing, возьмем в качестве входных данных наш NDVI и создадим новый домен отображения и квантования изображения.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/ilwis-start/ILWIS_Slicing_start.JPG" class="image"><img alt="" src="/images/wiki/ilwis-start/ILWIS_Slicing_start.JPG" decoding="async" width="700" height="539" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/ilwis-start/ILWIS_Slicing_start.JPG" class="internal" title="Увеличить"></a></div>Новое квантование</div></div></div>

Теперь остается добавить пороговые значения в домен и названия классов.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/ilwis-start/ILWIS_Slicing_mean.JPG" class="image"><img alt="" src="/images/wiki/ilwis-start/ILWIS_Slicing_mean.JPG" decoding="async" width="700" height="575" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/ilwis-start/ILWIS_Slicing_mean.JPG" class="internal" title="Увеличить"></a></div>Редактирование домена</div></div></div>

В итоге, у нас получилось такое изображение. Зеленый - суша и растительность. Синий - воды.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/ilwis-start/ILWIS_Slicing_end.JPG" class="image"><img alt="" src="/images/wiki/ilwis-start/ILWIS_Slicing_end.JPG" decoding="async" width="700" height="483" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/ilwis-start/ILWIS_Slicing_end.JPG" class="internal" title="Увеличить"></a></div>Конец квантованию</div></div></div>

### <a id="Обрезка"></a>Обрезка

Всем понятна необходимость обрезки растров. Запускаем команду Spatial Reference Operations - Raster - SubMap of Raster Map. На выбор представлены 3 способа выбора границ обрезки: линии и колонны, углы (тоже линии и колонны) и координаты.

<div class="thumb tnone"><div class="thumbinner" style="width:689px;"><a href="/images/wiki/ilwis-start/ILWIS_Submap.JPG" class="image"><img alt="" src="/images/wiki/ilwis-start/ILWIS_Submap.JPG" decoding="async" width="687" height="627" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/ilwis-start/ILWIS_Submap.JPG" class="internal" title="Увеличить"></a></div>Обрезка</div></div></div>

Задаем нужные параметры, щелкаем Show и получаем нужный результат.

### <a id="Пересчет_значений_растра"></a>Пересчет значений растра

В ряде случаев (к примеру, для склейки растровых изображений в одно) необходим пересчет значений растра между доменами. В нашем случае, имеется исходный домен Slicing, в котором значение 1 отвечает за водную поверхность, и имеется необходимость получить значение яркости 255 для растительности и суши в домене изображения IMAGE. Первым делом, нужно поменять изображению домен. Идем в свойства изображения и ломаем связи командой Break Dependency Link.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/ilwis-start/ILWIS_break_dep.JPG" class="image"><img alt="" src="/images/wiki/ilwis-start/ILWIS_break_dep.JPG" decoding="async" width="700" height="645" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/ilwis-start/ILWIS_break_dep.JPG" class="internal" title="Увеличить"></a></div>Ломаем связи</div></div></div>

Далее присваиваем изображению нужный домен. В нашем случае - домен IMAGE.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/ilwis-start/ILWIS_domain_image.JPG" class="image"><img alt="" src="/images/wiki/ilwis-start/ILWIS_domain_image.JPG" decoding="async" width="700" height="668" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/ilwis-start/ILWIS_domain_image.JPG" class="internal" title="Увеличить"></a></div>Меняем домен</div></div></div>

Начинаем пересчет. Для этого открываем команду Raster Operations - Map Calculation и вводим следующие параметры:

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/ilwis-start/ILWIS_map_calculation1.JPG" class="image"><img alt="" src="/images/wiki/ilwis-start/ILWIS_map_calculation1.JPG" decoding="async" width="700" height="502" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/ilwis-start/ILWIS_map_calculation1.JPG" class="internal" title="Увеличить"></a></div>Выражение для пересчета</div></div></div>

Нетрудно догадаться, что водная поверхность будет иметь значение 0. Итог:

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/ilwis-start/ILWIS_map_calculation2.JPG" class="image"><img alt="" src="/images/wiki/ilwis-start/ILWIS_map_calculation2.JPG" decoding="async" width="700" height="474" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/ilwis-start/ILWIS_map_calculation2.JPG" class="internal" title="Увеличить"></a></div>Мэп калькулейтен</div></div></div>

### <a id="Склеивание"></a>Склеивание

Склеивание растров в ILWIS приводит к суммированию значений яркости пикселов, что позволяет пользоваться этой процедурой для маскировки малозначащих и мешающих при дешифрировании объектов. Находим команду Raster Operations - Glue Raster Maps и вводим нужные параметры:

[![Glue Params](/images/wiki/ilwis-start/ILWIS_GLUE.JPG)](/images/wiki/ilwis-start/ILWIS_GLUE.JPG "Glue Params")

В итоговой карте получаем замаскированное изображение растительности и земель.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/ilwis-start/ILWIS_GLUE_END.JPG" class="image"><img alt="" src="/images/wiki/ilwis-start/ILWIS_GLUE_END.JPG" decoding="async" width="700" height="572" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/ilwis-start/ILWIS_GLUE_END.JPG" class="internal" title="Увеличить"></a></div>Glue End</div></div></div>

### <a id="Проецирование_растра"></a>Проецирование растра

При различных операциях оверлея или склеивания снимков нам необходимо иметь одну и ту же привязку обрабатываемых снимков (по умолчанию, для каждого пространственно-скоординированного изображения в системе создается свой файл привязки). Для этого, запускаем команду Spatial Reference Operations - Raster - Resample из дерева операций.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/ilwis-start/ILWIS_resample.JPG" class="image"><img alt="" src="/images/wiki/ilwis-start/ILWIS_resample.JPG" decoding="async" width="700" height="503" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/ilwis-start/ILWIS_resample.JPG" class="internal" title="Увеличить"></a></div>Проецирование</div></div></div>

Задаем необходимые параметры и после выполнения процедуры получаем новое изображение с нужной координатной привязкой. К слову сказать, постоянное изменение координатных привязок для снимков является одним из самых больших неудобств системы ILWIS.

### <a id="Контролируемая_классификация"></a>Контролируемая классификация

Процесс контролируемой классификации (классификации с обучением) начинается с создания обучающей выборки (Sample Set). Для этого в дереве операций нужно найти команду Create - New Sample Set. В окне параметров необходимо задать Maplist, который будет классифицирован, создать новый или выбрать существующий домен, ввести имя новой обучающей выборки.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/ilwis-start/ILWIS_newSS.JPG" class="image"><img alt="" src="/images/wiki/ilwis-start/ILWIS_newSS.JPG" decoding="async" width="700" height="616" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/ilwis-start/ILWIS_newSS.JPG" class="internal" title="Увеличить"></a></div>Новая обучающая выборка</div></div></div>

Далее мы производим набор пикселей, соответствующих нужным нам классам объектов на результирующей карте. В моем случае это были классы чистой и замутненной воды. Дополнительно можно вывести график распределения яркости созданных выборок по всем съемочным зонам и статистику по каждому классу выбранных пикселей. Завершить процесс обучения можно командой Exit.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/ilwis-start/ILWIS_newSS_study.JPG" class="image"><img alt="" src="/images/wiki/ilwis-start/ILWIS_newSS_study.JPG" decoding="async" width="700" height="463" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/ilwis-start/ILWIS_newSS_study.JPG" class="internal" title="Увеличить"></a></div>Обучение</div></div></div>

После процесса обучения следует непосредственно классификация. В дереве операций нужно найти команду Image Processing - Classify. Выбираем созданный нами Sample Set, способ классификации (Nearest Neighbour, Maximum Likehood, Mahalanobis Distance и другие) и имеем необходимый результат. В моем случае, он выглядел примерно так (градация мутности воды от темного к более светлому):

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/ilwis-start/ILWIS_newSS_class.JPG" class="image"><img alt="" src="/images/wiki/ilwis-start/ILWIS_newSS_class.JPG" decoding="async" width="700" height="514" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/ilwis-start/ILWIS_newSS_class.JPG" class="internal" title="Увеличить"></a></div>Результат классификации</div></div></div>

### <a id="Фильтрация"></a>Фильтрация

Зачастую, для обеспечения комфортного визуального восприятия карты, либо облегчения процессов автоматизированного создания карт используются алгоритмы генерализации. После проведения автоматизированной классификации изображений может получиться пестрая картина в виде частого распределения нужных объектов размером в 1-2 пикселя. См. рис.

[![Результат классификации до фильтрации](/images/wiki/ilwis-start/ILWIS_nofilter.JPG)](/images/wiki/ilwis-start/ILWIS_nofilter.JPG "Результат классификации до фильтрации")

Для агрегации показателя или явления можно использовать различные фильтры. Для этого нужно запустить команду Image Processing - Filter и выбрать нужный способ фильтрации.

[![Тип фильтра](/images/wiki/ilwis-start/ILWIS_selectfilter.JPG)](/images/wiki/ilwis-start/ILWIS_selectfilter.JPG "Тип фильтра")

Процесс фильтрации можно повторять до достижения нужного результата. Первая итерация

[![Фильтр 1](/images/wiki/ilwis-start/ILWIS_filter_1.JPG)](/images/wiki/ilwis-start/ILWIS_filter_1.JPG "Фильтр 1")

Вторая итерация

[![Фильтр 2](/images/wiki/ilwis-start/ILWIS_filter_2.JPG)](/images/wiki/ilwis-start/ILWIS_filter_2.JPG "Фильтр 2")

### <a id="Кластеризация"></a>Кластеризация

Кластеризация - способ классификации растрового изображения на основе автоматического выделения спектральных образов программным обеспечением. Определение классов объектов на выходе после операции ложится на картографа и дешифровщика. Кластеризация доступна максимум по 4 съемочным зонам, количество классов (кластеров) не ограничено. Запуск операции производится с помощью команды Image Processing - Cluster.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/ilwis-start/Cluster_4zones.JPG" class="image"><img alt="" src="/images/wiki/ilwis-start/Cluster_4zones.JPG" decoding="async" width="700" height="545" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/ilwis-start/Cluster_4zones.JPG" class="internal" title="Увеличить"></a></div>Параметры кластеризации</div></div></div>

После проведения данной процедуры обработки изображения необходимо определить каждый класс (кластер) объектов по отношению к объектам местности. При корректном соотношении получается результат хорошего качества. Пример кластеризации водных объектов для определения мутности по одному снимку Ландсат 1-4 съемочные зоны:

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/ilwis-start/ILWIS_cluster_first.JPG" class="image"><img alt="" src="/images/wiki/ilwis-start/ILWIS_cluster_first.JPG" decoding="async" width="700" height="525" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/ilwis-start/ILWIS_cluster_first.JPG" class="internal" title="Увеличить"></a></div>Кластеризация одного снимка</div></div></div>

Интерес к кластеризации дополнительно вызван тем, что в качестве входных изображений можно использовать снимки на разные даты, месяцы, годы. В этом случае, мы видим показатели динамики явления.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/ilwis-start/ILWIS_cluster_3dates.JPG" class="image"><img alt="" src="/images/wiki/ilwis-start/ILWIS_cluster_3dates.JPG" decoding="async" width="700" height="537" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/ilwis-start/ILWIS_cluster_3dates.JPG" class="internal" title="Увеличить"></a></div>Кластеризация за 3 разные даты</div></div></div>

### <a id="Оверлей"></a>Оверлей

С целью сопоставления результатов классификаций и разных типов обработки изображений, а также расчета статистики и визуализации, применяются различные операции оверлея. К примеру, в среде ILWIS присутствует операция Пересечение (Raster Operations - Cross).

[![Оверлей](/images/wiki/ilwis-start/ILWIS_cross2.JPG)](/images/wiki/ilwis-start/ILWIS_cross2.JPG "Оверлей")

Значения одного изображения накладываются на значения другого. Таким образом, можно получить статистику и визуализацию распространения явлений во времени и пространстве.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/ilwis-start/ILWIS_cross1.JPG" class="image"><img alt="" src="/images/wiki/ilwis-start/ILWIS_cross1.JPG" decoding="async" width="700" height="530" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/ilwis-start/ILWIS_cross1.JPG" class="internal" title="Увеличить"></a></div>Оверлей - визуализация</div></div></div>

### <a id="Векторизация"></a>Векторизация

Полученные данные исследований или классификаций достаточно легко перевести в векторный вид. В нашем случае используется команда Vectorize - Raster to polygon.

[![Параметры векторизации](/images/wiki/ilwis-start/ILWIS_vector1.JPG)](/images/wiki/ilwis-start/ILWIS_vector1.JPG "Параметры векторизации")

Картинка в векторном виде записывается во внутреннем формате ПО ILWIS, при этом обладая всеми атрибутами векторных данных: семантической и пространственной составляющими.

[![Результат векторизации](/images/wiki/ilwis-start/ILWIS_vector2.JPG)](/images/wiki/ilwis-start/ILWIS_vector2.JPG "Результат векторизации")

### <a id="Экспорт_данных"></a>Экспорт данных

Экспорт векторных и растровых данных так же прост, как и их импорт. Достаточно выбрать меню Экспорта данных и нужный формат данных. В нашем случае это был ESRI Shape.

[![Экспорт в шейп](/images/wiki/ilwis-start/ILWIS_export_esri.JPG)](/images/wiki/ilwis-start/ILWIS_export_esri.JPG "Экспорт в шейп")

Теперь можно оформлять карту полученную по итогам наших исследований в различном ПО.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/ilwis-start/ILWIS_export_arc.JPG" class="image"><img alt="" src="/images/wiki/ilwis-start/ILWIS_export_arc.JPG" decoding="async" width="700" height="481" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/ilwis-start/ILWIS_export_arc.JPG" class="internal" title="Увеличить"></a></div>Течения с подложкой OSM</div></div></div>

### <a id="Работа_с_DEM"></a>Работа с DEM

ГИС ILWIS поддерживает также работу с цифровыми моделями рельефа. Имеются различные возможности визуализации и создания производных моделей. DEM + Hillshade

[![Светотеневая отмывка рельефа Aster GDEM](/images/wiki/ilwis-start/ILWIS_dem1.JPG)](/images/wiki/ilwis-start/ILWIS_dem1.JPG "Светотеневая отмывка рельефа Aster GDEM")

Построение производной поверхности (направление склона)

[![Производная поверхность](/images/wiki/ilwis-start/ILWIS_dem2.JPG)](/images/wiki/ilwis-start/ILWIS_dem2.JPG "Производная поверхность")

## <a id=".D0.92.D1.8B.D0.B2.D0.BE.D0.B4.D1.8B"></a><a id="Выводы"></a>Выводы

При всем множестве нюансов работы, ILWIS остается одним из самых перспективных бесплатных векторно-растровых ГИС с открытым исходным кодом. Команда его разработчиков не стоит на месте, разрабатывая новые версии программы, дополняя читаемые форматы данных и инструменты их обработки. Последними веяниями разработки стала компиляция продукта с библиотекой GDAL, что повысило интероперабельность системы.

## <a id=".D0.91.D0.BB.D0.B0.D0.B3.D0.BE.D0.B4.D0.B0.D1.80.D0.BD.D0.BE.D1.81.D1.82.D0.B8"></a><a id="Благодарности"></a>Благодарности

Благодарим всех первопроходцев ГИС ILWIS, разработчиков и преданных пользователей. Особо благодарим Лабораторию Аэрокосмиеских методов МГУ им. М.В. Ломоносова, в частности, учителей - И.А.Лабутину и Е.А.Балдину.

Спасибо за внимание!
