---
title: 'Паншарпенинг в ERDAS'
ann: 'Статья посвящена алгоритмам паншарпенинга в ERDAS 2011 и сравнению результатов их работы.'
created: 2013-08-18
authors:
  - name: 'nadiopt'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=7540'
forumThread: 15413
---

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Краткое содержание](#Краткое_содержание)
- [2 Необходимые материалы](#Необходимые_материалы)
- [3 Предварительная обработка снимков](#Предварительная_обработка_снимков)
  - [3.1 Ортокоррекция и довязка](#Ортокоррекция_и_довязка)
  - [3.2 Вырезание нужного участка](#Вырезание_нужного_участка)
  - [3.3 Повышение разрешения мультиспектрального снимка до разрешения панхрома](#Повышение_разрешения_мультиспектрального_снимка_до_разрешения_панхрома)
- [4 Алгоритмы паншарпенинга, реализованные в ERDAS](#Алгоритмы_паншарпенинга,_реализованные_в_ERDAS)
- [5 Дискуссия и выводы](#Дискуссия_и_выводы)
- [6 Литература по теме](#Литература_по_теме)

## <a id=".D0.9A.D1.80.D0.B0.D1.82.D0.BA.D0.BE.D0.B5_.D1.81.D0.BE.D0.B4.D0.B5.D1.80.D0.B6.D0.B0.D0.BD.D0.B8.D0.B5"></a><a id="Краткое_содержание"></a>Краткое содержание

Довольно часто техническое задание к данным ДЗЗ для картирования или мониторинга какой-либо территории требует, чтобы разрешение мультиспектральных снимков было не хуже, например, 2.5 м. При этом далеко не всегда доступны мультиспектральные данные систем сверхвысокого разрешения, таких как Iconos или World View. Однако зачастую вся территория покрывается данными SPOT (или архивными ALOS, например), но у этих систем только панхроматические снимки имеют требуемое разрешение 2.5 м. Кроме того, как правило на любую территорию доступны более или менее свежие снимки Landsat.

В такой ситуации оправданным шагом является повышение пространственного разрешения мультиспектральных снимков за счет панхроматических - паншарпенинг.

ВНИМАНИЕ: не следует забывать, что ERDAS - коммерческий софт и требует приобретения лицензии!

## <a id=".D0.9D.D0.B5.D0.BE.D0.B1.D1.85.D0.BE.D0.B4.D0.B8.D0.BC.D1.8B.D0.B5_.D0.BC.D0.B0.D1.82.D0.B5.D1.80.D0.B8.D0.B0.D0.BB.D1.8B"></a><a id="Необходимые_материалы"></a>Необходимые материалы

В качестве примеров взяты космические снимки [SPOT 5](/projects/ss/sat/spot-5/) с сайта [Astrium](http://www.astrium-geo.com/en/23-sample-imagery), а именно:

[SPOT 5 мультиспектральный, разрешение 10 м, уровень обработки 1А](http://www.astrium-geo.com/en/23-sample-imagery.php#)\
[SPOT 5 панхром, разрешение 2.5 м, уровень обработки 1А](http://www.astrium-geo.com/en/23-sample-imagery.php#)\
а также для сравнения использовался близкий по дате съемки Landsat 5, сцена LT51970312007138MPS00\
результаты работы доступны в архиве [часть 1, архив \>1 гб](/other/pansharp1.rar)

## <a id=".D0.9F.D1.80.D0.B5.D0.B4.D0.B2.D0.B0.D1.80.D0.B8.D1.82.D0.B5.D0.BB.D1.8C.D0.BD.D0.B0.D1.8F_.D0.BE.D0.B1.D1.80.D0.B0.D0.B1.D0.BE.D1.82.D0.BA.D0.B0_.D1.81.D0.BD.D0.B8.D0.BC.D0.BA.D0.BE.D0.B2"></a><a id="Предварительная_обработка_снимков"></a>Предварительная обработка снимков

Для создания полноценных изображений снимки нуждаются в предобработке - ортокоррекции и корегистрации (см. статью "Классические и новые методы повышения разрешения мультиспектральных изображений")

### <a id="Ортокоррекция_и_довязка"></a>Ортокоррекция и довязка

Вначале для "сырых" сцен нужно провести ортокоррекцию. В данной статье мы воспользовались функцией Geometric calibration/Ortorectify without GCP (рис. 1а):

<div class="thumb tnone"><div class="thumbinner" style="width:599px;"><a href="/images/wiki/pan-sharpening-erdas/Ortho1.jpg" class="image"><img alt="" src="/images/wiki/pan-sharpening-erdas/Ortho1.jpg" decoding="async" width="597" height="359" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/pan-sharpening-erdas/Ortho1.jpg" class="internal" title="Увеличить"></a></div>рис. 1а - геометрическая калибрация в Эрдас, шаг 1 - выбор алгоритма</div></div></div>

.

Для SPOT 5 выбираем из списка доступных растровых форматов SPOT Dimap, сам файл всегда называется metadata.dim (рис. 1б):

<div class="thumb tnone"><div class="thumbinner" style="width:508px;"><a href="/images/wiki/pan-sharpening-erdas/Ortho2.jpg" class="image"><img alt="" src="/images/wiki/pan-sharpening-erdas/Ortho2.jpg" decoding="async" width="506" height="374" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/pan-sharpening-erdas/Ortho2.jpg" class="internal" title="Увеличить"></a></div>рис. 1б - геометрическая калибрация в Эрдас, шаг 2 - выбор формата файла</div></div></div>

. Выбираем модель - SPOT 5 orbital pushbroom (рис. 1в)

<div class="thumb tnone"><div class="thumbinner" style="width:424px;"><a href="/images/wiki/pan-sharpening-erdas/Ortho3.jpg" class="image"><img alt="" src="/images/wiki/pan-sharpening-erdas/Ortho3.jpg" decoding="async" width="422" height="287" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/pan-sharpening-erdas/Ortho3.jpg" class="internal" title="Увеличить"></a></div>рис. 1в - геометрическая калибрация в Эрдас, шаг 3 - выбор модели для ортокоррекции</div></div></div>

Далее выставляем источник ЦМР на вкладке General и требуемый датум на вкладке Projection (рис. 1г)

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/pan-sharpening-erdas/Ortho4.jpg" class="image"><img alt="" src="/images/wiki/pan-sharpening-erdas/Ortho4.jpg" decoding="async" width="500" height="388" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/pan-sharpening-erdas/Ortho4.jpg" class="internal" title="Увеличить"></a></div>рис.1г - геометрическая калибрация в Эрдас, шаг 4 - выбор ЦМР и датума</div></div></div>

И, наконец, задаем имя результирующего файла и убеждаемся, что все сделали правильно (рис. 1д)

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/pan-sharpening-erdas/Ortho5.jpg" class="image"><img alt="" src="/images/wiki/pan-sharpening-erdas/Ortho5.jpg" decoding="async" width="500" height="319" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/pan-sharpening-erdas/Ortho5.jpg" class="internal" title="Увеличить"></a></div>рис.1д - геометрическая калибрация в Эрдас, шаг 5 - задание имени выходного файла</div></div></div>

По идее, снимки, прошедшие ортокоррекцию, уже неплохо увязаны между собой, но можно уточнить привязку. Используем инструмент AutoSync (рис. 2а)

<div class="thumb tnone"><div class="thumbinner" style="width:461px;"><a href="/images/wiki/pan-sharpening-erdas/Autosync1.jpg" class="image"><img alt="" src="/images/wiki/pan-sharpening-erdas/Autosync1.jpg" decoding="async" width="459" height="278" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/pan-sharpening-erdas/Autosync1.jpg" class="internal" title="Увеличить"></a></div>рис.2а - привязка мультиспектра к панхрому, шаг 1 - инструмент Autosync</div></div></div>

В открывшемся окне выбираем, что вяжем, к чему вяжем, алгоритм корегистрации, название выходного файла. Вкладку "проекция" оставляем в покое, там все неактивное (рис.2б)

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/pan-sharpening-erdas/Autosync2.jpg" class="image"><img alt="" src="/images/wiki/pan-sharpening-erdas/Autosync2.jpg" decoding="async" width="500" height="220" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/pan-sharpening-erdas/Autosync2.jpg" class="internal" title="Увеличить"></a></div>рис.2б - привязка мультиспектра к панхрому, шаг 2 - параметры автокорреляции</div></div></div>

Готово, можем переходить к следующему пункту.

### <a id="Вырезание_нужного_участка"></a>Вырезание нужного участка

Не всегда необходимо работать со всей сценой, можно вырезать кусок на интересующую нас область. Алгоритм данной операции можно найти, например, по [этой ссылке](http://www.wwu.edu/huxley/spatial/tut/ERDAS_subset.htm)

### <a id="Повышение_разрешения_мультиспектрального_снимка_до_разрешения_панхрома"></a>Повышение разрешения мультиспектрального снимка до разрешения панхрома

Авторы статьи ["Классические и новые методы повышения разрешения мультиспектральных изображений"](http://asp.eurasipjournals.com/content/2011/1/79/#sec3)(перевод) рекомендуют повысить разрешение мультиспектрального снимка до разрешения панхрома. Это делается так:

Инструмент spatial/resample pixel size - выбираем входной и выходной файл и назначаем размер пикселя, как у панхроматического изображения (рис. 3а)

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/pan-sharpening-erdas/Resample1.jpg" class="image"><img alt="" src="/images/wiki/pan-sharpening-erdas/Resample1.jpg" decoding="async" width="500" height="321" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/pan-sharpening-erdas/Resample1.jpg" class="internal" title="Увеличить"></a></div>рис.3а - увеличение разрешения мультиспектрального снимка</div></div></div>

Следует помнить, что этот ресэмплинг не приводит к увеличению количества информации на снимке, это чисто технический шаг.

## <a id=".D0.90.D0.BB.D0.B3.D0.BE.D1.80.D0.B8.D1.82.D0.BC.D1.8B_.D0.BF.D0.B0.D0.BD.D1.88.D0.B0.D1.80.D0.BF.D0.B5.D0.BD.D0.B8.D0.BD.D0.B3.D0.B0.2C_.D1.80.D0.B5.D0.B0.D0.BB.D0.B8.D0.B7.D0.BE.D0.B2.D0.B0.D0.BD.D0.BD.D1.8B.D0.B5_.D0.B2_ERDAS"></a><a id="Алгоритмы_паншарпенинга,_реализованные_в_ERDAS"></a>Алгоритмы паншарпенинга, реализованные в ERDAS

- Substractive Resolution Merge - используется для Quickbird, Iconos и Formosat, поэтому этот алгоритм не рассматриваем.
- HPF Resolution Merge - позиционируется как алгоритм для снимков с большой разницей в разрешениях. Испытаем его на SPOT и Landsat.

Корегистрируем и обрежем Landsat, как показано в разделе "Предобработка изображений". Разрешение не увеличиваем, иначе программа выдает ошибку.

Затем выберем инструмент Pansharp/HPF Resolution Merge (рис. 3б)

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/pan-sharpening-erdas/Hpf.jpg" class="image"><img alt="" src="/images/wiki/pan-sharpening-erdas/Hpf.jpg" decoding="async" width="500" height="343" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/pan-sharpening-erdas/Hpf.jpg" class="internal" title="Увеличить"></a></div>рис.3б - применение алгоритма HPF Resolution Merge</div></div></div>

Как всегда, назначаем входной файл, файл с высоким разрешением (SPOT 5) и выходной файл. На рис. 3в показан результат работы алгоритма (слева) и исходный снимок Landsat.

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/pan-sharpening-erdas/Hpf_result.jpg" class="image"><img alt="" src="/images/wiki/pan-sharpening-erdas/Hpf_result.jpg" decoding="async" width="500" height="272" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/pan-sharpening-erdas/Hpf_result.jpg" class="internal" title="Увеличить"></a></div>рис.3в - результаты работы алгоритма hpf (слева) и исходный снимок Landsat</div></div></div>

- Modified IHS Resolution Merge - настраиваемый и надежный метод, применимый к широкому диапазону типов сенсоров (включая смешанные). Слияние производится на основе взвешенного перекрытия диапазона панхроматического изображения с каждым из мультиспектральных каналов. Следовательно, сохранение цвета в видимом диапазоне выйдет отличное, а вот диапазоны начиная с ИК будут недообработаны.

Для обработки снимков SPOT 5 пройдем этапы, показанные на рис. 3г

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/pan-sharpening-erdas/Mod_ihs.jpg" class="image"><img alt="" src="/images/wiki/pan-sharpening-erdas/Mod_ihs.jpg" decoding="async" width="500" height="188" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/pan-sharpening-erdas/Mod_ihs.jpg" class="internal" title="Увеличить"></a></div>рис. 3г - алгоритм Modified IHS для SPOT-5</div></div></div>

на рис. 3д показан результат работы алгоритма (слева) и исходный снимок (справа)

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/pan-sharpening-erdas/Mod_ihs_result.jpg" class="image"><img alt="" src="/images/wiki/pan-sharpening-erdas/Mod_ihs_result.jpg" decoding="async" width="500" height="272" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/pan-sharpening-erdas/Mod_ihs_result.jpg" class="internal" title="Увеличить"></a></div>рис. 3г - результат работы алгоритма Modified IHS для SPOT-5 (слева) и исходный снимок (справа)</div></div></div>

на рис. 3е - результаты работы алгоритма для SPOT 5 (слева) и Landsat 5 (справа).

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/pan-sharpening-erdas/Mod_ihs_spot_vs_lt.jpg" class="image"><img alt="" src="/images/wiki/pan-sharpening-erdas/Mod_ihs_spot_vs_lt.jpg" decoding="async" width="500" height="272" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/pan-sharpening-erdas/Mod_ihs_spot_vs_lt.jpg" class="internal" title="Увеличить"></a></div>рис. 3е - сравнение работы алгоритма Modified IHS для снимков SPOT 5 (слева) и Landsat 5 (справа)</div></div></div>

Интересно также провести сравнение между алгоритмами HPF Resolution Merge (слева) и Modified IHS Resolution Merge для снимка Landsat (рис. 3ж)

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/pan-sharpening-erdas/Ltt.jpg" class="image"><img alt="" src="/images/wiki/pan-sharpening-erdas/Ltt.jpg" decoding="async" width="500" height="259" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/pan-sharpening-erdas/Ltt.jpg" class="internal" title="Увеличить"></a></div>рис. 3ж - Сравнение алгоритмов HPF Resolution Merge и Modified IHS Resolution Merge для снимка Landsat</div></div></div>

У алгоритма Modified IHS Resolution Merge для снимка Landsat есть недостаток - нельзя сделать повышение разрешения сразу всем каналам Ландсат (впрочем, это было бы и не совсем рационально, ведь он заточен под видимые каналы).

- Wavelet Resolution Merge - сложная методика, аналогичная анализу Фурье. В преобразование Фурье в качестве основы используются длинные непрерывные волны (синусоида и косинусоида). Вейвлет-преобразование использует короткие, дискретные "вэйвлеты". Для обработки снимка SPOT поступим как на рис. 3и

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/pan-sharpening-erdas/Wavelet.jpg" class="image"><img alt="" src="/images/wiki/pan-sharpening-erdas/Wavelet.jpg" decoding="async" width="500" height="337" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/pan-sharpening-erdas/Wavelet.jpg" class="internal" title="Увеличить"></a></div>рис. 3и- алгоритм wavelet resolution merge</div></div></div>

.

Результат работы алгоритма для SPOT-5 показан на рис. 3к

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/pan-sharpening-erdas/Wavelet_result.jpg" class="image"><img alt="" src="/images/wiki/pan-sharpening-erdas/Wavelet_result.jpg" decoding="async" width="500" height="281" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/pan-sharpening-erdas/Wavelet_result.jpg" class="internal" title="Увеличить"></a></div>рис. 3к - Результат работы алгоритма wavelet resolution merge (слева) и исходный снимок SPOT 5 (справа)</div></div></div>

*Для Landsat запустить алгоритм не получилось, не хватает мощности и памяти* Отметим, что данный метод паншарпенинга для SPOT 5 дает ощутимо худшие результаты, чем все другие (рис. 3л)

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/pan-sharpening-erdas/W_vs_mihs.jpg" class="image"><img alt="" src="/images/wiki/pan-sharpening-erdas/W_vs_mihs.jpg" decoding="async" width="500" height="272" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/pan-sharpening-erdas/W_vs_mihs.jpg" class="internal" title="Увеличить"></a></div>рис. 3л -сравнение результатов работы алгоритмов wavelet resolution merge и Modified IHS Resolution Merge</div></div></div>

- Ehlers Fusion - использует методы замещения, основанные на преобразовании Фурье. Результаты могут быть хорошими, но сложность алгоритма приводит к медленной обработке (так, на машине автора алгоритм не запустился).

- HCS Resolution Merge - алгоритм паншарпенинга гиперспектральных изображений

- Resolution Merge - классические алгоритмы, т.е. методы замены главной компоненты (Principal Component), Brovey, Multiplicative. Эти методы дают красивую картинку, но при этом страдает радиометрическая точность

- - Principal Component - самый широко распространенный метод паншарпенинга. Его запуск и параметры показаны на рис. 3м

<div class="thumb tnone"><div class="thumbinner" style="width:502px;"><a href="/images/wiki/pan-sharpening-erdas/Pc.jpg" class="image"><img alt="" src="/images/wiki/pan-sharpening-erdas/Pc.jpg" decoding="async" width="500" height="332" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/pan-sharpening-erdas/Pc.jpg" class="internal" title="Увеличить"></a></div>рис. 3л - запуск алгоритма Principal Component</div></div></div>

Остальные "классические" алгоритмы запускаются из этого же меню. *автору не хватило мощности для завершения работы всех трех методов, как для Спота, так и для Ландсата*

## <a id=".D0.94.D0.B8.D1.81.D0.BA.D1.83.D1.81.D1.81.D0.B8.D1.8F_.D0.B8_.D0.B2.D1.8B.D0.B2.D0.BE.D0.B4.D1.8B"></a><a id="Дискуссия_и_выводы"></a>Дискуссия и выводы

Из всего вышеизложенного можно сделать вывод, что для обработки изображений с разных сенсоров чисто визуально хорошо себя показал метод *HPF Resolution Merge*. Для обработки снимков с одного сенсора (SPOT) - *HPF Resolution Merge* и *Modified IHS Resolution Merge*.

Необходимо дальнейшее исследование пригодности различных алгоритмов паншарпенинга и их результатов для визуального и автоматизированного дешифрирования изображений и применимость таких изображений для различных типов экосистем.

В принципе, связка Landsat+SPOT панхром вполне работоспособна, и если существует ограничение по деньгам, можно ею пользоваться. Для паншарпленных изображений автоматизированные методы, основанные на спектральных характеристиках, обычно не используются, а в плюсах имеем 5-й и тепловой канал Ландсата.

## <a id=".D0.9B.D0.B8.D1.82.D0.B5.D1.80.D0.B0.D1.82.D1.83.D1.80.D0.B0_.D0.BF.D0.BE_.D1.82.D0.B5.D0.BC.D0.B5"></a><a id="Литература_по_теме"></a>Литература по теме

1\. Jia Xu, Zequn Guan, Jie Liu AN IMPROVED IHS FUSION METHOD FOR MERGING MULTI-SPECTRAL AND PANCHROMATIC IMAGES CONSIDERING SENSOR SPECTRAL RESPONSE <http://www.isprs.org/proceedings/XXXVII/congress/7_pdf/6_WG-VII-6/21.pdf>

2\. Panchromatic Image Sharpening of Landsat 7 ETM+: Resolution Merge method <http://www.forestry-gis.info/2010/12/panchromatic-image-sharpening-of.html>
