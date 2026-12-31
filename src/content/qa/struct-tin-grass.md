---
title: 'Создание TIN со структурными линиями в ГИС GRASS'
ann: 'В статье описан вариант построения TIN со структурными линиями в ГИС GRASS.'
created: 2012-04-29
authors:
  - name: 'Александр Мурый'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=8430'
forumThread: 10480
---

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Введение](#Введение)
- [2 TIN в GRASS](#TIN_в_GRASS)
- [3 Модуль GRASS **v.triangle**](#Модуль_GRASS_v.triangle)
  - [3.1 Программа \<Triangle\>](<#Программа_\<Triangle\>>)
  - [3.2 Описание работы модуля](#Описание_работы_модуля)
  - [3.3 Примеры](#Примеры)
- [4 Визуализация и обработка TIN](#Визуализация_и_обработка_TIN)
  - [4.1 Вывод на экран](#Вывод_на_экран)
  - [4.2 3D-визуализация](#3D-визуализация)
  - [4.3 Обработка](#Обработка)
- [5 TODO](#TODO)

## <a id="Введение"></a>Введение

Триангуляционные нерегулярные сети (англ. "[TIN](http://en.mimi.hu/gis/triangulated_irregular_network.html)") часто используются в современных ГИС (и не только ГИС) для создания цифровых моделей рельефа. Такие модели имеют известные преимущества перед растровыми (например, способность совмещать в себе данные разного пространственного разрешения). Наиболее распространённый способ построения TIN — триангуляция Делоне. Для более точного моделирования поверхностей применяется метод построения TIN со "структурными линиями" (англ. [breakline](http://en.mimi.hu/gis/breakline.html)), которые могут представлять собой, например, тальвеги водотоков или бровки террас, уступы и т.д. (подробнее [1](http://www.ian-ko.com/resources/triangulated_irregular_network.htm), [2](http://help.arcgis.com/en/arcgisdesktop/10.0/help/index.html#/Fundamentals_of_creating_TIN_surfaces/006000000010000000/)).

Структурные линии в TIN служат для принудительной триангуляции, выполняющейся вдоль них. Существует два основных типа структурных линий: "мягкие" (линии гладкого перегиба) "жёсткие" (линии негладкого перегиба, англ. [hard breaklines](http://webhelp.esri.com/arcgisdesktop/9.3/index.cfm?TopicName=Breaklines%20in%20surface%20modeling)). "Жёсткие" структурные линии определяют резкие изменения в уклонах поверхности, в то время как "мягкие" просто включаются в триангуляцию без изменения характера поверхности.

## <a id="TIN_в_GRASS"></a>TIN в GRASS

ГИС GRASS включает модуль [v.delaunay](http://grass.gis-lab.info/grass64/manuals/v.delaunay.html), который строит триангуляцию Делоне по двух- или трёхмерным точкам, на выходе получается набор двух- или трёхмерных полигонов или линий. Однако, с помощью \<v.delaunay\> нельзя строить триангуляцию со структурными линиями.

## <a id="Модуль_GRASS_v.triangle"></a>Модуль GRASS **v.triangle**

Модуль [v.triangle](https://raw.github.com/amuriy/GRASS-scripts/master/v.triangle) является попыткой заполнить упомянутый выше функциональный пробел. Он представляет собой shell-скрипт с использованием разных модулей GRASS, стандартных Unix-утилит, \<awk\> и фактически является "обёрткой" для программы \<Triangle\>.

### <a id=".D0.9F.D1.80.D0.BE.D0.B3.D1.80.D0.B0.D0.BC.D0.BC.D0.B0_.3CTriangle.3E"></a><a id="Программа_&lt;Triangle&gt;"></a>Программа \<Triangle\>

[Triangle](http://www.cs.cmu.edu/~quake/triangle.html) — программа для построения двухмерной [триангуляции Делоне](http://www.cs.cmu.edu/~quake/triangle.delaunay.html) (в том числе триангуляции с ограничениями и конформной), диаграмм Вороного и качественных полигональных сеток. Написана математиком из университета Беркли Джонатоном Шевчуком (Jonathan Richard Shewchuk). Об опциях программы подробнее можно почитать в объёмном [мануале](http://www.cs.cmu.edu/~quake/triangle.help.html) и на [специальной](http://www.cs.cmu.edu/~quake/triangle.switch.html) странице. Публикации по используемым методам и алгоритмам даны на странице [библиографии](http://www.cs.cmu.edu/~quake/triangle.research.html).

Последняя версия \<Triangle\> (1.6) выпущена в 2005 г. Исходный код (на языке программирования С) фактически находится в публичном доступе, но не под открытой лицензией , и может свободно использоваться в исследовательских и других некоммерческих целях.

Для триангуляции любых данных с координатами и атрибутами (в том числе, геоданных) с помощью \<Triangle\> их нужно вначале преобразовать в специальным образом отформатированные текстовые файлы ([node](http://www.cs.cmu.edu/~quake/triangle.node.html) и [poly](http://www.cs.cmu.edu/~quake/triangle.poly.html)), а затем подать их на вход программе с нужными параметрами. Модуль \<v.triangle\> работает по следующему алгоритму:

---

Исходные точки/линии из базы данных GRASS → ASCII → специальное форматирование → **Triangle** → разбор текстовых файлов с триангуляцией → импорт TIN в ГИС в виде полигонов (через ASCII).

---

### <a id="Описание_работы_модуля"></a>Описание работы модуля

Для работы скрипта необходим любой современный дистрибутив Linux (тестировался в Ubuntu 10.04), ГИС GRASS версии не ниже 6.4.\* и установленная программа \<Triangle\> (процесс компиляции описан в файле README в [архиве](http://www.netlib.org/voronoi/triangle.zip) с исходным кодом).

Для установки модуля необходимо:

- сохранить скрипт по ссылке, приведённой выше, в какой-нибудь каталог;
- сделать скрипт исполняемым (например, командой **chmod +x ./v.triangle**);
- вписать (если нужно) каталог в системный PATH (можно также задать переменную окружения GRASS_ADDONS_PATH).

**На заметку**:

- на момент написания статьи в модуле реализована только триангуляция с "жёсткими" структурными линиями;
- исходные данные (точки и линии) должны быть трёхмерными;
- модуль работает только в областях GRASS с прямоугольной системой координат (в метрах);
- модуль имеет описание на английском языке, ниже даны его параметры на русском языке.

<u><b>Использование:</b></u>

Модуль запускается из командной строки GRASS. Возможен также запуск через интерфейс Tcl/Tk. Для этого вначале необходимо поместить скрипт в каталог, куда установлена GRASS ($GISBASE/scripts) или в каталог с дополнительными модулями (заданный переменной GRASS_ADDON_PATH).

**v.triangle** \[-cdqalysif\] *points*=имя \[*lines*=имя\] *tin*=имя\
\[*max_area*=имя\] \[*min_angle*=имя\] \[*steiner_points*=имя\] \[*save*=имя\]

<u><b>Флаги:</b></u>

| -c | конформная триангуляция Делоне с ограничениями (без задания свойств углов и площадей) |
| --- | --- |
| **-d** | конформная триангуляция Делоне |
| **-q** | генерация качественной полигональной сетки (все углы имеют значения от 20 до 140 градусов) |
| **-a** | ограничение на максимальную площадь треугольника |
| **-l** | использование только вертикальных отрезков в алгоритме ["разделяй и властвуй"](http://en.wikipedia.org/wiki/Delaunay_triangulation#Divide_and_conquer) |
| **-y** | запрещение вставки [точек Штейнера](http://en.wikipedia.org/wiki/Steiner_points) на границе сетки |
| **-s** | максимальное число добавляемых точек Штейнера |
| **-i** | использование [инкрементального](http://en.wikipedia.org/wiki/Delaunay_triangulation#Incremental) алгоритма для триангуляции Делоне (вместо алгоритма "разделяй и властвуй") |
| **-f** | использование алгоритма ["Fortune's sweepline"](http://en.wikipedia.org/wiki/Delaunay_triangulation#Sweepline) для триангуляции Делоне (вместо алгоритма "разделяй и властвуй") |
| **--o** | позволять выходным файлам перезаписывать существующие файлы |
| **--v** | подробный вывод модуля |
| **--q** | краткий вывод модуля |

<u><b>Параметры:</b></u>

| <i>**points**</i> | входная векторная карта с точками (обязательно) |
| --- | --- |
| <i>**lines**</i> | входная векторная карта со структурными линиями (опционально) |
| <i>**tin**</i> | выходная векторная карта (TIN) (обязательно) |
| <i>**max_area**</i> | максимальный размер треугольника (использовать с флагом "-а") (опционально) |
| <i>**min_angle**</i> | минимальный угол для сетки (использовать с флагом "-q") (опционально) |
| <i>**steiner_points**</i> | максимальное число точек Штейнера, которые могут быть вставлены в сетку (использовать с флагом "-s") (опционально) |
| <i>**save**</i> | путь для сохранения рабочих файлов Triangle (\*.node,\*.poly,\*.edge,\*.ele,\*.off). По умолчанию используется директория текущей области (опционально) |

Запуск через интерфейс Tcl/Tk:

<div class="thumb tnone"><div class="thumbinner" style="width:402px;"><a href="/images/wiki/struct-tin-grass/V.triangle_tcltk_gui.png" class="image"><img alt="" src="/images/wiki/struct-tin-grass/V.triangle_tcltk_gui.png" decoding="async" width="400" height="343" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/struct-tin-grass/V.triangle_tcltk_gui.png" class="internal" title="Увеличить"></a></div>Запуск &#x3C;v.triangle> в GRASS через интерфейс Tcl/Tk:</div></div></div>

### <a id="Примеры"></a>Примеры

Для примеров использованы данные из стандартной поставки ArcView 3.2: шейп-файлы с точками высот (masspntz.shp) и структурными линиями (brklinz.shp).

- Сравнение участков TIN, построенных с помощью модулей GRASS \<**v.delaunay**\> и \<**v.triangle**\>

Для создания TIN по точкам использована команда:

```bash
v.delaunay in=masspntz out=tin
```

Для создания TIN по точкам и структурным линиям использована команда:

```bash
v.triangle -c points=masspntz lines=brklinz tin=tin
```

<div class="thumb tnone"><div class="thumbinner" style="width:802px;"><a href="/images/wiki/struct-tin-grass/Vdelaunay_vtriangle_compare.png" class="image"><img alt="" src="/images/wiki/struct-tin-grass/Vdelaunay_vtriangle_compare.png" decoding="async" width="800" height="282" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/struct-tin-grass/Vdelaunay_vtriangle_compare.png" class="internal" title="Увеличить"></a></div><b>Слева</b> — исходные данные; <b>в центре</b> — TIN, построенная только по точкам; <b>справа</b> — TIN, построенная по точкам и структурным линиям.</div></div></div>

- Сравнение TIN, построенных в **ArcView 3D Analyst** и \<**v.triangle**\>

На рисунке ниже показаны TIN-модели, построенные с помощью ArcView 3D Analyst (слева) и с помощью модуля GRASS \<v.triangle\> (справа). Как видно, они практически идентичны. Для создания TIN в GRASS в примере использована следующая команда:

```bash
v.triangle -c points=masspntz lines=brklinz tin=tin
```

<div class="thumb tnone"><div class="thumbinner" style="width:802px;"><a href="/images/wiki/struct-tin-grass/ArcView_GRASS_TIN_breaklines.png" class="image"><img alt="" src="/images/wiki/struct-tin-grass/ArcView_GRASS_TIN_breaklines.png" decoding="async" width="800" height="250" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/struct-tin-grass/ArcView_GRASS_TIN_breaklines.png" class="internal" title="Увеличить"></a></div>TIN-модели, построенные с помощью ArcView 3D Analyst (<b>слева</b>) и с помощью модуля GRASS &#x3C;v.triangle> (<b>справа</b>)</div></div></div>

## <a id="Визуализация_и_обработка_TIN"></a>Визуализация и обработка TIN

Построенная в GRASS TIN-модель представляет собой набор топологически корректных 3D-полигонов (центроиды имеют высоту "0", но в общем это не влияет на обработку и визуализацию полигонов).

### <a id="Вывод_на_экран"></a>Вывод на экран

На рисунке ниже отображён участок TIN на графическом мониторе GRASS (красным показаны наложенные сверху структурные линии, синим — вершины треугольников с их высотами).

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/struct-tin-grass/TIN_on_monitor.png" class="image"><img alt="" src="/images/wiki/struct-tin-grass/TIN_on_monitor.png" decoding="async" width="500" height="354" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/struct-tin-grass/TIN_on_monitor.png" class="internal" title="Увеличить"></a></div>Вывод TIN с высотами вершин треугольников на графическом мониторе GRASS</div></div></div>

Можно вывести TIN на экран с "раскраской" по высоте треугольников (модуль [d.vect](http://grass.gis-lab.info/grass64/manuals/html64_user/d.vect.html) с флагом "-z" и опцией "zcolor" либо этим же способом через GUI). Для создания эффекта "отмывки" на рисунке ниже использована команда:

```bash
d.vect -z tin type=area col=none zcol=sepia
```

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/struct-tin-grass/TIN_on_monitor_colors.png" class="image"><img alt="" src="/images/wiki/struct-tin-grass/TIN_on_monitor_colors.png" decoding="async" width="500" height="316" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/struct-tin-grass/TIN_on_monitor_colors.png" class="internal" title="Увеличить"></a></div>Вывод TIN с эффектом "отмывки" на графическом мониторе GRASS</div></div></div>

### <a id="3D-визуализация"></a>3D-визуализация

В GRASS возможна также 3D-визуализация TIN в специальном модуле [NVIZ](http://grass.gis-lab.info/grass64/manuals/html64_user/nviz.html). В его помощью можно не только отображать TIN и накладывать другие векторные данные, но и задавать вертикальный масштаб модели, её расположение относительно растров, параметры освещения, менять цвета и т.д.

При визуализации TIN в NVIZ по умолчанию показываются рёбра треугольников, что практично, но не слишком эстетично. Решить проблему поможет небольшая хитрость, выявленная опытным путём: нужно задать текущий регион так, чтобы он НЕ захватывал TIN (с растрами обычно нужно обратное действие).

Теперь можно запустить NVIZ из командной строки или через GUI, загрузить нашу TIN-модель, настроить цвета/освещение по вкусу и любоваться результатом :)

<div class="thumb tnone"><div class="thumbinner" style="width:802px;"><a href="/images/wiki/struct-tin-grass/TIN_NVIZ_clear.png" class="image"><img alt="" src="/images/wiki/struct-tin-grass/TIN_NVIZ_clear.png" decoding="async" width="800" height="471" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/struct-tin-grass/TIN_NVIZ_clear.png" class="internal" title="Увеличить"></a></div>3D-визуализация TIN в NVIZ.</div></div></div>

### <a id="Обработка"></a>Обработка

С полученной TIN можно производить все те же операции, что и с "обычными" полигонами. НО: т.к. в GRASS в настоящее время отсутствует 3D-топология, то любые действия с геометрией (оверлеи и т.п.) приводят к потере векторами Z-координаты (высоты).

## <a id="TODO"></a>TODO

Планируется добавить / сделать:

- Поддержку "ограничивающих" полигонов в \<v.triangle\> (для них в Triangle используется термин "hole"), а также "мягких" структурных линий;
- поддержку [улучшения TIN/сеток](http://www.cs.cmu.edu/~quake/triangle.refine.html);
- модуль для растеризации TIN;
- примеры со свободными данными;
- сравнить результаты построения TIN в \<v.triangle\> с ArcGIS 3D Analyst / AutoCAD Civil 3D / другим ПО;
- переписать на Python для большей кроссплатформенности.
