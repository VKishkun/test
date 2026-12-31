---
title: 'Обзор свободной геотектонической ГИС GPLates'
ann: 'Обзор специализированной ГИС GPLates, предназначенной для визуализации и анализа геотектонических моделей'
created: 2014-07-02
authors:
  - name: 'Variant'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=8512'
forumThread: 16870
---

## <a id="Общие_сведения"></a>Общие сведения

**Лицензия:** GPL 2

**Поддерживаемые операционные системы:** Windows, Linux, MacOS X

**Официальная страница проекта:** <http://www.gplates.org/>

**Актуальная версия:** 1.4 (дата выхода - 18.04.2014)

<div class="thumb tnone"><div class="thumbinner" style="width:730px;"><a href="/images/wiki/gplates-overview/MainWindow-ReconstructingRasters-BlueMarble.png" class="image"><img alt="" src="/images/wiki/gplates-overview/MainWindow-ReconstructingRasters-BlueMarble.png" decoding="async" width="728" height="760" class="thumbimage"></a>  <div class="thumbcaption">Общий вид пользовательского интерфейса программы (источник - gplates.org)</div></div></div>

GPlates представляет собой свободную специализированную геоинформационную систему, предназначенную для интерактивной визуализации и анализа геотектонических моделей (в первую очередь - моделей тектоники литосферных плит) и современных пространственных данных (в первую очередь - геолого-геофизических), подготовки палеогеографических карт. Программа сочетает возможности традиционных геоинформационных систем (инструменты пространственного анализа и редактирования пространственных данных, поддержка нескольких проекций с перепроецированием данных на лету, стандартных растровых и векторных форматов) и инструментарий для работы с геотектоническими реконструкциями. Ключевой особенностью системы является поддержка не только традиционных статических, но и динамических растровых и векторных данных, а также инструментов для их интерактивной визуализации и анализа. Имеются развитые средства для экспорта растровой и векторной графики и анимаций.

Более подробное описание возможностей текущей версии программы имеется на [странице проекта](http://www.gplates.org/features.html)

Программа активно развивается, крупные релизы публикуются примерно раз в год. Для последних релизов на [специальной странице](http://www.earthbyte.org/Newsletter_index.html) публикуются информационные бюллетени. На странице проекта имеется подробное иллюстрированное [онлайн-руководство](http://www.gplates.org/docs.html), описывающее все основные инструменты программы и типовые пути решения различных задач. Доступны для загрузки различные наборы данных, сопровождаемые аннотацией, иллюстрациями их использования и библиографическими ссылками. Дополнительную информацию о различных аспектах использования программы можно найти на [страницах](https://tectonicwaters.wordpress.com/category/gplates/) независимых Интернет-ресурсов.

Несмотря на активное развитие инструментария программы, для текущей версии характерна стабильность работы, продуманность и удобство пользовательского интерфейса. Производительность программы достаточна для комфортной работы с достаточно объёмными исходными данными, например, детальными растровыми покрытиями планетарного охвата.

GPlates разрабатывается международной командой ученых, профессиональных разработчиков программного обеспечения и аспирантов из следующих организаций:

- Проект EarthByte, являющийся частью программы AuScope в рамках Национальной Стратегии Совместной Исследовательской Инфраструктуры (NCRIS), реализуемого Школой наук о Земле Университета Сиднея (University of Sydney). Руководитель - профессор Dietmar Müller
- Отдел геологических и планетарных наук Калифорнийского технологического института (CalTech). Руководитель - профессор Michael Gurnis
- Центр Геодинамики Норвежской Геологической службы (Norwegian Geological Survey). Руководитель - профессор Trond Torsvik

## <a id="Использование_программы"></a>Использование программы

Помимо решения образовательных и исследовательских задач, одним из основных назначений программы является подготовка научной графики, иллюстрирующей геотектоничекие процессы или требующей использования палеогеографической основы([1](http://www.nature.com/nature/journal/v479/n7373/fig_tab/nature10566_F1.html), [2](http://www.nature.com/ngeo/journal/v4/n12/fig_tab/ngeo1331_F3.html), [3](http://www.nature.com/srep/2013/130925/srep02752/fig_tab/srep02752_F2.html), [4](http://www.nature.com/nature/journal/v496/n7443/fig_tab/nature12019_ft.html)). Потенциально, программа может быть использована и для других задач, требующих визуализации объектов или динамических процессов регионального или планетарного масштаба. Средства программы позволяют подготовить высококачественную графику, которая может быть использована либо непосредственно в качестве иллюстрирующего материала, либо экспортирована в растровые форматы или .svg и доработана в графическом редакторе.

<div class="thumb tnone"><div class="thumbinner" style="width:728px;"><a href="/images/wiki/gplates-overview/MainWindow-ReconstructingRasters-Gravity.png" class="image"><img alt="" src="/images/wiki/gplates-overview/MainWindow-ReconstructingRasters-Gravity.png" decoding="async" width="726" height="763" class="thumbimage"></a>  <div class="thumbcaption">Совместная визуализация геотектонической модели и современных гравиметрических данных (источник - gplates.org)</div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:752px;"><a href="/images/wiki/gplates-overview/WorldTopoBathyReconstructedInMapViewWithSmallCircle.png" class="image"><img alt="" src="/images/wiki/gplates-overview/WorldTopoBathyReconstructedInMapViewWithSmallCircle.png" decoding="async" width="750" height="731" class="thumbimage"></a>  <div class="thumbcaption">Совместная визуализация геотектонической модели, современных данных дистанционного зондирования Земли и пользовательских построений (источник - gplates.org)</div></div></div>

## <a id="Перспективы_развития"></a>Перспективы развития

В последней версии в качестве экспериментальной опции была добавлена поддержка вертикальных профилей и объёмных тел, в ближайших версиях планируется её доработка и окончательное включение в состав программы, что позволит непосредственно визуализировать подповерхностные объекты и процессы, для визуализации которых в настоящее время требуется применение специализированных [программ](http://www.earthmodels.org/software/terra/tutorial-terra-model-topography-in-paraview). Помимо существенного расширения спектра решаемых задач, в перспективе такое направление развития программы может привести к объединению в единой программной среде инструментария для работы как с геотектоническими, так и с геодинамическими моделями.

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/gplates-overview/Cannon_etal_3D-Vis_AGU2012.png" class="image"><img alt="Cannon etal 3D-Vis AGU2012.png" src="/images/wiki/gplates-overview/Cannon_etal_3D-Vis_AGU2012.png" decoding="async" width="500" height="303" class="thumbimage"></a>  <div class="thumbcaption"></div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/gplates-overview/GPlates_MantleTemperature_cross_section_isovalue_colour.png" class="image"><img alt="GPlates MantleTemperature cross section isovalue colour.png" src="/images/wiki/gplates-overview/GPlates_MantleTemperature_cross_section_isovalue_colour.png" decoding="async" width="500" height="322" class="thumbimage"></a>  <div class="thumbcaption"></div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/gplates-overview/GPlates_Shephard2012EPSL_double_deviation_surface_freq_depth_restrict_inverted_depth_colours.png" class="image"><img alt="" src="/images/wiki/gplates-overview/GPlates_Shephard2012EPSL_double_deviation_surface_freq_depth_restrict_inverted_depth_colours.png" decoding="async" width="500" height="313" class="thumbimage"></a>  <div class="thumbcaption">Возможности, реализация которых планируется в ближайших версиях программы (источник - gplates.org)</div></div></div>
