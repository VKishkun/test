---
title: 'Создание WMS сервера на базе GRASS GIS и Pyramid'
created: 2014-05-04
authors:
  - name: 'KolesovDmitry'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=6597'
forumThread: 16488
---

В данной статье описывается простой пример создания [WMS сервера](/qa/ows/) на базе геоинформационной системы GRASS. Доступ к данным организован при помощи [фреймворка Pyramid](http://ru.wikipedia.org/wiki/Pyramid_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%BA%D0%B0%D1%80%D0%BA%D0%B0%D1%81%29).

Данная статья является расширенным переводом статьи [GRASS GIS Web Map Service with Pyramid](http://www.webrian.ch/2013/12/grass-gis-web-map-service-with-pyramid.html).

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Общие сведения](#Общие_сведения)
  - [1.1 Архитектура системы](#Архитектура_системы)
  - [1.2 Зависимости и их установка](#Зависимости_и_их_установка)
- [2 Реализация](#Реализация)
  - [2.1 Настройка путей GRASS и обработка запроса клиента](#Настройка_путей_GRASS_и_обработка_запроса_клиента)
  - [2.2 Анализ запроса пользователя и возвращение результата](#Анализ_запроса_пользователя_и_возвращение_результата)
  - [2.3 Создание веб-приложения](#Создание_веб-приложения)
  - [2.4 Конфигурирование Pyramid](#Конфигурирование_Pyramid)
  - [2.5 Использование](#Использование)
- [3 Ограничения данной реализации](#Ограничения_данной_реализации)
- [4 Ссылки по теме](#Ссылки_по_теме)

## <a id="Общие_сведения"></a>Общие сведения

Статья расчитана на читателя, который на базовом уровне знаком с геоинформационной системой GRASS и основами веб-разработки на языке программирования Python. В частности, читатель должен представлять, [как происходит вызов команд GRASS на языке Python](/qa/grass-external-scripting/) и быть знакомым [с принципами использования фреймворка Pyramid](http://docs.pylonsproject.org/projects/pyramid/en/latest/narr/introduction.html).

В статье используется GRASS версии 6.4. Приведенный код применим и к более новым версиям GRASS, но, возможно, потребуется его незначительная правка.

Исходный код модуля описанный в статье доступен по ссылке: [Файл:Grass wms.zip](/images/wiki/wms-server-grass-pyramid/Grass_wms.zip "Файл:Grass wms.zip").

### <a id="Архитектура_системы"></a>Архитектура системы

В разрабатываемой системе вся обработка геоданных будет возложена на GRASS, а обработка веб-запросов --- на Pyramid. Основная часть WMS сервера, отвечающая за отрисовку геоданных --- модуль [d.mon](http://grass.osgeo.org/grass64/manuals/d.mon.html), который будет использоваться совместно с [графическим драйвером Cairo](http://grass.osgeo.org/grass64/manuals/cairodriver.html), позволяющим генерировать изображения в форматах PNG, BMP, PPM, PS, PDF и SVG.

Для реализации сервера потребуется создать функции, служащие для:

1. Настройки путей к GRASS.
2. Получения и анализа параметров запроса WMS.
3. Отрисовки слоев по запросу клиента и сохранения результата в графический файл.
4. Возвращения результата обработки запроса клиенту.

Собственно к GRASS относятся первый и третий пункты, остальные --- обычные действия по обработке веб-запросов, которые реализуются при помощи Pyramid. Поэтому для простоты изложения и реализации объединим первый и третий пункты в виде одной функции, а второй и четвертый --- в виде другой.

### <a id="Зависимости_и_их_установка"></a>Зависимости и их установка

Для того, чтобы WMS сервер мог функционировать, требуется, чтобы на компьютере была установлена геоинформационная система [GRASS](http://grass.osgeo.org/download/) и [Pyramid](http://docs.pylonsproject.org/projects/pyramid/en/latest/narr/install.html) (Pyramid рекомендуется устанавливать в [виртуальное окружение](http://docs.pylonsproject.org/projects/pyramid/en/latest/narr/install.html#installing-the-virtualenv-package), чтобы не "мусорить" в основной системе).

Установка этих систем обеспечит установку и настройку требуемых зависимостей.

## <a id="Реализация"></a>Реализация

### <a id="Настройка_путей_GRASS_и_обработка_запроса_клиента"></a>Настройка путей GRASS и обработка запроса клиента

Ниже приводится код функции, которая инициализирует GRASS, отрисовывает запрошенные пользователем слои и сохраняет полученное изображение во временном файле.

На вход функция принимает

- список слоев (layers), которые требуется отрисовать;
- охват интересующего пользователя региона (bbox);
- ширину/высоту (width/height) изображения.

На выходе функция возвращает имя файла, в котором будет сохранено запрошенное изображение.

```
def _grass_wms(layers=[], bbox=[], width=256, height=256):
   # Прописываем пути к GRASS. Исправить под свои нужды.
   gisdbase = "/home/useranme/GRASSDATA"
   location = "MSK_28407"
   mapset = "PERMANENT"
   gisbase = os.environ["GISBASE"] = "/usr/lib/grass64"

   # Добавляем путь модулям GRASS в системные пути
   sys.path.append("%s/etc/python" % gisbase)

   # Импортируем библиотеки GRASS
   from grass.script import core as grass
   from grass.script import setup as gsetup

   # Инициализируем GRASS
   gsetup.init(gisbase, gisdbase,
              location, mapset)

   # Получаем список известных растровых и векторных слоев
   vector_layers = grass.list_strings(type = "vect")
   raster_layers = grass.list_strings(type = "rast")

   grass.run_command("g.region", w=bbox[0], s=bbox[1], e=bbox[2], n=bbox[3])

   # Создание временного файла
   tempfile = grass.tempfile()
   filename = "%s.png" % tempfile

   # Настраиваем параметры вывода
   os.environ["GRASS_CAIROFILE"] = filename
   os.environ["GRASS_WIDTH"] = width
   os.environ["GRASS_HEIGHT"] = height

   # Отрисовка
   grass.run_command("d.mon", start="cairo")

   for layer in layers:
      if layer in raster_layers:
          grass.run_command("d.rast", map=layer, quiet=1)
      elif layer in vector_layers:
          grass.run_command("d.vect", map=layer, quiet=1, fcolor="0:0:255", color=None)

   grass.run_command("d.mon", stop="cairo")

   return filename
```

Как видим, большая часть кода связана с первоначальной настройкой GRASS. Основной код по отрисовке запрошенных слоев использует команды GRASS и занимает всего пять строк:

```
 for layer in layers:
 ...
```

При этом все векторные слои будут отрисованы синим цветом, (см. параметры, передаваемые в `grass.run_command("d.vect", map=layer, quiet=1, fcolor="0:0:255", color=None)`). Внешний вид слоя может быть изменен настройкой параметров команды [d.vect](http://grass.osgeo.org/grass64/manuals/d.vect.html). Например, данной командой можно назначить стиль отображения объекта в зависимости от его атрибутов или геометрических характеристик.

Аналогично, растровые слои отображаются в цветовой схеме по умолчанию (или заранее назначенной пользователем вручную). При необходимости изменить стиль слоя при отрисовке следует воспользоваться командами, обрабатывающими цветовые схемы растровых карт, например [r.colors](http://grass.osgeo.org/grass64/manuals/r.colors.html) или аналогичными модулями.

Временный файл, в который сохраняется отрисованное изображение, в GRASS 6.4 задается следующими строками:

```
# Настраиваем параметры вывода
os.environ["GRASS_CAIROFILE"] = filename
os.environ["GRASS_WIDTH"] = width
os.environ["GRASS_HEIGHT"] = height
```

Для GRASS седьмой версии можно немного упростить этот код, передавая параметры напрямую модулю `d.mon`. Пример можно посмотреть в [исходной статье](http://www.webrian.ch/2013/12/grass-gis-web-map-service-with-pyramid.html).

### <a id="Анализ_запроса_пользователя_и_возвращение_результата"></a>Анализ запроса пользователя и возвращение результата

Анализ запроса пользователя производится в следующей функции:

```
@view_config(route_name="wms")
def wms_view(request):

   layers = request.params.get("LAYERS", "").split(",")
   bbox = request.params.get("BBOX", "").split(",")
   width = request.params.get("WIDTH")
   height = request.params.get("HEIGHT")

   try:
       filename = _grass_wms(layers=layers,
                             bbox=bbox,
                             width=width,
                             height=height)
       f = open(filename, "r+")
       return Response(body=f.read(), content_type="image/png")
   except:
       pass
```

Данная функция принимает запрос (request), в котором могут определяться:

- список слоев в запрашиваемом изображении (параметр LAYERS);
- охват области запрашиваемого изображения (параметр BBOX);
- высота и ширина запрашиваемого изображения (параметры HEIGHT и WIDTH).

Полученные параметры анализируются и передаются в определенную выше функцию \_grass_wms. Результат работы функции --- имя файла изображения --- считывается с диска и возвращается в качестве ответа на запрос.

### <a id="Создание_веб-приложения"></a>Создание веб-приложения

Еще одно действие --- создание простейшего веб-приложения, которое использует построенный WMS сервер. Воспользуемся библиотекой [OpenLayers](/qa/openlayers-begin/) для отображения карты, возвращаемой сервером.

Данный шаг является необязательным, но его удобно реализовать в целях отладки.

Следующая функция создает веб-страницу с картой на базе слоев векторных слоев mo и io_15 из набора PERMANENT:

<pre>@view_config(route_name="index")
def index_view(request):
   body = """
&#x3C;html xml:lang="en"
xmlns:tal="<a rel="nofollow" class="external free" href="http://xml.zope.org/namespaces/tal">http://xml.zope.org/namespaces/tal</a>"
xmlns="<a rel="nofollow" class="external free" href="http://www.w3.org/1999/xhtml">http://www.w3.org/1999/xhtml</a>">
&#x3C;head>
 &#x3C;title>GRASS GIS Web Map Service&#x3C;/title>
 &#x3C;script src="<a rel="nofollow" class="external free" href="http://openlayers.org/api/OpenLayers.js">http://openlayers.org/api/OpenLayers.js</a>" type="text/javascript">&#x3C;/script>
 &#x3C;script type="text/javascript">
   var map, wms_layer;
   function init(){
       var map = new OpenLayers.Map("map-div",{
           projection: "EPSG:28407",
           maxExtent: new OpenLayers.Bounds(7361000, 6115000, 7435000, 6212000),
           numZoomLevels: 6,
       });
       var wms_layer = new OpenLayers.Layer.WMS("GRASS WMS", '/wms', {
           layers: "mo@PERMANENT,io_15@PERMANENT"
       },{
           singleTile: true,
       });
       map.addLayer(wms_layer);
       map.zoomToMaxExtent();
   }
 &#x3C;/script>
&#x3C;/head>
&#x3C;body onload="init()">
</pre>

\< div id="map-div" style="height: 600px; width: 800px;"\>

```
</body>
</html>"""
   return Response(body=body, content_type="text/html", status=200)
```

Понятно, что список доступных слоев (`layers: "mo@PERMANENT,io_15@PERMANENT"`) и параметры области (`{projection: "EPSG:28407", maxExtent: new OpenLayers.Bounds(7361000, 6115000, 7435000, 6212000), numZoomLevels: 6}`) следует отредактировать под конкретный проект.

### <a id="Конфигурирование_Pyramid"></a>Конфигурирование Pyramid

Для того, чтобы описанные выше функции можно было использовать, необходимо сконфигурировать Pyramid. Пример такой функции приведен ниже:

```
def main():
   config = Configurator()
   config.add_static_view('static', 'static', cache_max_age=3600)
   config.add_route("index", '/')
   config.add_route("wms", '/wms')
   config.scan()
   app = config.make_wsgi_app()
   server = make_server('0.0.0.0', 8080, app)
   server.serve_forever()
```

Эта функция создает сервер, который будет функционировать по адресу 0.0.0.0:8080

### <a id="Использование"></a>Использование

После того, как WMS сервер будет настроен, можно его запустить командой:

```
python grass_wms.py
```

(Здесь предполагается, что программный код хранится в файле grass_wms.py).

Для проверки того, все ли было настроено верно, можно открыть браузер и в адресную строку внести параметры WMS-запроса, например,

<pre><a rel="nofollow" class="external free" href="http://0.0.0.0:8080/wms?BBOX=7361000,6115000,7435000,6212000&#x26;amp;LAYERS=mo@PERMANENT&#x26;amp;WIDTH=300&#x26;amp;HEIGHT=700">http://0.0.0.0:8080/wms?BBOX=7361000,6115000,7435000,6212000&#x26;LAYERS=mo@PERMANENT&#x26;WIDTH=300&#x26;HEIGHT=700</a>
</pre>

В результате в окне браузера будет показана запрошенная карта, построенная на базе слоя mo@PERMANENT. Также можно загрузить сразу веб-странцу по адресу

<pre><a rel="nofollow" class="external free" href="http://0.0.0.0:8080/">http://0.0.0.0:8080/</a>
</pre>

на которой при помощи OpenLayers будет отображена веб-карта, поддерживающая возможности прокрутки и масштабирования.

## <a id="Ограничения_данной_реализации"></a>Ограничения данной реализации

Рассмотренный пример демонстрирует принцип создания сервера WMS, потому в нем опущен ряд деталей, которые должны быть реализованы в реальной системе. Например, в рассмотренном варианте в целях упрощения изложения были введены следующие ограничения:

- Нет перепроецирования "на лету". Т.е. построенный сервер WMS может возвращать слои только в той проекции, в которой хранятся данные GRASS.
- Реализация не является потокобезопасной. Например, при одновременном запросе данных из разных областей GRASS могут проявляться неожиданные побочные эффекты (в коде производятся манипуляции с `g.region`).
- Не полная поддержка [стандарта WMS](http://www.opengeospatial.org/standards/wms). Например, описанная реализация не поддерживает запрос GetCapabilities, поэтому подключить ту или иную ГИС в качестве клиента к созданному серверу не удастся. Это ограничение легко обходится --- достаточно в функцию `wms_view` вставить обработку параметра REQUEST (и, в случае REQUEST=GetCapabilities, вернуть список доступных слоев).
- В функции \_grass_wms жестко прописаны пути к GRASS и базе геоданных. В реальной системе нужно использовать [.ini файл](http://docs.pylonsproject.org/projects/pyramid/en/latest/narr/environment.html), в котором прописать необходимую информацию.

## <a id="Ссылки_по_теме"></a>Ссылки по теме

- [GRASS GIS Web Map Service with Pyramid](http://www.webrian.ch/2013/12/grass-gis-web-map-service-with-pyramid.html)
- [Документация фреймворка Pyramid](http://docs.pylonsproject.org/projects/pyramid/en/latest/narr/introduction.html)
- [GRASS GIS: The world's leading Free GIS software](http://grass.osgeo.org/)
