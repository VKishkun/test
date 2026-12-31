---
title: 'Комбинирование светотеневой отмывки и цветовой карты рельефа с помощью GDAL'
ann: 'Создание слоя сочетающего теневую отмывку и цветовую ЦМР в нескольких вариантах'
created: 2013-03-19
authors:
  - name: 'Максим Дубинин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2'
forumThread: 13157
---

Мы все очень любим красивый рельеф. Эта статья рассказывает про то как получить подобный результат в виде *единого* комбинированного слоя с помощью GDAL и вдается в некоторые нюансы применения прозрачности.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/_shared/Relief-combine-01.jpg" class="image"><img alt="" src="/images/wiki/_shared/Relief-combine-01.jpg" decoding="async" width="700" height="380" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/_shared/Relief-combine-01.jpg" class="internal" title="Увеличить"></a></div>Результат комбинированирования цветового рельефа и теневой отмывки (Кроноцкий заповедник)</div></div></div>

Обычно эффект комбинирования в ГИС (таких как QGIS) достигается использованием двух слоёв. Берется сама ЦМР (цифровая модель рельефа) в виде растра, где высоты сгруппированы в пояса и каждому задан свой цвет и берется теневая отмывка рельефа. Слой цветового рельефа располагается поверх теневого и цветовому рельефу задается определенный процент прозрачности (в примере выше - 30%). В результате получается картинка показанная выше.

Все хорошо и красиво, но есть одна проблема. Этот вариант работает пока вы находитесь в локальной ГИС, умеющей работать со слоями. Что если вам нужен комбинированный рельеф единым слоем? Для использования в веб, графических редакторах или просто для удобства управления.

