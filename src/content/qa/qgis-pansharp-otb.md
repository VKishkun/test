---
title: 'Паншарпенинг в QGIS с использованием Orfeo ToolBox'
created: 2015-04-05
authors:
  - name: 'SS_Rebelious'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=7619'
forumThread: 18913
---

В данной статье рассказывается о том как произвести паншарпенинг в QGIS посредством инструментария Orfeo ToolBox. \[via [Misanthrope's Thoughts](http://ssrebelious.blogspot.ru/2015/01/pansharpening-in-qgis-using-qtb.html)\]

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Введение](#Введение)
- [2 Немного теории](#Немного_теории)
- [3 Паншарпенинг в OTB и QGIS](#Паншарпенинг_в_OTB_и_QGIS)
  - [3.1 Использование утилиты OTB](#Использование_утилиты_OTB)
  - [3.2 Запуск паншарпенинга из QGIS](#Запуск_паншарпенинга_из_QGIS)
  - [3.3 Создание модели](#Создание_модели)
    - [3.3.1 Файл модели](#Файл_модели)
- [4 Заключение](#Заключение)
- [5 Ссылки по теме](#Ссылки_по_теме)

## <a id="Введение"></a>Введение

При работе с данными дистанционного зондирования Земли зачастую приходится решать задачу улучшения снимков с низким разрешением за счёт снимков с высоким. В QGIS нет встроенного инструмента паншарпенинга, но есть возможность подключения инструментов [Orfeo ToolBox](https://www.orfeo-toolbox.org/) (OTB), где они есть.

## <a id="Немного_теории"></a>Немного теории

На удивление сложно найти определение для слова "паншарпенинг". Попробуем сформулировать его своими словами, взяв за основу описание из книги *Шовергердт Р.А. Дистанционное зондирование. Модели и методы обработки изображений - М.: Техносфера, 2010*. (с. 416):

**Паншарпенинг** (от *анг*. Panchromatic sharpening) - это процесс объединения изображений в пространственной области основная задача которого заключается в передаче высокочастотного содержания изображения с высоким разрешением (обычно панхроматического) изображению с низким разрешением (обычно мультиспектральному).

Одним из наиболее простых алгоритмов паншарпенинга является *модуляция высоких частот*. В этом алгоритме для получения улучшенного изображения в канале *PXS* панхроматический снимок *PAN* попиксельно умножается на изображение с низким разрешением *XS*, после чего полученный результат нормируется на низкочастотную компоненту панхроматического снимка *PAN<sub>smooth</sub>* (панхроматический снимок, обработанный сглаживающим фильтром с окном, соответствующим размеру пикселя изображения с низким разрешением):

[![Formula OTB pansharpening.png](/images/wiki/_shared/Formula_OTB_pansharpening.png)](/images/wiki/_shared/Formula_OTB_pansharpening.png)

где i и j - индексы пикселей.

## <a id="Паншарпенинг_в_OTB_и_QGIS"></a>Паншарпенинг в OTB и QGIS

С программной точки зрения процесс паншарпенинга делится на две стадии: 1) подготовительную, во время которой разрешение и экстент мультиспектрального растра приводится в соответствие с экстентом и разрешением панхроматического растра (это необходимо для проведения операций растровой алгебры, вовлекающих оба растра); 2) непосредственно паншарпенинг.

### <a id="Использование_утилиты_OTB"></a>Использование утилиты OTB

OTB по своей сути является набором консольных утилит и приложений. За паншарпенинг отвечает приложение [otbcli_BundleToPerfectSensor](https://www.orfeo-toolbox.org//CookBook/CookBooksu36.html#x57-770004.2.2). Оно совмещает в себе обе стадии, описанные выше, и запускается следующей консольной командой:

```
 otbcli_BundleToPerfectSensor -inp pan_image -inxs xs_image -out output_image
```

где pan_image, xs_image и output_image соответсвенно - пути к панхроматическому, мультиспектральному и результирующему растрам. О дополнительных опциях читайте в документации.

### <a id="Запуск_паншарпенинга_из_QGIS"></a>Запуск паншарпенинга из QGIS

В QGIS инструменты OTB подключаются через модуль Processing. После установки OTB на компьютер зайдите в QGIS в настройки модуля Processing (*Processing -\> Options -\> Providers*) и активируйте интеграцию с OTB ([инструкция](http://docs.qgis.org/2.6/ru/docs/user_manual/processing/3rdParty.html#orfeo-toolbox) на английском):

[![Enable OTB.png](/images/wiki/qgis-pansharp-otb/Enable_OTB.png)](/images/wiki/qgis-pansharp-otb/Enable_OTB.png)

Теперь в *Processing Toolbox* у вас появится набор инструментов *Orfeo Toolbox*. К сожалению, в инструментарий входят только консольные утилиты, но не приложения (то есть модуль otbcli_BundleToPerfectSensor не доступен из QGIS). Поэтому не спешите сразу запускать утилиты паншарпенинга (*Orfeo Toolbox -\> Geomentry -\> [Pansharpening](https://www.orfeo-toolbox.org/CookBook/CookBooksu88.html#x119-4740005.4.9)*), так как здесь требуется, чтобы все входные растры имели идентичный экстент и разрешение, то есть выполняется только вторая стадия. Чтобы выполнить первую - необходимо воспользоваться модулем [*Superimpose sensor*](https://www.orfeo-toolbox.org/CookBook/CookBooksu91.html#x122-5170005.4.12) (*Orfeo Toolbox -\> Geometry -\> Superimpose sensor*).

Модуль *Superimpose sensor* имеет следующие параметры:

- **Reference input** - базовое изображение, к параметрам которого будет приведено обрабатываемое изображение (здесь выбираем панхроматическое).
- **The image to reproject** - изображение, чьи параметры будут приведены к параметрам базового изображения (здесь выбираем мультиспектральное).
- **Default elevation** - средняя высота изображения над эллипсоидом.
- **Spacing of the deformation field** - интервал расстояния поля деформации (coarser deformation field).
- **Interpolation** - тип интерполяции.
- **Available RAM** - ограничение использования оперативной памяти. (Если изменение дефолтного значения [приводит к вылету модуля](https://gis-lab.info/forum/viewtopic.php?f=3&t=18913&p=127347#p127344) - обновите Processing.)
- **Output image** - результирующий растр.

<div class="thumb tnone"><div class="thumbinner" style="width:432px;"><a href="/images/wiki/qgis-pansharp-otb/Superimpose_sensor.png" class="image"><img alt="" src="/images/wiki/qgis-pansharp-otb/Superimpose_sensor.png" decoding="async" width="430" height="499" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis-pansharp-otb/Superimpose_sensor.png" class="internal" title="Увеличить"></a></div>Интерфейс модуля Superimpose sensor</div></div></div>

После трансформации мультиспектрального растра можно переходить непосредственно к паншарпенингу. Модуль [*Pansharpening(rsc)*](https://www.orfeo-toolbox.org/CookBook/CookBooksu91.html#x122-5170005.4.12) имеет следующие параметры:

- **Input PAN image** - панхроматическое изображение высокого разрешения.
- **Input XS image** - мультиспектральное изображение, приведённое к параметрам панхроматического.
- **Algorithm** - алгоритм для паншарпенинга (не изменяется, для использования других алгоритмов (LMVM и Bayesian) используйте соответсвующие модули *Pansharpening(bayes) и Pansharpening(lvmv)*)
- **Available RAM** - ограничение использования оперативной памяти. (Если изменение дефолтного значения [приводит к вылету модуля](https://gis-lab.info/forum/viewtopic.php?f=3&t=18913&p=127347#p127344) - обновите Processing.)
- **Output image** - результирующий растр.

<div class="thumb tnone"><div class="thumbinner" style="width:460px;"><a href="/images/wiki/qgis-pansharp-otb/Pansharp_dialogue.png" class="image"><img alt="" src="/images/wiki/qgis-pansharp-otb/Pansharp_dialogue.png" decoding="async" width="458" height="499" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis-pansharp-otb/Pansharp_dialogue.png" class="internal" title="Увеличить"></a></div>Интерфейс модуля <i>Pansharpening(rsc)</i></div></div></div>

Давайте посмотрим на результат паншарпенинга при помощи указанных модулей.

<div class="thumb tnone"><div class="thumbinner" style="width:1054px;"><a href="/images/wiki/_shared/Initial_panchrome.png" class="image"><img alt="" src="/images/wiki/_shared/Initial_panchrome.png" decoding="async" width="1052" height="700" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/_shared/Initial_panchrome.png" class="internal" title="Увеличить"></a></div>Пахроматический растр с пространственным разрешением 0,5 м</div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:1054px;"><a href="/images/wiki/_shared/Initial_multi.png" class="image"><img alt="" src="/images/wiki/_shared/Initial_multi.png" decoding="async" width="1052" height="700" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/_shared/Initial_multi.png" class="internal" title="Увеличить"></a></div>Мультиспектральный растр с пространственным разрешением 2,0 м</div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:1054px;"><a href="/images/wiki/_shared/OTB_pansharp_result.png" class="image"><img alt="" src="/images/wiki/_shared/OTB_pansharp_result.png" decoding="async" width="1052" height="700" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/_shared/OTB_pansharp_result.png" class="internal" title="Увеличить"></a></div>Мультиспектральный растр после паншарпенинга при помощи OTB</div></div></div>

Результат выглядит довольно неплохо, и что немаловажно, был получен очень бытро - *OTB* использует многопоточную обработку и задействует все ядра вашего процессора.

### <a id="Создание_модели"></a>Создание модели

Согласитесь, гораздо удобнее было бы обойтись без промежуточных операций и растров. Этого можно добиться путём [создания соответствующей модели для Processing Toolbox](/qa/sextante-qgis/#.D0.9F.D0.BE.D1.81.D1.82.D1.80.D0.BE.D0.B8.D1.82.D0.B5.D0.BB.D1.8C_.D0.BC.D0.BE.D0.B4.D0.B5.D0.BB.D0.B5.D0.B9_.28Modeler.29). В качестве входных параметров модели следует использовать панхроматический и мультиспектральный растры. Последний сначала подготавливается при помощи *Superimpose sensor*, а затем обрабатывается при помощи *Pansharpening(rsc)*.

<div class="thumb tnone"><div class="thumbinner" style="width:877px;"><a href="/images/wiki/qgis-pansharp-otb/Model_pansharp_OTB.png" class="image"><img alt="" src="/images/wiki/qgis-pansharp-otb/Model_pansharp_OTB.png" decoding="async" width="875" height="550" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis-pansharp-otb/Model_pansharp_OTB.png" class="internal" title="Увеличить"></a></div>Модель паншарпенига</div></div></div>

Интерфейс модели будет выглядеть следующим образом:

- **High resolution panchrome raster** - панхроматическое изображение высокого разрешения.
- **Low resolution raster** - мультиспектральное изображение низкого разрешения.
- **pansharpened OTB** - результирующий растр.

<div class="thumb tnone"><div class="thumbinner" style="width:470px;"><a href="/images/wiki/qgis-pansharp-otb/Pansharp_model_dialogue.png" class="image"><img alt="" src="/images/wiki/qgis-pansharp-otb/Pansharp_model_dialogue.png" decoding="async" width="468" height="394" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/qgis-pansharp-otb/Pansharp_model_dialogue.png" class="internal" title="Увеличить"></a></div>Интерфейс модели паншарпенига</div></div></div>

#### <a id="Файл_модели"></a>Файл модели

Вы можете скачать модель в виде текстового файла [отсюда](/images/wiki/qgis-pansharp-otb/Pansharpening_OTBl.zip). Архив необходимо распаковать в папку ".../.qgis2/processing/models/". После этого она появится у вас в списке моделей Processing toolbox (необходим рестарт QGIS).

## <a id="Заключение"></a>Заключение

В данной статье был рассмотрен процесс паншарпенинга изображений при помощи инструментов OTB, запускаемых при помощи модуля Processing в QGIS. OTB позволяет получить качественный и быстрый (благодаря многопоточной обработке) результат. Для паншарпенинга в QGIS удобнее всего создать соответствующую модель при помощи Model Builder, чтобы избежать проволочек, связанных с промежуточными файлами.

## <a id="Ссылки_по_теме"></a>Ссылки по теме

[Паншарпенинг при помощи R](/qa/pansharp-r/)

[Паншарпенинг в ERDAS](/qa/pan-sharpening-erdas/)

[Обработка и интерпретация данных Landsat 8 (OLI) средствами GRASS GIS 7 \[раздел Паншарпенинг в GRASS](/qa/grass7-landsat8-processing/#.D0.9F.D0.B0.D0.BD.D1.88.D0.B0.D1.80.D0.BF.D0.B5.D0.BD.D0.B8.D0.BD.D0.B3)\]

[Геопроцессинг с SEXTANTE для QGIS](/qa/sextante-qgis/)
