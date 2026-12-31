---
title: 'Классификация космического снимка с обучением с помощью QGIS и GRASS'
ann: 'В статье рассматривается алгоритм классификации с обучением в ГИС GRASS с использованием графического интерфейса QGIS (модуль GRASS) и командной строки GRASS.'
created: 2013-02-19
authors:
  - name: 'Илья Филиппов'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=7430'
  - name: 'Артем Ючименко'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=14375'
forumThread: 12443
---

Работа в GRASS ГИС возможна через [командную строку](/qa/grass-intro/), через [собственный графический интерфейс](/qa/grass-intro-gui/) или из внешних сред, таких как Python и R. В данной статье будет использован модуль GRASS для QGIS позволяющий одновременно задействовать аналитическую мощь GRASS, а также продвинутые возможности интерактивного редактирования и визуализации QGIS.

Особенностям различных алгоритмов классификации в GRASS будет посвящена отдельная статья, а в вданной инструкции мы разберем по шагам алгоритм использования связки модулей [i.gensigset](http://grass.osgeo.org/grass64/manuals/i.gensigset.html) и [i.smap](http://grass.osgeo.org/grass64/manuals/i.smap.html).

Модуль [i.gensigset](http://grass.osgeo.org/grass64/manuals/i.gensigset.html) рассчитывает сигнатуры с учетом спектральной яркости пикселей, а модуль [i.smap](http://grass.osgeo.org/grass64/manuals/i.smap.html) производит сегментацию изображения с учетом того, что расположенные рядом пиксели с большой степенью вероятности имеют один и тот же класс. В результате мы получаем классификацию с меньшим количеством шумов и большими однородными областями занятыми одним классом.

Алгоритм классификации с обучением включает следующие шаги:

- создание обучающего слоя
- импорт данных (исходного растра, обучающего слоя) в GRASS
- собственно классификация
- в качестве необязательных шагов могут быть выполнены фильтрация шумов классификации и векторизация.

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Визуализация космического снимка](#Визуализация_космического_снимка)
- [2 Создание слоя эталонов](#Создание_слоя_эталонов)
- [3 Импорт данных в модуль GRASS](#Импорт_данных_в_модуль_GRASS)
  - [3.1 Импорт и настройка растра](#Импорт_и_настройка_растра)
  - [3.2 Импорт векторного слоя](#Импорт_векторного_слоя)
- [4 Классификация космического снимка](#Классификация_космического_снимка)
- [5 Постобработка классифицированного снимка](#Постобработка_классифицированного_снимка)
- [6 Экспорт результатов классификации из GRASS](#Экспорт_результатов_классификации_из_GRASS)
- [7 Ссылки](#Ссылки)

## <a id="Визуализация_космического_снимка"></a>Визуализация космического снимка

Рассмотрим алгоритм управляемой классификации на примере космического снимка Landsat-5 окрестностей города Ханты-Мансийска (рис. 1). На первом шаге необходимо визуализировать космический снимок таким образом, чтобы хорошо различались объекты, которые мы хотим классифицировать. Для сборки и визуализации космического снимка можно использовать инструментарий QGIS ([подробнее о сборке снимков в QGIS](/qa/qgis-landsat-merge/)). В случае классификации растительного покрова, лучше использовать инфракрасный диапазон, например, для Landsat часто используют сочетание 4, 5 и 3- го каналов ([подробнее о комбинациях каналов Landsat](/qa/landsat-bandcomb/)). Для классификации мы будем использовать все слои Landsat, кроме термального (т.е. 1, 2, 3, 4, 5 и 7).

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/grass-ismap/%D0%9E%D0%BA%D1%80%D0%B5%D1%81%D1%82%D0%BD%D0%BE%D1%81%D1%82%D0%B8_%D0%B3._%D0%A5%D0%B0%D0%BD%D1%82%D1%8B-%D0%9C%D0%B0%D0%BD%D1%81%D0%B8%D0%B9%D1%81%D0%BA%D0%B0.PNG" class="image"><img alt="" src="/images/wiki/grass-ismap/%D0%9E%D0%BA%D1%80%D0%B5%D1%81%D1%82%D0%BD%D0%BE%D1%81%D1%82%D0%B8_%D0%B3._%D0%A5%D0%B0%D0%BD%D1%82%D1%8B-%D0%9C%D0%B0%D0%BD%D1%81%D0%B8%D0%B9%D1%81%D0%BA%D0%B0.PNG" decoding="async" width="700" height="408" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass-ismap/%D0%9E%D0%BA%D1%80%D0%B5%D1%81%D1%82%D0%BD%D0%BE%D1%81%D1%82%D0%B8_%D0%B3._%D0%A5%D0%B0%D0%BD%D1%82%D1%8B-%D0%9C%D0%B0%D0%BD%D1%81%D0%B8%D0%B9%D1%81%D0%BA%D0%B0.PNG" class="internal" title="Увеличить"></a></div>Рис. 1. Окрестности г. Ханты-Мансийска. Съемка Landsat-5 за 23 июля 2007 года, комбинация каналов 4-5-3</div></div></div>

## <a id="Создание_слоя_эталонов"></a>Создание слоя эталонов

В QGIS создадим новый полигональный слой с именем signature. В данном слое необходимо создать целочисленную атрибутивную колонку, в нашем случае, это будет колонка type_num, в которую мы будем записывать численный код класса объектов ([Подробнее о создании и редактировании векторных слоев в QGIS](/qa/qgis-vector/)).

<span style="color:red"><b>ВАЖНО:</b></span> создаваемый слой должен быть в той же проекции, что и снимок.

Отредактируем слой эталонов, оцифровывая полигоны в центре характерных выделов. При оцифровке следует придерживаться двух правил:

- **Правило 1**. Оцифровываемый полигон по возможности должен захватывать только пикселы относящиеся к одному классу. Если вы оцифровываете эталонный полигон для леса, то в него не должно входить посторонних пикселов, не относящихся к лесу.

- **Правило 2**. Задавайте полигоны как можно большей площади, чтобы охватить как можно больше вариаций в пределах одного класса, не забывая при этом про **Правило 1**.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/grass-ismap/%D0%9F%D1%80%D0%B8%D0%BC%D0%B5%D1%80_%D0%BE%D1%86%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%BA%D0%B8_%D1%8D%D1%82%D0%B0%D0%BB%D0%BE%D0%BD%D0%BE%D0%B2.PNG" class="image"><img alt="" src="/images/wiki/grass-ismap/%D0%9F%D1%80%D0%B8%D0%BC%D0%B5%D1%80_%D0%BE%D1%86%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%BA%D0%B8_%D1%8D%D1%82%D0%B0%D0%BB%D0%BE%D0%BD%D0%BE%D0%B2.PNG" decoding="async" width="700" height="567" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass-ismap/%D0%9F%D1%80%D0%B8%D0%BC%D0%B5%D1%80_%D0%BE%D1%86%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%BA%D0%B8_%D1%8D%D1%82%D0%B0%D0%BB%D0%BE%D0%BD%D0%BE%D0%B2.PNG" class="internal" title="Увеличить"></a></div>Рис. 2. Пример оцифровки эталонов с заполнением атрибутивной таблицы</div></div></div>

## <a id="Импорт_данных_в_модуль_GRASS"></a>Импорт данных в модуль GRASS

Для импорта данных необходимо создать новый набор данных GRASS, сделаем это с помощью графического интерфейса модуля GRASS для QGIS:

1. создадим новый набор GRASS с помощью кнопки [<img alt="Кнопка11.PNG" src="/images/wiki/grass-ismap/%D0%9A%D0%BD%D0%BE%D0%BF%D0%BA%D0%B011.PNG" decoding="async" width="22" height="18">](/images/wiki/grass-ismap/%D0%9A%D0%BD%D0%BE%D0%BF%D0%BA%D0%B011.PNG) на панели инструментов модуля GRASS.
2. создадим новый район.
3. зададим району проекцию, соответствующую проекции снимка.
4. создадим новый район.

<span style="color:red"><b>ВАЖНО:</b></span> Особо следует отметить, что проекция создаваемого района должна соответствовать проекции снимка и, соответственно, слоя эталонов. Охват района можно отредактировать позже.

После появления сообщения об успешном создании нового набора, запустим инструменты GRASS (кнопка [<img alt="Кнопка1.PNG" src="/images/wiki/grass-ismap/%D0%9A%D0%BD%D0%BE%D0%BF%D0%BA%D0%B01.PNG" decoding="async" width="22" height="22">](/images/wiki/grass-ismap/%D0%9A%D0%BD%D0%BE%D0%BF%D0%BA%D0%B01.PNG)).

### <a id="Импорт_и_настройка_растра"></a>Импорт и настройка растра

В появившемся окне выбираем вкладку «Список модулей» и находим модуль **in.gdal.qgis** который импортирует в GRASS загруженные в проект QGIS растровые слои. Облегчить поиск среди множества модулей поможет фильтр: введем r.in – отобразятся различные инструменты для импорта растровых данных в GRASS.

<div class="thumb tnone"><div class="thumbinner" style="width:369px;"><a href="/images/wiki/grass-ismap/Dialogovoe_okno.PNG" class="image"><img alt="" src="/images/wiki/grass-ismap/Dialogovoe_okno.PNG" decoding="async" width="367" height="388" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass-ismap/Dialogovoe_okno.PNG" class="internal" title="Увеличить"></a></div>Рис. 3. Диалоговое окно выбора модулей GRASS</div></div></div>

С помощью инструмента **r.in.gdal.qgis** можно импортировать в GRASS растр, который предстоит классифицировать.

<div class="thumb tnone"><div class="thumbinner" style="width:360px;"><a href="/images/wiki/grass-ismap/%D0%94%D0%B8%D0%B0%D0%BB%D0%BE%D0%B3%D0%BE%D0%B2%D0%BE%D0%B5_%D0%BE%D0%BA%D0%BD%D0%BE_r.in.gdal.qgis1.png" class="image"><img alt="" src="/images/wiki/grass-ismap/%D0%94%D0%B8%D0%B0%D0%BB%D0%BE%D0%B3%D0%BE%D0%B2%D0%BE%D0%B5_%D0%BE%D0%BA%D0%BD%D0%BE_r.in.gdal.qgis1.png" decoding="async" width="358" height="544" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass-ismap/%D0%94%D0%B8%D0%B0%D0%BB%D0%BE%D0%B3%D0%BE%D0%B2%D0%BE%D0%B5_%D0%BE%D0%BA%D0%BD%D0%BE_r.in.gdal.qgis1.png" class="internal" title="Увеличить"></a></div>Рис. 4. Диалоговое окно r.in.gdal.qgis</div></div></div>

После импорта растра в GRASS он представляет собой отдельные слои: raster.1,raster.2,raster.3, в этом можно убедиться, посмотрев на хранящиеся в наборе GRASS растры на вкладке «браузер» инструментов GRASS.

Объединим эти слои в один многоканальный растр, для этого в окне инструментов GRASS выбрав вкладку «Дерево модулей» и запускаем командную строку GRASS «shell – Оболочка GRASS» и выполняем следующую команду:

```
i.group group=raster subgroup=raster input=raster.1,raster.2,raster.3,raster.4,raster.5,raster.6
```

Данная команда с использованием модуля [i.group](http://grass.osgeo.org/grass64/manuals/i.group.html) группирует 6 каналов Landsat в группу и подгруппу под названием raster.

Подгоняем регион GRASS к размерам одного из слоев импортированного растра и устанавливаем пространственное разрешение. Для этого выполним команду:

```
g.region rast=raster.1
```

Данная операция необходима, чтобы выходной классифицированный растр имел тоже пространственное разрешение и тот же охват, что и исходный снимок ([подробнее о модуле g.region](http://grass.osgeo.org/grass64/manuals/g.region.html)). Посмотреть параметры региона (охват, проекцию, пространственное разрешение и т.д. можно с помощью команды:

```
g.region –p
```

Примечание: Флаг –p команды g.region выводит на экран параметры региона.

### <a id="Импорт_векторного_слоя"></a>Импорт векторного слоя

С помощью инструмента **v.in.ogr.qgis** из списка модулей инструментов GRASS импортируем слой эталонов с заданным именем, например sig.

Для работы со слоем эталонов в GRASS его необходимо преобразовать в растровый вид, для этого в командной строке GRASS выполним:

```
v.to.rast in=sig out=sig use=attr col=type_num
```

расшифруем параметры команды v.to.rast:

- **in** = название исходного векторного слоя эталонов
- **out** = название растеризованного слоя эталонов
- **use** = чтение значений из атрибутивной колонки **attr** исходного векторного слоя
- **col** = название колонки куда мы вносили численный код класса (type_num)([подробнее о модуле v.to.rast](http://grass.osgeo.org/grass64/manuals/v.to.rast.html)).

## <a id="Классификация_космического_снимка"></a>Классификация космического снимка

Классификация растров в GRASS состоит из 2-х этапов: расчета первичной статистики и собственно классификации. Модуль [i.gensigset](http://grass.osgeo.org/grass64/manuals/i.gensigset.html) производит расчет спектральной статистики по космическому снимку внутри эталонных полигонов, создавая так называемый файл сигнатур (положения классов в многомерном пространстве спектральных характеристик снимка) для классификации с использованием модуля [i.smap](http://grass.osgeo.org/grass64/manuals/i.smap.html).

Для расчета первичной статистики выполним:

```
i.gensigset group=raster subgroup=raster sig=statistics training=sig maxsig=10
```

Где:

- **training** — имя растрового обучающего слоя
- **group** — имя входной группы растров
- **subgroup** — имя входной подгруппы растров
- **sig** — имя выходного файла сигнатур
- **maxsig** — необязательный параметр, максимальное число субсигнатур для каждого класса (по умолчанию: 10). Увеличение количества субсигнатур позволяет в некоторых случаях повысить качество классификации: например когда внутри класса присутствует большой разброс значений спектральной яркости.

Теперь произведем собственно классификацию с обучением, результатом ее является растровый слой классификации «*classification*»:

```
i.smap group=raster subgroup=raster sig=statistics blocksize=128 out=classification
```

*Примечание*: **blocksize** - дополнительный параметр, задающий размер блока матрицы для анализа смежных пикселей (по умолчанию: 128). Увеличения блока матрицы приводит к увеличению однородных (относящихся к одному классу) областей, но и, соответственно, к увеличению минимально картируемой единицы.

Можно окрасить выходной классифицированный растр, например в цветовом диапазоне red-yellow-blue с помощью модуля [r.colors](http://grass.osgeo.org/grass64/manuals/r.colors.html):

```
r.colors classification color=ryb
```

Загрузить классифицированный растр в проект QGIS можно с помощью кнопки [<img alt="Кнопка2.PNG" src="/images/wiki/grass-ismap/%D0%9A%D0%BD%D0%BE%D0%BF%D0%BA%D0%B02.PNG" decoding="async" width="22" height="22">](/images/wiki/grass-ismap/%D0%9A%D0%BD%D0%BE%D0%BF%D0%BA%D0%B02.PNG). При сравнении полученной первичной классификации со снимком мы можем найти места несоответствия классов классификации и ландшафтов. Эту проблему можно решить, увеличив количество эталонов для «проблемных» классов, размещая их в местах отнесенных не к тому классу. Можно задавать сколь угодно много эталонов для каждого класса объектов, увеличивая точность классификации до тех пор, пока ее точность не станет нас удовлетворять. Оценке точности классификации посвящена [отдельная статья](/qa/error-matrix/).

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/grass-ismap/Rezultat_classifikacyi.PNG" class="image"><img alt="" src="/images/wiki/grass-ismap/Rezultat_classifikacyi.PNG" decoding="async" width="700" height="440" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass-ismap/Rezultat_classifikacyi.PNG" class="internal" title="Увеличить"></a></div>Рис. 5. Результат классификации</div></div></div>

## <a id="Постобработка_классифицированного_снимка"></a>Постобработка классифицированного снимка

Постобработка является необязательным этапом классификации и может заключаться в фильтрации шумов или автоматической векторизации полученных результатов.

Для фильтрации шумов выполним:

```
r.neighbors input=classification output=classification_mode7 method=mode size=7
```

Это модальный фильтр (method=mode) из набора фильтров модуля [r.neighbors](http://grass.osgeo.org/grass64/manuals/r.neighbors.html) с размером скользящего окна равным 7 пикселям.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/grass-ismap/Raschyot_mody_s_oknom_1_piceley.PNG" class="image"><img alt="" src="/images/wiki/grass-ismap/Raschyot_mody_s_oknom_1_piceley.PNG" decoding="async" width="700" height="439" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass-ismap/Raschyot_mody_s_oknom_1_piceley.PNG" class="internal" title="Увеличить"></a></div>Рис. 6. Результат расчета моды с окном в 7 пикселей</div></div></div>

В заключение можно векторизовать отфильтрованный результат:

```
r.to.vect -s input=classification_mode7 output=classification_mode7 feature=area
```

Расшифруем использованные параметры для модуля [r.to.vect](http://grass.osgeo.org/grass64/manuals/r.to.vect.html):

- `-s` (smooth) флажок, сглаживающий ребра результирующих полигонов
- `input` - имя входного файла
- `output` - имя выходного файла
- `feature=area` – определение типа выходного векторного слоя -полигон.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/grass-ismap/Rezultat_vectorizacyi.PNG" class="image"><img alt="" src="/images/wiki/grass-ismap/Rezultat_vectorizacyi.PNG" decoding="async" width="700" height="410" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass-ismap/Rezultat_vectorizacyi.PNG" class="internal" title="Увеличить"></a></div>Рис. 7. Результат векторизации классифицированного растра после применения модального фильтра</div></div></div>

## <a id="Экспорт_результатов_классификации_из_GRASS"></a>Экспорт результатов классификации из GRASS

Загрузить полученный векторизованный слой классификации из GRASS в QGIS можно с помощью кнопки [<img alt="Кнопка4.PNG" src="/images/wiki/grass-ismap/%D0%9A%D0%BD%D0%BE%D0%BF%D0%BA%D0%B04.PNG" decoding="async" width="22" height="22">](/images/wiki/grass-ismap/%D0%9A%D0%BD%D0%BE%D0%BF%D0%BA%D0%B04.PNG) панели инструментов GRASS. Далее, чтобы экспортировать слой из базы данных GRASS как шейп, в менеджере слоев, правым щелчком мыши щелкаем по загруженному в QGIS слою векторизованной классификации и выбираем пункт сохранить как шейп-файл. В разрабатываемой версии QGIS 1.9.0 master аналогичным образом можно сохранять и растровые слои.

Также для экспорта результатов можно воспользоваться стандартными модулями GRASS: [v.out.ogr](http://grass.osgeo.org/grass64/manuals/v.out.ogr.html) (для векторных слоев) и [r.out.gdal](http://grass.osgeo.org/grass64/manuals/r.out.gdal.html) (для растров) которые можно использовать как из командной строки, так и через графический интерфейс модуля GRASS для QGIS.

## <a id="Ссылки"></a>Ссылки

- [Начало работы с GRASS для Windows используя командную строку](/qa/grass-intro/)
- [Начало работы с GRASS через графический интерфейс wxPython](/qa/grass-intro-gui/)
- [GRASS-Wiki: Классификация изображений в GRASS](http://grasswiki.osgeo.org/wiki/Image_classification)
- [Как собрать и показать снимок Landsat из отдельных каналов в QGIS](/qa/qgis-landsat-merge/)
- [Интерпретация комбинаций каналов данных Landsat TM / ETM+](/qa/landsat-bandcomb/)
- [Создание и редактирование векторных слоев средствами QGIS](/qa/qgis-vector/)
- [Матрица ошибок и расчет показателей точности тематических карт](/qa/error-matrix/)