Разберем как получается изображение выше с помощью GDAL. GDAL - это швейцарский нож специалиста в области ГИС, набор кросс-платформенных консольных утилит позволяющих выполнять большее количество различных операций ([подробнее с примерами](/qa/gdal-examples/)).

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Исходные данные](#Исходные_данные)
- [2 Теневая отмывка](#Теневая_отмывка)
- [3 Цветовой рельеф](#Цветовой_рельеф)
- [4 Комбинирование](#Комбинирование)
  - [4.1 Метод 1: "в HSV и обратно"](#Метод_1:_"в_HSV_и_обратно")
  - [4.2 Метод 2: "Прозрачность как в ГИС"](#Метод_2:_"Прозрачность_как_в_ГИС")
  - [4.3 Метод 3: "Взять прозрачность из RGBA"](#Метод_3:_"Взять_прозрачность_из_RGBA")
- [5 Вспомогательные операции](#Вспомогательные_операции)
- [6 Ссылки](#Ссылки)

## <a id="Исходные_данные"></a>Исходные данные

В качестве единственного источника выступает ЦМР, растровая матрица, где каждому пикселю соответствует значение его высоты над уровнем моря. Это может быть [SRTM](/qa/srtm/), [ASTER GDEM](/qa/aster-gdem/) и другие источники.

Посмотреть на эти матрицы можно в QGIS в сером или цветном представлении.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/gdal-hillshade-colormap/Relief-combine-04.jpg" class="image"><img alt="" src="/images/wiki/gdal-hillshade-colormap/Relief-combine-04.jpg" decoding="async" width="700" height="379" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/gdal-hillshade-colormap/Relief-combine-04.jpg" class="internal" title="Увеличить"></a></div>ЦМР в палитре градаций серого</div></div></div>

## <a id="Теневая_отмывка"></a>Теневая отмывка

Создадим теневую отмывку на основе нашей ЦМР. Для многих операций с данными о рельефе в GDAL используется инструмент [gdaldem](http://www.gdal.org/gdaldem.html). Результатом операции является 8-битный растр, где каждому пикселю назначается интенсивность освещенности в зависимости от его положения. Также можно указывать высоту (-alt) солнца над горизонтом 0-90 и угол (-az) освещения солнца 0-360.

```
gdaldem hillshade dem.tif shade.tif -z 5 -az 90
```

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/gdal-hillshade-colormap/Relief-combine-03.jpg" class="image"><img alt="" src="/images/wiki/gdal-hillshade-colormap/Relief-combine-03.jpg" decoding="async" width="700" height="380" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/gdal-hillshade-colormap/Relief-combine-03.jpg" class="internal" title="Увеличить"></a></div>Результат теневой отмывки рельефа</div></div></div>

## <a id="Цветовой_рельеф"></a>Цветовой рельеф

Теперь необходимо сделать еще одну матрицу, где назначить каждому ее пикселю определенный цвет. Это очень удобно сделать в пользовательской ГИС, где посредством интерфейса можно задать количество высотных поясов, выбрать цвет, оценить результат.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/gdal-hillshade-colormap/Relief-combine-05.jpg" class="image"><img alt="" src="/images/wiki/gdal-hillshade-colormap/Relief-combine-05.jpg" decoding="async" width="700" height="532" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/gdal-hillshade-colormap/Relief-combine-05.jpg" class="internal" title="Увеличить"></a></div>Настройка цветового рельефа в QGIS</div></div></div>

Для GDAL результат такого раскрашивания нужно преобразовать в текстовый файл следующего формата, пример:

```
5000 255 255 255
1000 168 112 0
650 198 165 48
400 229 218 97
200 218 229 97
0 112 168 0
```

Где первая цифра - высота, а 2-3-4, ее цвет в RGB. В данном примере, все пиксели от 0 до 200 будут закрашены одним цветом, от 200 до 400 другим и так далее. Сохраним файл под названием ramp.txt

Дальше, выполним команду, которая на основе ЦМР создаст RGB изображение (информация о высотах таким образом будет потеряна, останется только цвет):

```
gdaldem color-relief dem.tif ramp.txt relief.tif
```

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/gdal-hillshade-colormap/Relief-combine-02.jpg" class="image"><img alt="" src="/images/wiki/gdal-hillshade-colormap/Relief-combine-02.jpg" decoding="async" width="700" height="378" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/gdal-hillshade-colormap/Relief-combine-02.jpg" class="internal" title="Увеличить"></a></div>Настройка цветового рельефа в QGIS</div></div></div>

## <a id="Комбинирование"></a>Комбинирование

### <a id=".D0.9C.D0.B5.D1.82.D0.BE.D0.B4_1:_.22.D0.B2_HSV_.D0.B8_.D0.BE.D0.B1.D1.80.D0.B0.D1.82.D0.BD.D0.BE.22"></a><a id="Метод_1:_&quot;в_HSV_и_обратно&quot;"></a>Метод 1: "в HSV и обратно"

Один из методов сложения цветового рельефа и теневой отмывки - преобразование через HSV и обратно. В рамках этого метода, цветовой рельеф из RGB (red-green-blue) преобразуется в HSV (hue-saturation-value), получившаяся компонента V заменяется целиком на теневую отмывку, результирующий HSV преобразуется обратно в RGB.

Осуществить такое преобразование можно с помощью скрипта [hsv_merge.py](http://svn.osgeo.org/gdal/trunk/gdal/swig/python/samples/hsv_merge.py) использующего возможности GDAL (автор: Frank Warmerdam, [подробнее о скрипте](http://fwarmerdam.blogspot.ru/2010/01/hsvmergepy.html)).

Скрипт запускается следующим образом:

```
hsv_merge.py relief.tif shade.tif colour_shade.tif
```

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/gdal-hillshade-colormap/Relief-combine-06.jpg" class="image"><img alt="" src="/images/wiki/gdal-hillshade-colormap/Relief-combine-06.jpg" decoding="async" width="700" height="378" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/gdal-hillshade-colormap/Relief-combine-06.jpg" class="internal" title="Увеличить"></a></div>Результат комбинирования теневой отмывки и цветового рельефа через HSV</div></div></div>

### <a id=".D0.9C.D0.B5.D1.82.D0.BE.D0.B4_2:_.22.D0.9F.D1.80.D0.BE.D0.B7.D1.80.D0.B0.D1.87.D0.BD.D0.BE.D1.81.D1.82.D1.8C_.D0.BA.D0.B0.D0.BA_.D0.B2_.D0.93.D0.98.D0.A1.22"></a><a id="Метод_2:_&quot;Прозрачность_как_в_ГИС&quot;"></a>Метод 2: "Прозрачность как в ГИС"

Как можно видеть результат предыдущего метода и то, что мы получаем в пользовательских ГИС (самая первая иллюстрация) несколько различается. Мы также не можем в предыдущем методе менять прозрачность, чтобы достигнуть необходимого результата.

Чтобы получить точно такой же результат, нужно конвертировать не через HSV, а действовать простым сложением компонент по следующему принципу (подсмотрено на [Stackoverflow](http://stackoverflow.com/questions/8843930/flattening-image-layers), спасибо Дмитрию Барышникову за наводку!):

```
R = r*(1-alpha) + h*alpha
G = g*(1-alpha) + h*alpha
B = b*(1-alpha) + h*alpha
```

Где, r,g,b - каналы исходного изображения, h - растр теневой отмывки, а R,G,B - каналы результирующего изображения, alpha - значение прозрачности от 0 до 1, 0 - верхний растр непрозрачен (нижний, отмывка, просто не будет виден), 1 - верхний растр полностью прозрачен, результат будет идентичен слою теневой отмывки.

Выполнить эти манипуляции можно с помощью скрипта transparent_merge.py (адаптирован автором статьи, [скачать](/programs/python/transparent_merge.zip)), следующим образом:

```
transparent_merge.py -alpha 0.3 relief.tif shade.tif colour_shade.tif
```

Таким образом, синтаксис у скрипта такой же, как и у hsv_merge.py, за исключением добавления параметра alpha, который указывает, сколько прозрачность добавить к цветовому рельефу (relief.tif). Результат будет такой же, как и наложение двух растров в пользовательской ГИС:

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/_shared/Relief-combine-01.jpg" class="image"><img alt="" src="/images/wiki/_shared/Relief-combine-01.jpg" decoding="async" width="700" height="380" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/_shared/Relief-combine-01.jpg" class="internal" title="Увеличить"></a></div>Результат комбинированирования цветового рельефа и теневой отмывки с помощью transparent_merge.py</div></div></div>

### <a id=".D0.9C.D0.B5.D1.82.D0.BE.D0.B4_3:_.22.D0.92.D0.B7.D1.8F.D1.82.D1.8C_.D0.BF.D1.80.D0.BE.D0.B7.D1.80.D0.B0.D1.87.D0.BD.D0.BE.D1.81.D1.82.D1.8C_.D0.B8.D0.B7_RGBA.22"></a><a id="Метод_3:_&quot;Взять_прозрачность_из_RGBA&quot;"></a>Метод 3: "Взять прозрачность из RGBA"

Исследование исходников hsv_merge.py показывает, что в качестве исходного растра может использовать не только RGB, но и RGBA, т.е. растр с заданной прозрачностью. Хотя это похоже на то, что нам нужно, на самом деле это не оно, так как никакого учета канала прозрачности при цветовой трансформации не происходит, а канал прозрачности (альфа-канал) просто переносится с исходного изображения на результат перевода через HSV и обратно.

Чтобы воспользоваться этим методов, нужно сначала создать из RGB - RGBA, самый простой способ это сделать (не разобрался как это сделать в GDAL) следующий, нужно просто загрузить растр цветового рельефа в QGIS, задать ему прозрачность и щелкнув правой кнопки мыши по нему выбрать "Сохранить как" и далее "Rendered image". Растр сохранится с учетом прозрачности в RGBA.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/gdal-hillshade-colormap/Relief-combine-07.jpg" class="image"><img alt="" src="/images/wiki/gdal-hillshade-colormap/Relief-combine-07.jpg" decoding="async" width="700" height="380" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/gdal-hillshade-colormap/Relief-combine-07.jpg" class="internal" title="Увеличить"></a></div>Результат hsv_merge.py с RGBA растром на входе (30% прозрачности)</div></div></div>

## <a id="Вспомогательные_операции"></a>Вспомогательные операции

Часто встречающиеся задачи по доделке результата - обрезка по контуру и создание альфа-канала.

Обрезка по существующему сложному (необязательно прямоугольному контуру) может быть выполнена с помощью следующей команды:

```
gdalwarp -dstnodata 255 -cutline clip.shp -crop_to_cutline colour_shade.tif colour_shade_clip.tif
```

Создать и назначить определенное значение альфа-каналу можно с помощью следующей команды:

```
gdalwarp -dstalpha -srcnodata 255 colour_shade_clip.tif colour_shade_clip_alpha.tif
```

## <a id="Ссылки"></a>Ссылки

- [A workflow for creating beautiful relief shaded dems using GDAL](http://linfiniti.com/2010/12/a-workflow-for-creating-beautiful-relief-shaded-dems-using-gdal/)
- [Working with terrain data](http://mapbox.com/tilemill/docs/guides/terrain-data/)
