---
title: 'Краткое описание GRASS Graphical Modeler'
ann: 'Описание расширения GRASS для визуального моделирования и материалы для самостоятельной работы'
created: 2012-06-24
authors:
  - name: 'Владимир Наумов'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=10556'
forumThread: 11196
---

[GRASS Graphical Modeler](http://grass.osgeo.org/wiki/WxGUI_Modeler) - это расширение GRASS, которое позволяет пользователю создавать, редактировать, управлять и выполнять моделями геопространственного анализа. GRASS Graphical Modeler написана командой разработчиков GRASS. Документация была создана [Мартином Ланда](http://geo.fsv.cvut.cz/~landa/). Начиная с версии GRASS 6.4.2 это расширение включено в программу по умолчанию, отдельная установка не требуется.

На момент написания статьи расширение находилось в стадии разработки.

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Введение](#Введение)
- [2 Задача](#Задача)
  - [2.1 Цель](#Цель)
  - [2.2 Инструменты и данные](#Инструменты_и_данные)
- [3 Алгоритм действий](#Алгоритм_действий)
  - [3.1 Добавляем команды](#Добавляем_команды)
  - [3.2 Задаём переменные](#Задаём_переменные)
  - [3.3 Реорганизуем блок-схему](#Реорганизуем_блок-схему)
  - [3.4 Проверяем и запускаем модель](#Проверяем_и_запускаем_модель)
- [4 Экспорт в Python](#Экспорт_в_Python)
- [5 Выводы](#Выводы)
- [6 Ссылки](#Ссылки)

## <a id="Введение"></a>Введение

Расширение wxGUI Modeler в некоторой степени напоминает [ArcGIS ModelBuilder](http://help.arcgis.com/en/arcgisdesktop/10.0/help/index.html#//002w00000001000000), который в свою очередь, похож на [ERDAS IMAGINE Spatial Modeler](http://en.wikipedia.org/wiki/ERDAS_IMAGINE#ERDAS_IMAGINE_Spatial_Modeler). Согласно Википедии, Spatial Modeler впервые появилась в 1993 году. После этого в 2004 году ESRI (Environmental Systems Research Institute) создали собственный инструмент под названием ModelBuilder, [сообщает Википедия](http://en.wikipedia.org/wiki/ERDAS_IMAGINE#ERDAS_IMAGINE_Spatial_Modeler).

Расширение позволяет выполнять следующее:

- задавать действия (команды GRASS);
- задавать входящие данные (растровые, векторные и 3D-растровые);
- устанавливать связи между действиями и входными данными;
- задавать циклы и условия выполнения;
- проверять модель на работоспособность;
- запускать модель;
- сохранять настройки модели в файл (\*.gxm);
- экспортировать модель в скрипт на Python'е;
- экспортировать концептуальную модель в изображение (поддерживаемые форматы: PNG, BMP, GIF, JPG, PCX, PNM, TIF, XPM).

[![Главное окно расширения GRASS wxGUI Modeler](/images/wiki/grass-modeller/Grass_modeler_toolbar.png)](/images/wiki/grass-modeller/Grass_modeler_toolbar.png "Главное окно расширения GRASS wxGUI Modeler")

Работа расширения GRASS wxGUI Modeler рассматривается на примере создания серии композитных изображений по данным LANDSAT 7. Если неохота искать и качать сцены с сайта [USGS](http://earthexplorer.usgs.gov/), то можно потренироваться на [доступных данных](/data/samples/lt51700282007141mor00.7z) на этом сайте.

## <a id="Задача"></a>Задача

Часто нужно сделать композитные изображения различных каналов LANDSAT. Обычно этот процесс разделён на несколько этапов:

1. Импорт растров в GRASS (модуль r.in.gdal);
2. Атмосферная коррекция для устранения влияния атмосферы (модуль i.landsat.toar);
3. Автоматическое улучшение цветовой карты (модуль i.landsat.rgb);
4. Создание композитного изображения (модуль r.composite).

### <a id="Цель"></a>Цель

Автоматически создавать скорректированные по атмосфере, композитные изображения следующих комбинаций каналов: 321, 453, 543, 742, 745, 754.

### <a id="Инструменты_и_данные"></a>Инструменты и данные

- Операционная система Ubuntu 11.10
- GRASS 7.0.svn50461 (2012)
- Любой набор снимков LANDSAT (сенсор ETM+)

## <a id="Алгоритм_действий"></a>Алгоритм действий

Предположим, что растры уже импортированы в GRASS, район GRASS установлен корректно и метод, используемый при атмосферной коррекции - "uncorrected".

1. Переименовать растры по шаблону B.\* Например, ххххххххххххххх_B10 → B.1 (можно воспользоваться [скриптом](http://grass.osgeo.org/wiki/LANDSAT#Hint:_Minimal_disk_space_copies) для переименования);
2. Запустить расширение через меню File → Graphical Modeler или кликая на иконку [![Modeler icon](/images/wiki/grass-modeller/Modeler-icon.png)](/images/wiki/grass-modeller/Modeler-icon.png "Modeler icon")
3. Добавить команды, необходимые для решения поставленной задачи

<dl><dd><dl><dd><ul><li>i.landsat.toar -t --overwrite --verbose input_prefix=B. output_prefix=toar. metfile=%metfile sensor=tm7 method=uncorrected percent=0.01 pixel=1000 sat_zenith=8.2000 rayleigh=0.0</li>
<li>i.landsat.rgb --verbose red=toar.3 green=toar.2 blue=toar.1 strength=98</li>
<li>r.composite --overwrite --verbose red=toar.3 green=toar.2 blue=toar.1 levels=32 output=321</li>
<li>i.landsat.rgb --verbose red=toar.4 green=toar.5 blue=toar.3 strength=98</li>
<li>r.composite --overwrite --verbose red=toar.4 green=toar.5 blue=toar.3 levels=32 output=453</li>
<li>i.landsat.rgb --verbose red=toar.5 green=toar.4 blue=toar.3 strength=98</li>
<li>r.composite --overwrite --verbose red=toar.5 green=toar.4 blue=toar.3 levels=32 output=543</li>
<li>i.landsat.rgb --verbose red=toar.7 green=toar.4 blue=toar.2 strength=98</li>
<li>r.composite --overwrite --verbose red=toar.7 green=toar.4 blue=toar.2 levels=32 output=742</li>
<li>i.landsat.rgb --verbose red=toar.7 green=toar.4 blue=toar.5 strength=98</li>
<li>r.composite --overwrite --verbose red=toar.7 green=toar.4 blue=toar.5 levels=32 output=745</li>
<li>i.landsat.rgb --verbose red=toar.7 green=toar.5 blue=toar.4 strength=98</li>
<li>r.composite --overwrite --verbose red=toar.7 green=toar.5 blue=toar.4 levels=32 output=754</li></ul></dd></dl></dd></dl>

1. Задать переменные (в нашем случае она одна - %metfile)
2. Проверить модель на работоспособность
3. Запустить модель

### <a id="Добавляем_команды"></a>Добавляем команды

Прежде всего, следует начать с добавления новых команд (меню Model -\> Add command).

[![Диалоговое окно Add command в GRASS wxGUI Modeler](/images/wiki/grass-modeller/Adding_new_module.png)](/images/wiki/grass-modeller/Adding_new_module.png "Диалоговое окно Add command в GRASS wxGUI Modeler")

### <a id="Задаём_переменные"></a>Задаём переменные

Переменные задаются знаком %, т.е. переменная *%metfile* обозначает название заголовока файла (.met / MTL.txt) для сенсоров Landsat ETM + или TM5. Переменные могут быть следующих типов: строковые, целые числа, числа с плавающей точкой, векторные, растровые, набор данных или путь к файлу. Все переменные, используемые в модели, должны быть добавлены на вкладке Variables.

<div class="thumb tnone"><div class="thumbinner" style="width:902px;"><a href="/images/wiki/grass-modeller/Modeler_variables.png" class="image"><img alt="" src="/images/wiki/grass-modeller/Modeler_variables.png" decoding="async" width="900" height="498" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass-modeller/Modeler_variables.png" class="internal" title="Увеличить"></a></div>Вкладка Variables, позволяющая управлять переменными в GRASS Graphical Modeler</div></div></div>

Таким образом, первая команда будет выглядеть так:

*i.landsat.toar -t –overwrite –verbose input_prefix=B. output_prefix=toar. metfile=%metfile sensor=tm7 method=uncorrected percent=0.01 pixel=1000 sat_zenith=8.2000 rayleigh=0.0*

В результате мы должны получить список команд, которые будут выполнены автоматически при запуске модели.

<div class="thumb tnone"><div class="thumbinner" style="width:902px;"><a href="/images/wiki/grass-modeller/Modeler_items.png" class="image"><img alt="" src="/images/wiki/grass-modeller/Modeler_items.png" decoding="async" width="900" height="498" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass-modeller/Modeler_items.png" class="internal" title="Увеличить"></a></div>Список команд, которые будут выполнены автоматически при запуске модели в wxGUI Modeler</div></div></div>

Если вернуться к вкладке Model, то можно увидеть блок-схему всего процесса.

<div class="thumb tnone"><div class="thumbinner" style="width:902px;"><a href="/images/wiki/grass-modeller/Modeler_model1.png" class="image"><img alt="" src="/images/wiki/grass-modeller/Modeler_model1.png" decoding="async" width="900" height="498" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass-modeller/Modeler_model1.png" class="internal" title="Увеличить"></a></div>Изначальная блок-схема в окне wxGUI Modeler</div></div></div>

### <a id="Реорганизуем_блок-схему"></a>Реорганизуем блок-схему

Я советую реорганизовать схему так, чтобы она выглядела более или менее понятной для тех, кто будет использовать модель позже.

<div class="thumb tnone"><div class="thumbinner" style="width:902px;"><a href="/images/wiki/grass-modeller/Model_image.png" class="image"><img alt="" src="/images/wiki/grass-modeller/Model_image.png" decoding="async" width="900" height="448" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass-modeller/Model_image.png" class="internal" title="Увеличить"></a></div>Блок-схема, приведённая в нормальный вид</div></div></div>

### <a id="Проверяем_и_запускаем_модель"></a>Проверяем и запускаем модель

И наконец, следует проверить модель и запустить её!

[<img alt="Модель в действии" src="/images/wiki/grass-modeller/Model_in_process.png" decoding="async" width="900" height="498">](/images/wiki/grass-modeller/Model_in_process.png "Модель в действии")

## <a id="Экспорт_в_Python"></a>Экспорт в Python

Впоследствии возможно сделать экспорт модели в скрипт Pyhton для более тонкой доработки модели. Вид первоначального скрипта имеет вид:

```python
    #!/usr/bin/env python
    #
    ############################################################################
    #
    # MODULE:       model_atcor7_composite
    #
    # AUTHOR(S):	    Vladimir Naumov
    #
    # PURPOSE:      Script generated by wxGUI Graphical Modeler.
    #
    # DATE:         Tue Jul 24 09:32:51 2012
    #
    #############################################################################

    import sys
    import os
    import atexit

    import grass.script as grass

    def cleanup():
        pass

    def main():
        grass.run_command("i.landsat.toar",
                      flags = 't',
                      overwrite = True,
                      verbose = True,
                      input_prefix = "B.",
                      output_prefix = "toar.",
                      metfile = metfile,
                      sensor = "tm7",
                      method = "uncorrected",
                      percent = 0.01,
                      pixel = 1000,
                      sat_zenith = 8.2000,
                      rayleigh = 0.0)
        grass.run_command("i.landsat.rgb",
                      verbose = True,
                      red = "toar.3",
                      green = "toar.2",
                      blue = "toar.1",
                      strength = 98)
        grass.run_command("r.composite",
                      overwrite = True,
                      verbose = True,
                      red = "toar.3",
                      green = "toar.2",
                      blue = "toar.1",
                      levels = 32,
                      output = "321")
        grass.run_command("i.landsat.rgb",
                      verbose = True,
                      red = "toar.4",
                      green = "toar.5",
                      blue = "toar.3",
                      strength = 98)
        grass.run_command("r.composite",
                      overwrite = True,
                      verbose = True,
                      red = "toar.4",
                      green = "toar.5",
                      blue = "toar.3",
                      levels = 32,
                      output = "453")
        grass.run_command("i.landsat.rgb",
                      verbose = True,
                      red = "toar.5",
                      green = "toar.4",
                      blue = "toar.3",
                      strength = 98)
        grass.run_command("r.composite",
                      overwrite = True,
                      verbose = True,
                      red = "toar.5",
                      green = "toar.4",
                      blue = "toar.3",
                      levels = 32,
                      output = "543")
        grass.run_command("i.landsat.rgb",
                      verbose = True,
                      red = "toar.7",
                      green = "toar.4",
                      blue = "toar.2",
                      strength = 98)
        grass.run_command("r.composite",
                      overwrite = True,
                      verbose = True,
                      red = "toar.7",
                      green = "toar.4",
                      blue = "toar.2",
                      levels = 32,
                      output = "742")
        grass.run_command("i.landsat.rgb",
                      verbose = True,
                      red = "toar.7",
                      green = "toar.4",
                      blue = "toar.5",
                      strength = 98)
        grass.run_command("r.composite",
                      overwrite = True,
                      verbose = True,
                      red = "toar.7",
                      green = "toar.4",
                      blue = "toar.5",
                      levels = 32,
                      output = "745")
        grass.run_command("i.landsat.rgb",
                      verbose = True,
                      red = "toar.7",
                      green = "toar.5",
                      blue = "toar.4",
                      strength = 98)
        rass.run_command("r.composite",
                      overwrite = True,
                      verbose = True,
                      red = "toar.7",
                      green = "toar.5",
                      blue = "toar.4",
                      levels = 32,
                      output = "754")

        return 0

    if __name__ == "__main__":
        options, flags = grass.parser()
        atexit.register(cleanup)
        sys.exit(main())
```

Зная язык программирования [Python](http://www.python.org/), первоначальный скрипт можно привести к более лаконичному виду и использовать его уже в повседневной работе:

```python
#!/usr/bin/env python
   import sys
   import os
   import atexit

   import grass.script as grass

   def cleanup():
       pass

   def main():
        grass.run_command("i.landsat.toar",
                      flags = 't',
                      overwrite = True,
                      verbose = True,
                      input_prefix = "B.",
                      output_prefix = "toar.",
                      metfile = metfile,
                      sensor = "tm7",
                      method = "uncorrected",
                      percent = 0.01,
                      pixel = 1000,
                      sat_zenith = 8.2000,
                      rayleigh = 0.0)
       list = ["321", "453", "543", "742", "745", "754"]
       for band in list:
           grass.run_command("i.landsat.rgb",
                      red="toar."+band[0],
                      green="toar."+band[1],
                      blue="toar."+band[2],
                      strength=98)

           grass.run_command("r.composite",
                      red="toar."+band[0],
                      green="toar."+band[1],
                      blue="toar."+band[2],
                      levels=32,
                      output=band)

        return 0

    if __name__ == "__main__":
        options, flags = grass.parser()
        atexit.register(cleanup)
        sys.exit(main())
```

## <a id="Выводы"></a>Выводы

В результате запуска модели, шесть растров были готовы менее, чем за десять минут.

<div class="thumb tnone"><div class="thumbinner" style="width:902px;"><a href="/images/wiki/grass-modeller/Results_grass_modeler.png" class="image"><img alt="" src="/images/wiki/grass-modeller/Results_grass_modeler.png" decoding="async" width="900" height="506" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/grass-modeller/Results_grass_modeler.png" class="internal" title="Увеличить"></a></div>Коллаж из растров, созданных в результате работы GRASS wxGUI Modeler.</div></div></div>

Время начала запуска: 9:34:16; время окончания работы модели: 9:41:35. Кроме того, помимо собственно композитных изображений были созданы скорректированные по атмосфере растры всех каналов, которые могут быть использованы для дальнейшего анализа.

[Файл](/images/wiki/grass-modeller/L7_toar_composite.zip) модели и скрипт переименования каналов LANDSAT могут быть использованы для самостоятельного запуска модели.

## <a id=".D0.A1.D1.81.D1.8B.D0.BB.D0.BA.D0.B8"></a><a id="Ссылки"></a>Ссылки

Источник: [Vladimir Naumov – Graphical Modeler in GRASS](http://www.vladimir-naumov.name/blog/2012/02/02/graphical-modeler-in-grass/)

[Официальная страница GRASS Graphical Modeler](http://grass.osgeo.org/wiki/WxGUI_Modeler)

[Справка ArcGIS ModelBuilder](http://help.arcgis.com/en/arcgisdesktop/10.0/help/index.html#//002w00000001000000)

[ERDAS IMAGINE Spatial Modeler (википедия)](http://en.wikipedia.org/wiki/ERDAS_IMAGINE#ERDAS_IMAGINE_Spatial_Modeler)

[Файл:L7 toar composite.zip](/images/wiki/grass-modeller/L7_toar_composite.zip "Файл:L7 toar composite.zip")
