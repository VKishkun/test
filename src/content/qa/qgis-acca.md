---
title: 'Автоматическая оценка облачности по методике ACCA в QGIS'
ann: 'Описание расширения QGIS позволяющего использовать алгоритм автоматической оценки облачности'
created: 2012-07-01
authors:
  - name: 'Сергей Бастраков'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=11817'
forumThread: 11104
---

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Получение и установка](#Получение_и_установка)
- [2 Интерфейс плагина](#Интерфейс_плагина)
- [3 Внутреннее устройство плагина](#Внутреннее_устройство_плагина)
  - [3.1 Архитектура плагина](#Архитектура_плагина)
  - [3.2 Реализация](#Реализация)
    - [3.2.1 Алгоритм преобразования данных LANDSAT](#Алгоритм_преобразования_данных_LANDSAT)
    - [3.2.2 Алгоритм ACCA](#Алгоритм_ACCA)
- [4 Ссылки](#Ссылки)

## <a id=".D0.9F.D0.BE.D0.BB.D1.83.D1.87.D0.B5.D0.BD.D0.B8.D0.B5_.D0.B8_.D1.83.D1.81.D1.82.D0.B0.D0.BD.D0.BE.D0.B2.D0.BA.D0.B0"></a><a id="Получение_и_установка"></a>Получение и установка

Расширение доступно из [официального репозитория](http://plugins.qgis.org/plugins/plugins.xml).

Исходный код можно взять на GitHub: <https://github.com/sergey-bastrakov/Acca_Plugin>

Установка модулей подробно описана в статье [Установка модулей расширения в QGIS](/qa/qgis-install-plugin/).

## <a id=".D0.98.D0.BD.D1.82.D0.B5.D1.80.D1.84.D0.B5.D0.B9.D1.81_.D0.BF.D0.BB.D0.B0.D0.B3.D0.B8.D0.BD.D0.B0"></a><a id="Интерфейс_плагина"></a>Интерфейс плагина

Весь интерфейс представляет собой две формы, первая позволяет указать параметры алгоритма, вторая выводит прогресс выполнения.

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/qgis-acca/Acca_plugin_main_form.png" class="image"><img alt="" src="/images/wiki/qgis-acca/Acca_plugin_main_form.png" decoding="async" width="500" height="199" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis-acca/Acca_plugin_main_form.png" class="internal" title="Увеличить"></a></div>Рис. 1. Главная форма</div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/qgis-acca/Acca_plugin_progress_form.png" class="image"><img alt="" src="/images/wiki/qgis-acca/Acca_plugin_progress_form.png" decoding="async" width="500" height="120" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis-acca/Acca_plugin_progress_form.png" class="internal" title="Увеличить"></a></div>Рис. 2. Прогресс выполнения</div></div></div>

После установки плагина в Quantum GIS, в меню появится пункт, вызывающий главное окно модуля. В появившемся главном окне необходимо указать два обязательных параметра:

- Путь до метафайла данных LANDSAT
- Путь до места, где будет сохранятся маска

Остальные параметры можно оставить по-умолчанию:

- Выполнять ли поиск облаков
- Использовать ли данные гистограммы по тепловому слою
- Выполнять ли один шаг
- Путь до преобразованных данных (По-умолчанию берется путь до папки с временными файлами вашей ОС)

После запуска алгоритма будет выведен прогресс выполнения, после чего программа завершается.

## <a id=".D0.92.D0.BD.D1.83.D1.82.D1.80.D0.B5.D0.BD.D0.BD.D0.B5.D0.B5_.D1.83.D1.81.D1.82.D1.80.D0.BE.D0.B9.D1.81.D1.82.D0.B2.D0.BE_.D0.BF.D0.BB.D0.B0.D0.B3.D0.B8.D0.BD.D0.B0"></a><a id="Внутреннее_устройство_плагина"></a>Внутреннее устройство плагина

### <a id="Архитектура_плагина"></a>Архитектура плагина

Функционально плагин можно разбить на несколько частей:

- TOAR – (англ. top-of-atmosphere radiance or reflectance and temperature) часть, которая вычисляет спектральную отражательную способность.
- ACCA – (англ. automatic cloud cover assessment) часть, которая содержит непосредственно алгоритм поиска облаков и построения маски облачности.
- Модуль для Quantum GIS – часть, которая обеспечит взаимодействие ГИС с алгоритмом ACCA
- Прочее – к этой части можно отнести различные модули, которые не попадают в вышеперечисленные категории. Например, файлы, которые содержат графический интерфейс, файлы содержащие описание модуля и так далее.

Блок-схема модуля:

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/qgis-acca/Acca_plugin_scheme.png" class="image"><img alt="" src="/images/wiki/qgis-acca/Acca_plugin_scheme.png" decoding="async" width="500" height="637" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis-acca/Acca_plugin_scheme.png" class="internal" title="Увеличить"></a></div>Рис 3. Блок-схема модуля</div></div></div>

### <a id="Реализация"></a>Реализация

#### <a id="Алгоритм_преобразования_данных_LANDSAT"></a>Алгоритм преобразования данных LANDSAT

Для решения задачи преобразования данных LANDSAT был написан класс CToar, который включает в себя все необходимое для работы над снимком.

Снимок открывается с помощью библиотеки Gdal, она же предоставляет интерфейс для работы со слоями. Снимок в программе представляет собой набор двумерных массивов чисел – от 0 до 255 для каждого слоя. Каждый канал обрабатывается отдельно. С целью ускорения обработки канал разбивается на блоки 2000 на 2000 точек. Блоки обрабатываются сверху вниз слева направо.

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/qgis-acca/Acca_plugin_image_processing.png" class="image"><img alt="" src="/images/wiki/qgis-acca/Acca_plugin_image_processing.png" decoding="async" width="500" height="452" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis-acca/Acca_plugin_image_processing.png" class="internal" title="Увеличить"></a></div>Рис. 4. Схема обработки снимка</div></div></div>

Каждый блок обрабатывается целиком, библиотека NumPy позволяет выполнять поэлементные операции над массивами.

В зависимости от обрабатываемого слоя к снимку применяется свой набор операций. Сначала для каждого слоя рассчитывается плотность потока у датчика по формуле (1), далее для 2-5 каналов считается спектральная отражательная способность (2), а для теплового слоя температура (3).

Результат сохраняется в формате входных данных, кроме типа значений, у выходных данных тип float32.

UML диаграмма класса CToar:

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/qgis-acca/Acca_plugin_toar_uml.png" class="image"><img alt="" src="/images/wiki/qgis-acca/Acca_plugin_toar_uml.png" decoding="async" width="500" height="151" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis-acca/Acca_plugin_toar_uml.png" class="internal" title="Увеличить"></a></div>Рис. 5. UML диаграмма класса CToar</div></div></div>

Обработка снимка происходит в функции processing, которая выполняется в своем потоке. Непосредственно вычисления производятся в функции toar.

Кроме обработки данных LANDSAT, необходимо произвести разбор метаданных и сохранить нужные для дальнейшей работы с алгоритмом ACCA. Разбор данных осуществляет функция parsing, а сохраняет нужные – save_metadata.

Процесс обработки снимков достаточно длительный, поэтому предусмотрен отладочный вывод, который становится активным при debuglevel=1. Так же в процессе обработки экземпляр класса CToar испускает сигнал progress, который может передавать информацию о прогрессе выполнения.

#### <a id="Алгоритм_ACCA"></a>Алгоритм ACCA

Алгоритм содержится в классе CAcca. В состав класса входит весь необходимый для решения задачи функционал.

Обработка снимка происходит так же, как и в классе CToar. Снимок разбивается на блоки 2000 на 2000 точек. Но все каналы обрабатываются вместе. Так как в фильтрах проверяются значения из различных каналов.

При реализации класса CAcca основной проблемой являлась проверка каждой точки, проходит она фильтр или нет. Поточечная обработка заняла бы слишком много времени. Поэтому было принято решение использовать маски - двумерный массив булевых элементов. Для каждого фильтра строилась такая маска. Если значения элемента в маске True, то соответствующая точка снимка фильтр проходит. После каждого фильтра маска умножается на маску с предыдущего шага. В результате те точки, которые прошли все фильтры, будут иметь True в соответствующей точке маски. Классификация точек производится при помощи функции NumPy – putmask. Эта функция заменяет значения точек в маске облачности, соответствующих значениям True в маске фильтра, на заданное значение.

В процессе обработки снимка на первом шаге ведется статистика различных классов точек. На её основе делается вывод, что нужно сделать на втором шаге. Например, строится гистограмма для точек температурного слоя. Из неё берутся пороговые температуры для второго шага.

Процесс вычисления получился ресурсоемким, для запуска алгоритма требуется минимум 1ГБ оперативной памяти и порядка 1,5ГБ на жестком диске. От процессора зависит только скорость расчетов. На 4-х ядерном процессоре AMD A6 – 1,5 ГГц время выполнения составляет порядка 10 минут.

UML-диаграмма класса CAcca:

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/qgis-acca/Acca_plugin_acca_uml.png" class="image"><img alt="" src="/images/wiki/qgis-acca/Acca_plugin_acca_uml.png" decoding="async" width="500" height="191" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis-acca/Acca_plugin_acca_uml.png" class="internal" title="Увеличить"></a></div>Рис. 6. UML диаграмма класса CAcca</div></div></div>

Точно так же как и в классе CToar функция processing, которая производит обработку снимка, выполняется в отдельном потоке. Здесь так же происходит вывод прогресса, если debuglevel=1 и точно так же испускается сигнал progress.

Результат работы алгоритма:

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/qgis-acca/Acca_plugin_source.jpg" class="image"><img alt="" src="/images/wiki/qgis-acca/Acca_plugin_source.jpg" decoding="async" width="500" height="458" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis-acca/Acca_plugin_source.jpg" class="internal" title="Увеличить"></a></div>Рис. 7. Снимок</div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/qgis-acca/Acca_plugin_mask.png" class="image"><img alt="" src="/images/wiki/qgis-acca/Acca_plugin_mask.png" decoding="async" width="500" height="458" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis-acca/Acca_plugin_mask.png" class="internal" title="Увеличить"></a></div>Рис. 8. Итоговая маска, отредактированная для лучшего отображения</div></div></div>

## <a id=".D0.A1.D1.81.D1.8B.D0.BB.D0.BA.D0.B8"></a><a id="Ссылки"></a>Ссылки

1. [Описание алгоритма ACCA](/qa/acca/ "Алгоритм автоматической оценки облачности ACCA")
