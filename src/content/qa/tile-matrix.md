---
title: 'Основы конфигурирования тайловых сеток'
created: 2013-04-01
authors:
  - name: 'Денис Рыков'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=6901'
forumThread: 13259
---

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Введение](#Введение)
- [2 Параметры тайловой сетки](#Параметры_тайловой_сетки)
  - [2.1 Проекция](#Проекция)
  - [2.2 Охват](#Охват)
  - [2.3 Масштабные уровни (разрешения)](<#Масштабные_уровни_(разрешения)>)
  - [2.4 Положение начала отсчёта тайловой сетки](#Положение_начала_отсчёта_тайловой_сетки)
- [3 Количество тайлов на различных масштабных уровнях](#Количество_тайлов_на_различных_масштабных_уровнях)
- [4 Подробнее о разрешениях](#Подробнее_о_разрешениях)
- [5 Понятие экранного масштаба карты](#Понятие_экранного_масштаба_карты)
- [6 Ссылки](#Ссылки)

## <a id="Введение"></a>Введение

Предположим, что вы ознакомились со спецификацией Tile Map Service и решили создать собственный TMS-сервис. Спецификация предполагает, что у вас уже есть готовый набор тайлов или перечень необходимых настроек, согласно которому эти тайлы будут создаваться (см. раздел URL, являющиеся скриптами). Наиболее распространенной является ситуация, когда автор TMS-сервиса не только создаёт прослойку между готовым набором тайлов и клиентским приложением, но и отвечает за подготовку самих тайлов. В этом случае разработчик должен хорошо разбираться в вопросах, связанных с конфигурированием тайловых сеток. Даже если в его приложении тайлы создаются по запросу, то есть "на лету", эти знания все равно крайне необходимы.

## <a id="Параметры_тайловой_сетки"></a>Параметры тайловой сетки

### <a id="Проекция"></a>Проекция

Прежде всего важно определиться с проекцией, которая будет использоваться при отрисовке данных. Для этого необходимо ответить на вопрос для каких целей будут предназначены ваши тайлы. Если вы хотите просто отображать свою карту поверх подложек, предоставляемых такими сервисами как [OpenStreetMap](http://openstreetmap.org/) или [Google Maps](http://maps.google.com), то вы должны использовать такую же проекцию, что и указанные сервисы, а именно [EPSG:3857](http://spatialreference.org/ref/sr-org/7483/). Если же вы преследуете какие-то иные цели, например, желаете вычислять расстояния, измерять площади объектов на карте или планируете создать карту Антарктиды, то в этом случае вам необходимо выбрать наиболее подходящую для этих задач проекцию.

В качестве примера в данной статье мы будем конфигурировать тайловую сетку на территорию Алтайского края, поэтому для отрисовки данных будем использовать проекцию UTM зона 44 [EPSG:32644](http://spatialreference.org/ref/epsg/32644/), что в дальнейшем позволит нам осуществлять корректное измерение расстояний на полученной карте.

### <a id="Охват"></a>Охват

Следующий важный этап - это выбрать охват (ограничивающий прямоугольник), то есть ту область на которую будут генерироваться тайлы, вне ее тайлы не создаются. Параметры охвата Алтайского края получим на основе данных слоя административных границ набора [Geosample](/qa/geosample/). Для этого воспользуемся утилитой [ogrinfo](http://www.gdal.org/ogrinfo.html):

```
ogrinfo -sql "SELECT ST_Transform(the_geom, 32644) FROM admin WHERE name='Алтайский край'" PG:"host=gis-lab.info dbname=geosample user=guest password=guest" | grep Extent
```

В результате чего мы получим охват интересующей нас территории в единицах измерения системы координат проекции EPSG:32644 (minx, miny, maxx, maxy):

```
Extent: (287157.161574, 5613155.489664) - (920220.378205, 6045880.725611)
```

### <a id="Масштабные_уровни_(разрешения)"></a>Масштабные уровни (разрешения)

После того, как мы определились с проекцией и охватом, необходимо разобраться с масштабными уровнями. Каждый масштабный уровень определяет разрешение с которым будет отрендерена карта на данном уровне, при этом количество таких уровней может быть произвольным. Величина разрешения, используемого на том или ином уровне также ничем не лимитирована. Разрешение показывает сколько единиц измерения координат исходных данных укладывается в одном пикселе отрендеренной карты. Таким образом в нашем случае (проекция UTM) единицы измерения разрешения - м/пиксел, в случае же работы с географическими системами координат это будут градус/пиксел.

Предположим, мы хотим предоставить доступ к нашим данным, отрендеренным с разрешениями R, равными 3000 и 1500 метров на пиксел. Посчитаем для этих разрешений размеры результирующей карты (w - ширина, h - высота):

<div class="thumb tnone"><div class="thumbinner" style="width:213px;"><a href="/images/wiki/tile-matrix/Zoom-level-0.png" class="image"><img alt="" src="/images/wiki/tile-matrix/Zoom-level-0.png" decoding="async" width="211" height="144" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/tile-matrix/Zoom-level-0.png" class="internal" title="Увеличить"></a></div><center>3000 метров на пиксел</center></div></div></div>

```
w = (maxx - minx)/R = (920220-287157)/3000 = 211 (пикселов)
h = (maxy - miny)/R = (6045880-5613155)/3000 = 144 (пикселов)
```

<div class="thumb tnone"><div class="thumbinner" style="width:424px;"><a href="/images/wiki/tile-matrix/Zoom-level-1.png" class="image"><img alt="" src="/images/wiki/tile-matrix/Zoom-level-1.png" decoding="async" width="422" height="288" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/tile-matrix/Zoom-level-1.png" class="internal" title="Увеличить"></a></div><center>1500 метров на пиксел</center></div></div></div>

```
w = (maxx - minx)/R = (920220-287157)/1500 = 422 (пикселов)
h = (maxy - miny)/R = (6045880-5613155)/1500 = 288 (пикселов)
```

Как уже было отмечено выше, разрешение <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle z}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>z</mi></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle z}</annotation></semantics></math></span><img src="/images/wiki/_math/bf368e72c009decd9b6686ee84a375632e11de98.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.338ex; width:1.088ex; height:1.676ex;" alt="{\displaystyle z}"></span>-го масштабного уровня может быть произвольным, однако на практике наиболее распространённым является случай, когда разрешение <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle z}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>z</mi></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle z}</annotation></semantics></math></span><img src="/images/wiki/_math/bf368e72c009decd9b6686ee84a375632e11de98.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.338ex; width:1.088ex; height:1.676ex;" alt="{\displaystyle z}"></span>-го уровня <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle R_{z}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>R</mi><mrow class="MJX-TeXAtom-ORD"><mi>z</mi></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle R&#95;{z}}</annotation></semantics></math></span><img src="/images/wiki/_math/c48fb0aa13a98ea22ccc18952d71fec94b257696.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:2.766ex; height:2.509ex;" alt="{\displaystyle R_{z}}"></span> в 2 раза выше разрешения предыдущего <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle R_{z-1}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>R</mi><mrow class="MJX-TeXAtom-ORD"><mi>z</mi><mo>−</mo><mn>1</mn></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle R&#95;{z-1}}</annotation></semantics></math></span><img src="/images/wiki/_math/6a8e95a040ff2b1f63913ba7c09f04e8396bc0d0.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:4.866ex; height:2.509ex;" alt="{\displaystyle R_{z-1}}"></span>:

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle R_{z}={\frac {R_{z-1}}{2}}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>R</mi><mrow class="MJX-TeXAtom-ORD"><mi>z</mi></mrow></msub><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><msub><mi>R</mi><mrow class="MJX-TeXAtom-ORD"><mi>z</mi><mo>−</mo><mn>1</mn></mrow></msub><mn>2</mn></mfrac></mrow></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle R&#95;{z}={&#92;frac {R&#95;{z-1}}{2}}}</annotation></semantics></math></span><img src="/images/wiki/_math/e679e7af3f20e19240e7ed136fb06d3782d11389.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -1.838ex; width:11.567ex; height:5.343ex;" alt="{\displaystyle R_{z}={\frac {R_{z-1}}{2}}}"></span>

Разрешение 0-го (<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle z=0}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>z</mi><mo>=</mo><mn>0</mn></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle z=0}</annotation></semantics></math></span><img src="/images/wiki/_math/b92bfc06485cc90286474b14a516a68d8bfdd7b3.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.338ex; width:5.349ex; height:2.176ex;" alt="{\displaystyle z=0}"></span>) масштабного уровня может устанавливаться произвольно, но опять же на практике широкое распространение получил следующий подход. Считается, что на нулевом уровне должно быть такое разрешение, которое бы позволило уместить карту целиком в один тайл. Чтобы его рассчитать, нам необходимо определиться с размерами тайла.

Размер тайла (ширина и высота) определяет объём информации, передаваемой одним тайлом. Очевидно, что чем больше геометрические размеры тайла, тем больший объём дискового пространства он занимает и тем дольше он будет передаваться клиенту. Чем меньше размер тайла, тем он быстрее может быть доставлен клиенту, но при этом возрастает количество запросов с серверу, что в конечном итоге приводит к еще более длительному процессу получения тайлов. Экспериментальным путём было установлено, что наиболее эффективный размер тайла - 256x256 пикселов.

<div class="thumb tright"><div class="thumbinner" style="width:258px;"><a href="/images/wiki/tile-matrix/Osm-tile-example.png" class="image"><img alt="" src="/images/wiki/tile-matrix/Osm-tile-example.png" decoding="async" width="256" height="256" class="thumbimage"></a>  <div class="thumbcaption"><center>Тайл сервиса OpenStreetMap имеет размер 256x256 пикселов</center></div></div></div>

Вернёмся к нашей задаче определения разрешения 0-го уровня. Определим ширину (W) и высоту (H) карты в единицах измерения данных:

```
W = maxx-minx = 920220-287157 = 633063 (м)
H = maxy-miny = 6045880-5613155 = 432725 (м)
```

Тогда разрешение 0-го уровня можно вычислить так:

```
R0 = max(W,H)/256 = 633063/256 = 2472 (м/пиксел)
```

Можно записать общую формулу расчета разрешения z-го уровня карты размером WxH с размером тайла 256x256 с учётом того, что разрешение каждого последующего масштабного уровня в 2 раза выше предыдущего:

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle R_{z}={\frac {max(W,H)}{256\cdot 2^{z}}}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>R</mi><mrow class="MJX-TeXAtom-ORD"><mi>z</mi></mrow></msub><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><mi>m</mi><mi>a</mi><mi>x</mi><mo stretchy="false">(</mo><mi>W</mi><mo>,</mo><mi>H</mi><mo stretchy="false">)</mo></mrow><mrow><mn>256</mn><mo>⋅</mo><msup><mn>2</mn><mrow class="MJX-TeXAtom-ORD"><mi>z</mi></mrow></msup></mrow></mfrac></mrow></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle R&#95;{z}={&#92;frac {max(W,H)}{256&#92;cdot 2^{z}}}}</annotation></semantics></math></span><img src="/images/wiki/_math/d960e6cc68bea381a627c475c5b233a411cebdf7.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.005ex; width:18.642ex; height:5.843ex;" alt="{\displaystyle R_{z}={\frac {max(W,H)}{256\cdot 2^{z}}}}"></span>

### <a id="Положение_начала_отсчёта_тайловой_сетки"></a>Положение начала отсчёта тайловой сетки

Начало отсчёта тайловой сетки, задаваемое в единицах измерения исходных данных, определяет индексы тайлов, по которым они будут доступны. Согласно спецификации TMS начало отсчёта тайловой сетки может располагаться вне охвата карты. В этом случае тайл (0,0) может и не существовать, однако это достаточно экзотический случай. Наиболее распространённым является случай, когда начало отсчёта тайловой сетки совпадает с координатами левого нижнего угла охвата карты (minx, miny):

<div class="thumb tnone"><div class="thumbinner" style="width:469px;"><a href="/images/wiki/tile-matrix/Tms-scheme-original.png" class="image"><img alt="" src="/images/wiki/tile-matrix/Tms-scheme-original.png" decoding="async" width="467" height="379" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/tile-matrix/Tms-scheme-original.png" class="internal" title="Увеличить"></a></div><center>Пример TMS-совместимой тайловой сетки: положение начала отсчёта совпадает с координатами левого нижнего угла охвата карты</center></div></div></div>

Другой часто встречающийся случай (не согласующийся со спецификацией TMS) - это когда положение начала отсчета тайловой сетки помещается в левую верхнюю точку охвата карты (minx, maxy):

<div class="thumb tnone"><div class="thumbinner" style="width:469px;"><a href="/images/wiki/tile-matrix/Xyz-scheme-original.png" class="image"><img alt="" src="/images/wiki/tile-matrix/Xyz-scheme-original.png" decoding="async" width="467" height="379" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/tile-matrix/Xyz-scheme-original.png" class="internal" title="Увеличить"></a></div><center>Пример TMS-несовместимой тайловой сетки: положение начала отсчёта помещается в левую верхнюю точку охвата карты (используется в Google Maps, OpenStreetMap)</center></div></div></div>

Данный подход используется, например, в OpenStreetMap:

<div class="thumb tnone"><div class="thumbinner" style="width:258px;"><a href="/images/wiki/tile-matrix/Osm-tile-example-0-1.png" class="image"><img alt="" src="/images/wiki/tile-matrix/Osm-tile-example-0-1.png" decoding="async" width="256" height="256" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/tile-matrix/Osm-tile-example-0-1.png" class="internal" title="Увеличить"></a></div><center>Пример запроса тайла по адресу <a rel="nofollow" class="external free" href="http://b.tile.openstreetmap.org/01/0/1.png">http://b.tile.openstreetmap.org/01/0/1.png</a></center></div></div></div>

Как можно заметить на данном тайле представлена нижняя левая часть карты мира, но номер тайла при этом не (0,0), а (0,1).

## <a id="Количество_тайлов_на_различных_масштабных_уровнях"></a>Количество тайлов на различных масштабных уровнях

На основе вышесказанного можно легко оценить количество тайлов (x\*y) на z-м масштабном уровне. Количество столбцов тайлов (x) определяется соотношением:

```
x = w/256 = W/(Rz*256)
```

Количество строк (y):

```
y = h/256 = H/(Rz*256)
```

Вычислим количество тайлов, например, на 7 масштабном уровне с учётом, что зависимость разрешения от номера уровня задана функцией, полученной в разделе [#Масштабные уровни (разрешения)](<#Масштабные_уровни_(разрешения)>):

```
R7 = max(W,H)/(256*2^z) = 633063/(256*2^7) = 19.32
x = 633063/(19.32*256) = 128
y = 432725/(19.32*256) = 88
x*y = 128*88 = 11264
```

Полученные значения x и y были округлены в большую сторону до целого.

Для автоматизации подсчёта количества тайлов на каждом масштабном уровне воспользуемся консольной утилитой, идущей в составе кэширующего прокси-сервера [MapProxy](http://mapproxy.org/). Для этого вначале составим описание тайловой сетки в специальном конфигурационном файле MapProxy mapproxy.yaml. После прочтения вышеизложенного материала данной статьи у вас должно появиться четкое понимание описываемых в следующей конфигурации параметров:

```
grids:
  utmgrid:
    srs: EPSG:32644
    bbox_srs: EPSG:32644
    tile_size: [256, 256]
    origin: ll # low left
    bbox: [287157.161574,5613155.489664,920220.378205,6045880.725611]
```

Запускаем утилиту:

```
mapproxy-util grids --grid utmgrid --mapproxy-conf mapproxy.yaml
```

Получаем результат:

```
Configuration:
    bbox: [287157.161574, 5613155.489664, 920220.378205, 6045880.725611]
    bbox_srs: 'EPSG:32644'
    origin: 'll'
    srs: 'EPSG:32644'
    tile_size: [256, 256]
Levels: Resolutions, # x * y = total tiles
    00:  2472.9031899648435,   #      1 * 1      =        1
    01:  1236.4515949824217,   #      2 * 2      =        4
    02:  618.2257974912109,    #      4 * 3      =       12
    03:  309.11289874560543,   #      8 * 6      =       48
    04:  154.55644937280272,   #     16 * 11     =      176
    05:  77.27822468640136,    #     32 * 22     =      704
    06:  38.63911234320068,    #     64 * 44     =   2.816K
    07:  19.31955617160034,    #    128 * 88     =  11.264K
    08:  9.65977808580017,     #    256 * 175    =  44.800K
    09:  4.829889042900085,    #    512 * 350    = 179.200K
    10:  2.4149445214500425,   #   1024 * 700    = 716.800K
    11:  1.2074722607250212,   #   2048 * 1400   =   2.867M
    12:  0.6037361303625106,   #   4096 * 2800   =  11.469M
    13:  0.3018680651812553,   #   8192 * 5600   =  45.875M
    14:  0.15093403259062765,  #  16384 * 11200  = 183.501M
    15:  0.07546701629531383,  #  32768 * 22399  = 733.970M
    16:  0.03773350814765691,  #  65536 * 44797  =   2.936G
    17:  0.018866754073828457, # 131072 * 89594  =  11.743G
    18:  0.009433377036914228, # 262144 * 179187 =  46.973G
    19:  0.004716688518457114, # 524288 * 358373 = 187.891G
```

Как можно заметить, уже на 11 масштабном уровне количество тайлов превысило отметку в 1 миллион, а на 16 в 1 миллиард.

Проведём оценку количества тайлов на различных масштабных уровнях сервиса OpenStreetMap. Для этого вновь воспользуемся утилитой из состава MapProxy и указав в качестве имени сетки специальное служебное значение GLOBAL_MERCATOR:

```
mapproxy-util grids --grid GLOBAL_MERCATOR --mapproxy-conf mapproxy.yaml
```

Результат:

```
Configuration:
    bbox*: [-20037508.342789244, -20037508.342789244, 20037508.342789244, 20037508.342789244]
    origin*: 'sw'
    srs: 'EPSG:900913'
    tile_size*: [256, 256]
Levels: Resolutions, # x * y = total tiles
    00:  156543.03392804097,  #      1 * 1      =        1
    01:  78271.51696402048,   #      2 * 2      =        4
    02:  39135.75848201024,   #      4 * 4      =       16
    03:  19567.87924100512,   #      8 * 8      =       64
    04:  9783.93962050256,    #     16 * 16     =      256
    05:  4891.96981025128,    #     32 * 32     =   1.024K
    06:  2445.98490512564,    #     64 * 64     =   4.096K
    07:  1222.99245256282,    #    128 * 128    =  16.384K
    08:  611.49622628141,     #    256 * 256    =  65.536K
    09:  305.748113140705,    #    512 * 512    = 262.144K
    10:  152.8740565703525,   #   1024 * 1024   =   1.049M
    11:  76.43702828517625,   #   2048 * 2048   =   4.194M
    12:  38.21851414258813,   #   4096 * 4096   =  16.777M
    13:  19.109257071294063,  #   8192 * 8192   =  67.109M
    14:  9.554628535647032,   #  16384 * 16384  = 268.435M
    15:  4.777314267823516,   #  32768 * 32768  =   1.074G
    16:  2.388657133911758,   #  65536 * 65536  =   4.295G
    17:  1.194328566955879,   # 131072 * 131072 =  17.180G
    18:  0.5971642834779395,  # 262144 * 262144 =  68.719G
    19:  0.29858214173896974, # 524288 * 524288 = 274.878G
```

Так как в OpenStreetMap тайлы рендерятся только до 18 уровня, то получаем, что на последнем уровне количество тайлов достигает отметки 68 миллиардов.

## <a id="Подробнее_о_разрешениях"></a>Подробнее о разрешениях

Строго говоря выражение "карта на таком-то масштабном уровне отрендерена с таким-то разрешением" в общем случае имеет слабую связь с реальными размерами элементов изображения на местности из-за непостоянства размеров вносимого проекционными искажениями. Покажем это на примере игры на базе данных Google Maps, использующих проекцию [Меркатора](http://spatialreference.org/ref/sr-org/7483/). Среди разбросанных полигонов найдите соответствующий Австралии и оцените как изменяется его форма в области полюсов и на своём законном месте (полигоны можно двигать, цель игры - разместить контуры стран по своим местам):

[Исходная демонстрация](http://gmaps-samples.googlecode.com/svn/trunk/poly/puzzledrag.html) (архивная ссылка).

Изменение формы обусловлено выбранной проекцией - так в проекции Меркатора размеры элемента изображения карты не являются постоянными на местности. Линейные размеры увеличиваются от экватора к полюсам как обратный косинус широты ([Проекция Меркатора](http://ru.wikipedia.org/wiki/%CF%F0%EE%E5%EA%F6%E8%FF_%CC%E5%F0%EA%E0%F2%EE%F0%E0)). Таким образом, мы получаем, что пикселы даже в рамках одного тайла могут иметь различный размер:

<div class="thumb tnone"><div class="thumbinner" style="width:258px;"><a href="/images/wiki/tile-matrix/Osm-tile-example-0-0.png" class="image"><img alt="" src="/images/wiki/tile-matrix/Osm-tile-example-0-0.png" decoding="async" width="256" height="256" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/tile-matrix/Osm-tile-example-0-0.png" class="internal" title="Увеличить"></a></div><center>Тайл сервиса OpenStreetMap на 0-м масштабном уровне. Как можно заметить размеры элементов в области полюсов значительно отличаются от их размеров на экваторе (Гренландия кажется в 2-3 раза больше Австралии, хотя в реальности Гренландия втрое меньше)</center></div></div></div>

В общем случаем линейные размеры пиксела - это функция от его географических координат (<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle lat}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>l</mi><mi>a</mi><mi>t</mi></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle lat}</annotation></semantics></math></span><img src="/images/wiki/_math/cded01c2cdedfa2f2380436896e181d85f8d9a4e.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.338ex; width:2.763ex; height:2.176ex;" alt="{\displaystyle lat}"></span>, <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle lon}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>l</mi><mi>o</mi><mi>n</mi></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle lon}</annotation></semantics></math></span><img src="/images/wiki/_math/27d24475fe49b84a231a4884dff51a7be13a5888.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.338ex; width:3.216ex; height:2.176ex;" alt="{\displaystyle lon}"></span>) и масштабного уровня:

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle R_{z}=f(lat,lon){\frac {\max(W,H)}{256\cdot 2^{z}}}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>R</mi><mrow class="MJX-TeXAtom-ORD"><mi>z</mi></mrow></msub><mo>=</mo><mi>f</mi><mo stretchy="false">(</mo><mi>l</mi><mi>a</mi><mi>t</mi><mo>,</mo><mi>l</mi><mi>o</mi><mi>n</mi><mo stretchy="false">)</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><mo movablelimits="true" form="prefix">max</mo><mo stretchy="false">(</mo><mi>W</mi><mo>,</mo><mi>H</mi><mo stretchy="false">)</mo></mrow><mrow><mn>256</mn><mo>⋅</mo><msup><mn>2</mn><mrow class="MJX-TeXAtom-ORD"><mi>z</mi></mrow></msup></mrow></mfrac></mrow></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle R&#95;{z}=f(lat,lon){&#92;frac {&#92;max(W,H)}{256&#92;cdot 2^{z}}}}</annotation></semantics></math></span><img src="/images/wiki/_math/0181a969332a7f49299f37acae0b2ec7dc235ec8.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.005ex; width:28.468ex; height:5.843ex;" alt="{\displaystyle R_{z}=f(lat,lon){\frac {\max(W,H)}{256\cdot 2^{z}}}}"></span>

В случае проекции Меркатора <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle f(lat,lon)=\cos(lat)}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>f</mi><mo stretchy="false">(</mo><mi>l</mi><mi>a</mi><mi>t</mi><mo>,</mo><mi>l</mi><mi>o</mi><mi>n</mi><mo stretchy="false">)</mo><mo>=</mo><mi>cos</mi><mo>⁡</mo><mo stretchy="false">(</mo><mi>l</mi><mi>a</mi><mi>t</mi><mo stretchy="false">)</mo></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle f(lat,lon)=&#92;cos(lat)}</annotation></semantics></math></span><img src="/images/wiki/_math/85417f3a43b43a147252db2d0f0e9173be6315ce.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.838ex; width:20.882ex; height:2.843ex;" alt="{\displaystyle f(lat,lon)=\cos(lat)}"></span>. С учётом этого выражение для вычисления разрешения принимает вид:

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle R_{z}=\cos(lat){\frac {\max(W,H)}{256\cdot 2^{z}}}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>R</mi><mrow class="MJX-TeXAtom-ORD"><mi>z</mi></mrow></msub><mo>=</mo><mi>cos</mi><mo>⁡</mo><mo stretchy="false">(</mo><mi>l</mi><mi>a</mi><mi>t</mi><mo stretchy="false">)</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><mo movablelimits="true" form="prefix">max</mo><mo stretchy="false">(</mo><mi>W</mi><mo>,</mo><mi>H</mi><mo stretchy="false">)</mo></mrow><mrow><mn>256</mn><mo>⋅</mo><msup><mn>2</mn><mrow class="MJX-TeXAtom-ORD"><mi>z</mi></mrow></msup></mrow></mfrac></mrow></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle R&#95;{z}=&#92;cos(lat){&#92;frac {&#92;max(W,H)}{256&#92;cdot 2^{z}}}}</annotation></semantics></math></span><img src="/images/wiki/_math/36aec736a5d469f245e4c5e6d7d5876ae6a62547.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.005ex; width:26.051ex; height:5.843ex;" alt="{\displaystyle R_{z}=\cos(lat){\frac {\max(W,H)}{256\cdot 2^{z}}}}"></span>

Получается, что в сервисах, использующих проекцию Меркатора разрешение в области 60 широты в 2 раза выше разрешения на экваторе (в одном пикселе отрендеренной карты укладывается меньше единиц измерения координат исходных данных) и соответствует действительности как раз на экваторе.

Тогда что-же мы подразумевали в предыдущих разделах данной статьи, говоря "разрешение z-го масштабного уровня"? Это ни что иное как некоторая абстрактная величина, имеющая размерность разрешения, которую удобно использовать для расчёта общего количества и координат тайлов. Если же мы хотим осуществлять измерения по нашей карте, то мы должны обязательно учитывать зависимость разрешения от географических координат. Выбрав в самом начале статьи проекцию UTM для рендеринга и заявив, что это "позволит нам осуществлять корректное измерение расстояний на полученной карте", мы обеспечили постоянство разрешения карты в пределах масштабного уровня, то есть независимость от географических координат: <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle f(lat,lon)=1}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>f</mi><mo stretchy="false">(</mo><mi>l</mi><mi>a</mi><mi>t</mi><mo>,</mo><mi>l</mi><mi>o</mi><mi>n</mi><mo stretchy="false">)</mo><mo>=</mo><mn>1</mn></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle f(lat,lon)=1}</annotation></semantics></math></span><img src="/images/wiki/_math/09cd97037dd786ac09aba305317c60fd55c2be4b.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.838ex; width:14.361ex; height:2.843ex;" alt="{\displaystyle f(lat,lon)=1}"></span>.

## <a id="Понятие_экранного_масштаба_карты"></a>Понятие экранного масштаба карты

Экранный масштаб карты (S) показывает сколько единиц измерения на местности укладывается в единицу измерения карты на экране монитора и равен произведению разрешения карты на разрешение экрана (dots per inch, DPI) и на количество единиц карты в одной единице измерения разрешения экрана (inches per map unit, IPMU):

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle S_{z}=R_{z}\cdot DPI\cdot IPMU}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>S</mi><mrow class="MJX-TeXAtom-ORD"><mi>z</mi></mrow></msub><mo>=</mo><msub><mi>R</mi><mrow class="MJX-TeXAtom-ORD"><mi>z</mi></mrow></msub><mo>⋅</mo><mi>D</mi><mi>P</mi><mi>I</mi><mo>⋅</mo><mi>I</mi><mi>P</mi><mi>M</mi><mi>U</mi></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle S&#95;{z}=R&#95;{z}&#92;cdot DPI&#92;cdot IPMU}</annotation></semantics></math></span><img src="/images/wiki/_math/b8358812ef3eec8edb3ae1ae64993b2642da1d57.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:23.632ex; height:2.509ex;" alt="{\displaystyle S_{z}=R_{z}\cdot DPI\cdot IPMU}"></span>

Как было показано выше - разные области карты могут иметь различное разрешение, а, следовательно, и масштаб.

## <a id="Ссылки"></a>Ссылки

- [Local projections in a world of spherical mercator](http://blog.kartena.se/local-projections-in-a-world-of-spherical-mercator/)
- [MapProxy grids configuration](http://mapproxy.org/docs/latest/configuration.html#id5)
- [mapproxy-util](http://mapproxy.org/docs/latest/mapproxy_util.html#grids)
- [Understanding Scale and Resolution](http://msdn.microsoft.com/en-us/library/aa940990.aspx)
- [Slippy map tilenames](http://wiki.openstreetmap.org/wiki/Slippy_map_tilenames)
- [How do I interpret the OpenLayers scale?](https://getsatisfaction.com/opengeo/topics/how_do_i_interpret_the_openlayers_scale)
