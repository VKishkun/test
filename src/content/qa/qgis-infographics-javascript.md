---
title: 'Создание инфографики в QGIS с использованием JavaScript'
created: 2015-11-25
authors:
  - name: 'gimran'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=9725'
forumThread: 20189
---

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Введение](#Введение)
- [2 Создание макета диаграммы](#Создание_макета_диаграммы)
- [3 Редактирование HTML-файла](#Редактирование_HTML-файла)
- [4 Локальный сервер](#Локальный_сервер)
- [5 Подготовка макета в NextGIS QGIS](#Подготовка_макета_в_NextGIS_QGIS)
- [6 Заключение](#Заключение)

## <a id="Введение"></a>Введение

Базовые инструменты по созданию диаграмм и графиков в <b>QGIS</b> очень примитивны и не дают возможность создать красивую инфографику.

Целью данной статьи является описание того, как создать динамически обновляемую инфографику средствами <b>QGIS</b>. В данной статье рассматривается создание инфографики в операционной системе Windows средствами открытых и бесплатных сервисов и ПО.

Для этого будут использованы:

- пакет <b>Denwer</b> (для создания локального сервера, сайт <http://www.denwer.ru/>)
- онлайн-редактор <b>Online Chart Maker</b> (сайт <http://live.amcharts.com/>\])
- офисный пакет <b>LibreOffice</b> (для редактирования таблиц, сайт <https://ru.libreoffice.org/>)
- ГИС приложение <b>QGIS</b> в сборке <b>NextGIS QGIS</b> (для создания картографического материала и визуализации диаграмм и графиков, сайт <http://nextgis.ru/nextgis-qgis/>)
- текстовый редактор <b>Notepad++</b> (в том числе подсвечивает синтаксис html-файлов, сайт <https://notepad-plus-plus.org/>)
- Python (сайт <https://www.python.org/>)

С незначительными изменениями, связанными с настройкой локального сервера, она может быть использована пользователями Linux.

## <a id="Создание_макета_диаграммы"></a>Создание макета диаграммы

онлайн-редактор <b>Online Chart Maker</b> позволяет создавать различные диаграммы и графики (сайт <http://live.amcharts.com/>).

[<img alt="Qgischart1.png" src="/images/wiki/qgis-infographics-javascript/Qgischart1.png" decoding="async" width="600" height="306">](/images/wiki/qgis-infographics-javascript/Qgischart1.png)

После создания нужной диаграммы сохраним ее на жесткий диск кнопкой Save HTML [![Qgischart2.png](/images/wiki/qgis-infographics-javascript/Qgischart2.png)](/images/wiki/qgis-infographics-javascript/Qgischart2.png) и сохраним файл как <i>amcharts.editor.html</i>

## <a id="Редактирование_HTML-файла"></a>Редактирование HTML-файла

Откроем файл в текстовом редакторе <b>Notepad++</b> и после тега \<html\> допишем отдельной строчкой:

```
   <meta charset="windows-1251">
```

\- для поддержки кириллицы в кодировке <b>Windows-1251</b>.

После тегов <i>\<script\></i> добавим следующую строку:

<pre> &#x3C;script src="<a rel="nofollow" class="external free" href="http://cclb.epac.to/amcharts/plugins/dataloader/dataloader.min.js">http://cclb.epac.to/amcharts/plugins/dataloader/dataloader.min.js</a>" type="text/javascript">&#x3C;/script>
</pre>

Эта строка отвечает за чтение сторонних файлов (в нашем случае мы будем читать 'csv<i>-файл).</i>

Код, заключенный между <i>"dataProvider": \[ … \]</i> заменим на:

```
     "dataLoader": {
       "url": "amcharts.csv",
       "format": "csv",
       "delimiter": ",",
       "useColumnNames": true
    }
```

где в <b>url</b> - ссылка на файл <i>amcharts.csv</i> с таблицей данных,

в <b>format</b> - расширение файла csv,

в <b>delimiter</b> – разделитель запятая,

в <b>useColumnNames</b> – true означает, что мы используем наименования колонок.

В нашем случае, в файле должно быть две колонки, упомянутых в нашем шаблоне : для <b>titleField</b> колонка с названием <i>country</i> и для <b>valueField</b> – колонка с названием <i>labs</i>.

Создадим файл <i>amcharts.csv</i> (в кодировке <b>UTF-8</b> и с разделителем запятая) в приложении <b>LibreOffice Calc</b> из офисного пакета <b>LibreOffice</b> эти колонки и заполним таблицу:

[<img alt="Qgischart3.png" src="/images/wiki/qgis-infographics-javascript/Qgischart3.png" decoding="async" width="800" height="492">](/images/wiki/qgis-infographics-javascript/Qgischart3.png)

## <a id="Локальный_сервер"></a>Локальный сервер

Устанавливаем Python (сайт <https://www.python.org/>) и пропишем (в Windows) его в PATH в настройках системы (см. про настройку <http://dimmdev.blogspot.ru/2012/01/path-windows-7-python-2x.html>) и перезагрузим компьютер.

Теперь переместим файлы amcharts.editor.html и amcharts.csv на виртуальный сервер (в моем случае это папка, размещенная по адресу <i>С:\\localhost\\</i> ).

В командной строке (cmd) перейдем в папку (пусть в нашем случае это будет <i>С:\\localhost\\</i>) командой:

```
cd С:\localhost\
```

Теперь включим локальный сервер. В зависимости от версии <i>Python</i> надо выполнить команду

```
python -m SimpleHTTPServer 8000
```

или команду

```
python -m http.server 8000
```

После успешного выполнения команды, для проверки вызовем файл <i>amcharts.editor.html</i> в браузере (в примере это <i><http://localhost/amcharts.editor.html></i>):

[<img alt="Qgischart4.png" src="/images/wiki/qgis-infographics-javascript/Qgischart4.png" decoding="async" width="800" height="453">](/images/wiki/qgis-infographics-javascript/Qgischart4.png)

## <a id="Подготовка_макета_в_NextGIS_QGIS"></a>Подготовка макета в NextGIS QGIS

Теперь откроем проект в <b>NextGIS QGIS</b> и создадим макет для печати.

В макете нажмем кнопку «<b>Добавить html-документ</b>» и пропишем адрес нашего файла на локальном сервере:

[<img alt="Qgischart5.png" src="/images/wiki/qgis-infographics-javascript/Qgischart5.png" decoding="async" width="800" height="441">](/images/wiki/qgis-infographics-javascript/Qgischart5.png)\]\]

## <a id="Заключение"></a>Заключение

Убрав в html-файле background-color, получим прозрачность диаграммы:

[<img alt="Qgischart6.png" src="/images/wiki/qgis-infographics-javascript/Qgischart6.png" decoding="async" width="600" height="329">](/images/wiki/qgis-infographics-javascript/Qgischart6.png)\]\]

Также можно создать множество других html-файлов и меняя содержимое таблиц в <i>csv</i>-файле получать динамически меняющиеся диаграммы и графики:

[<img alt="Qgischart7.jpg" src="/images/wiki/qgis-infographics-javascript/Qgischart7.jpg" decoding="async" width="600" height="331">](/images/wiki/qgis-infographics-javascript/Qgischart7.jpg)\]\]

Результат редактирования html-файла [Файл:Qgischarts.zip](/images/wiki/qgis-infographics-javascript/Qgischarts.zip "Файл:Qgischarts.zip").
