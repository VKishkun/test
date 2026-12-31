---
title: 'Опыт классификации космоснимка Sentinel- 2a с помощью Semi-Automatic Classification Plugin в QGIS'
ann: 'Данная статья описывает опыт работы с Semi-Automatic Classification Plugin для QGIS для классификации снимка Sentinel-2a с целью выявления лесонарушений на примере национального парка "Орловское полесье", а также содержит пошаговую инструкцию для лесного дешифрирования снимка с помощью данного плагина.'
created: 2017-01-01
authors:
  - name: 'Zubr'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=16406'
forumThread: 21907
---

***Карпачев Андрей Петрович, научный сотрудник- ГИС специалист НП "Орловское полесье"***

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Цели проекта](#Цели_проекта)
- [2 Материалы и ПО](#Материалы_и_ПО)
- [3 Подготовка к началу обработки, формирование директорий](#Подготовка_к_началу_обработки,_формирование_директорий)
- [4 Формирование Bandset, ROI и SIG](#Формирование_Bandset,_ROI_и_SIG)
- [5 Показатель успешности](#Показатель_успешности)
- [6 Вывод](#Вывод)
- [7 Литература](#Литература)

## <a id=".D0.A6.D0.B5.D0.BB.D0.B8_.D0.BF.D1.80.D0.BE.D0.B5.D0.BA.D1.82.D0.B0"></a><a id="Цели_проекта"></a>Цели проекта

1\) Выявление участков нарушенного и усохшего леса на территории НП «Орловское полесье».

2\) Лесное дешифрирование (по породам) части территории Орловско-Брянско-Калужского региона.

## <a id=".D0.9C.D0.B0.D1.82.D0.B5.D1.80.D0.B8.D0.B0.D0.BB.D1.8B_.D0.B8_.D0.9F.D0.9E"></a><a id="Материалы_и_ПО"></a>Материалы и ПО

Для реализации классификации были выбраны тестовые участки на основе лесоустроительных материалов 2006 и 2016 годов и полевых обходов.

В проекте был использован космоснимок Sentinel-2a на территорию нацпарка «Орловское полесье» за сентябрь 2016 года, предварительно загруженный с официального сайта. Программное обеспечение: QGIS 2.14.8 с интегрированным плагином SACP.

## <a id=".D0.9F.D0.BE.D0.B4.D0.B3.D0.BE.D1.82.D0.BE.D0.B2.D0.BA.D0.B0_.D0.BA_.D0.BD.D0.B0.D1.87.D0.B0.D0.BB.D1.83_.D0.BE.D0.B1.D1.80.D0.B0.D0.B1.D0.BE.D1.82.D0.BA.D0.B8.2C_.D1.84.D0.BE.D1.80.D0.BC.D0.B8.D1.80.D0.BE.D0.B2.D0.B0.D0.BD.D0.B8.D0.B5_.D0.B4.D0.B8.D1.80.D0.B5.D0.BA.D1.82.D0.BE.D1.80.D0.B8.D0.B9"></a><a id="Подготовка_к_началу_обработки,_формирование_директорий"></a>Подготовка к началу обработки, формирование директорий

Первым делом открываем космоснимок Sentinel-2a через плагин.

<div class="thumb tnone"><div class="thumbinner" style="width:304px;"><a href="/images/wiki/qgis-sacp-sentinel2a/1%29put%27-open_file.png" class="image"><img alt="" src="/images/wiki/qgis-sacp-sentinel2a/1%29put%27-open_file.png" decoding="async" width="302" height="314" class="thumbimage"></a>  <div class="thumbcaption">Начало работы</div></div></div>

Откроется следующая форма:

<div class="thumb tnone"><div class="thumbinner" style="width:919px;"><a href="/images/wiki/qgis-sacp-sentinel2a/2%29open_form.png" class="image"><img alt="" src="/images/wiki/qgis-sacp-sentinel2a/2%29open_form.png" decoding="async" width="917" height="618" class="thumbimage"></a>  <div class="thumbcaption">Форма загрузки космоснимка</div></div></div>

Далее нажимаем на иконку [![3 perehod k granulam.png](/images/wiki/qgis-sacp-sentinel2a/3_perehod_k_granulam.png)](/images/wiki/qgis-sacp-sentinel2a/3_perehod_k_granulam.png) и «идём» к папке GRANULE из распакованного архива космоснимка Sentinel. В форме откроются каналы (bands) космоснимка. Здесь же снимаем флажок с **Create Band set and use Band set tools**. Ставим флажок **Apply DOS1 atmospheric correction**.

<div class="thumb tnone"><div class="thumbinner" style="width:913px;"><a href="/images/wiki/qgis-sacp-sentinel2a/4otobrajenie_spiska_granul_b.png" class="image"><img alt="" src="/images/wiki/qgis-sacp-sentinel2a/4otobrajenie_spiska_granul_b.png" decoding="async" width="911" height="731" class="thumbimage"></a>  <div class="thumbcaption">Открытие бандов</div></div></div>

В этой же форме открываем файл *metadata* (находится в распакованной папке из архива космоснимка)

<div class="thumb tnone"><div class="thumbinner" style="width:857px;"><a href="/images/wiki/qgis-sacp-sentinel2a/4.1metadata_open.png" class="image"><img alt="" src="/images/wiki/qgis-sacp-sentinel2a/4.1metadata_open.png" decoding="async" width="855" height="49" class="thumbimage"></a>  <div class="thumbcaption">Открытие файла metadata</div></div></div>

Нажимаем на иконку [![IconRUN.png](/images/wiki/qgis-sacp-sentinel2a/IconRUN.png)](/images/wiki/qgis-sacp-sentinel2a/IconRUN.png) : Создаём папку, называем *RT*. Далее мы наблюдаем ход атмосферной коррекции снимка, ждём окончания.

<div class="thumb tnone"><div class="thumbinner" style="width:1221px;"><a href="/images/wiki/qgis-sacp-sentinel2a/6-_hod_atmcorrect.png" class="image"><img alt="" src="/images/wiki/qgis-sacp-sentinel2a/6-_hod_atmcorrect.png" decoding="async" width="1219" height="54" class="thumbimage"></a>  <div class="thumbcaption">Ход процесса коррекции</div></div></div>

После окончания мы можем заметить, что в списке слоёв QGIS слои снимка стали отображаться с префиксом *RT*.

<div class="thumb tnone"><div class="thumbinner" style="width:1443px;"><a href="/images/wiki/qgis-sacp-sentinel2a/7-_postcorrection_RT.png" class="image"><img alt="" src="/images/wiki/qgis-sacp-sentinel2a/7-_postcorrection_RT.png" decoding="async" width="1441" height="920" class="thumbimage"></a>  <div class="thumbcaption">Слои RT после окончания атмосферной коррекции</div></div></div>

Обрезка снимка. В данном пункте мы должны обрезать космоснимок до квадрата границ национального парка. Для выполнения данной процедуры проходим:

<div class="thumb tnone"><div class="thumbinner" style="width:325px;"><a href="/images/wiki/qgis-sacp-sentinel2a/8-_way_cut_RT.png" class="image"><img alt="" src="/images/wiki/qgis-sacp-sentinel2a/8-_way_cut_RT.png" decoding="async" width="323" height="331" class="thumbimage"></a>  <div class="thumbcaption">Путь к обрезке слоев космоснимка под квадрат территории наблюдения</div></div></div>

Откроется следующая форма:

<div class="thumb tnone"><div class="thumbinner" style="width:926px;"><a href="/images/wiki/qgis-sacp-sentinel2a/8.1-forma_cut.png" class="image"><img alt="" src="/images/wiki/qgis-sacp-sentinel2a/8.1-forma_cut.png" decoding="async" width="924" height="622" class="thumbimage"></a>  <div class="thumbcaption">Форма для настройки обрезки слоев космоснимка под квадрат территории наблюдения</div></div></div>

Нажимаем на иконку [![9-refresch icon.png](/images/wiki/qgis-sacp-sentinel2a/9-refresch_icon.png)](/images/wiki/qgis-sacp-sentinel2a/9-refresch_icon.png).

Лист обновится. Выбираем все файлы RT иконкой [![10-selectall icon.png](/images/wiki/qgis-sacp-sentinel2a/10-selectall_icon.png)](/images/wiki/qgis-sacp-sentinel2a/10-selectall_icon.png).

Нажатием на значком в виде крестика выбираем зону обрезки [![11-setareainthemap.png](/images/wiki/qgis-sacp-sentinel2a/11-setareainthemap.png)](/images/wiki/qgis-sacp-sentinel2a/11-setareainthemap.png)

Выбранная зона выглядит следующим образом:

<div class="thumb tnone"><div class="thumbinner" style="width:830px;"><a href="/images/wiki/qgis-sacp-sentinel2a/12-select_area.png" class="image"><img alt="" src="/images/wiki/qgis-sacp-sentinel2a/12-select_area.png" decoding="async" width="828" height="839" class="thumbimage"></a>  <div class="thumbcaption">Выбранная территория</div></div></div>

Нажимаем на иконку [![IconRUN.png](/images/wiki/qgis-sacp-sentinel2a/IconRUN.png)](/images/wiki/qgis-sacp-sentinel2a/IconRUN.png), создаём папку *CLIP*, указываем путь к ней и запускаем обрезку.

Итог: В списке СЛОИ образуются новые обрезанные слои космоснимка с префиксом clip.

<div class="thumb tnone"><div class="thumbinner" style="width:282px;"><a href="/images/wiki/qgis-sacp-sentinel2a/14-clip_file.png" class="image"><img alt="" src="/images/wiki/qgis-sacp-sentinel2a/14-clip_file.png" decoding="async" width="280" height="685" class="thumbimage"></a>  <div class="thumbcaption">Обрезанные слои космоснимка с префиксом clip</div></div></div>

## <a id=".D0.A4.D0.BE.D1.80.D0.BC.D0.B8.D1.80.D0.BE.D0.B2.D0.B0.D0.BD.D0.B8.D0.B5_Bandset.2C_ROI_.D0.B8_SIG"></a><a id="Формирование_Bandset,_ROI_и_SIG"></a>Формирование Bandset, ROI и SIG

Нажимаем на вкладку **Bandset** [![15-bandset vkladka.png](/images/wiki/qgis-sacp-sentinel2a/15-bandset_vkladka.png)](/images/wiki/qgis-sacp-sentinel2a/15-bandset_vkladka.png),

Далее необходимо обновить форму соответствующей иконкой [![16-refresch l.png](/images/wiki/qgis-sacp-sentinel2a/16-refresch_l.png)](/images/wiki/qgis-sacp-sentinel2a/16-refresch_l.png),

В форму подгрузятся файлы с префиксами *clip* и *RT*:

<div class="thumb tnone"><div class="thumbinner" style="width:927px;"><a href="/images/wiki/qgis-sacp-sentinel2a/17-dawnload_clip_rt.png" class="image"><img alt="" src="/images/wiki/qgis-sacp-sentinel2a/17-dawnload_clip_rt.png" decoding="async" width="925" height="330" class="thumbimage"></a>  <div class="thumbcaption">clip и RT</div></div></div>

Выбираем файлы только с префиксом *clip* [![18 file for bandset icon vibor.png](/images/wiki/qgis-sacp-sentinel2a/18_file_for_bandset_icon_vibor.png)](/images/wiki/qgis-sacp-sentinel2a/18_file_for_bandset_icon_vibor.png)

Форма заполнится следующим образом:

<div class="thumb tnone"><div class="thumbinner" style="width:919px;"><a href="/images/wiki/qgis-sacp-sentinel2a/19_form_bandset_org.png" class="image"><img alt="" src="/images/wiki/qgis-sacp-sentinel2a/19_form_bandset_org.png" decoding="async" width="917" height="616" class="thumbimage"></a>  <div class="thumbcaption">Заполнение формы под bandset</div></div></div>

Далее выставляем показатель **Quick wavelength settings** по Sentinel-2 из выпадающего списка:

<div class="thumb tnone"><div class="thumbinner" style="width:509px;"><a href="/images/wiki/qgis-sacp-sentinel2a/20_configuration_of_sentinel2a.png" class="image"><img alt="" src="/images/wiki/qgis-sacp-sentinel2a/20_configuration_of_sentinel2a.png" decoding="async" width="507" height="199" class="thumbimage"></a>  <div class="thumbcaption">Выбор настройки снимка под Sentinel-2a</div></div></div>

Форма изменит свой вид, добавятся значения **center wavelength**:

<div class="thumb tnone"><div class="thumbinner" style="width:908px;"><a href="/images/wiki/qgis-sacp-sentinel2a/21_Zapolnrnie_pod_sentinel.png" class="image"><img alt="" src="/images/wiki/qgis-sacp-sentinel2a/21_Zapolnrnie_pod_sentinel.png" decoding="async" width="906" height="473" class="thumbimage"></a>  <div class="thumbcaption">авто-заполнение формы под Sentinel-2a</div></div></div>

Далее нажимаем на иконку [![22 createtnewraining icon.png](/images/wiki/qgis-sacp-sentinel2a/22_createtnewraining_icon.png)](/images/wiki/qgis-sacp-sentinel2a/22_createtnewraining_icon.png), называем файл *training* и сохраняем его в папку (можно в заново созданную).

Теперь нажимаем на генератор bandset (3-2-1), после чего автоматически образуется слой.

<div class="thumb tnone"><div class="thumbinner" style="width:767px;"><a href="/images/wiki/qgis-sacp-sentinel2a/23_sloy_bandset.png" class="image"><img alt="" src="/images/wiki/qgis-sacp-sentinel2a/23_sloy_bandset.png" decoding="async" width="765" height="878" class="thumbimage"></a>  <div class="thumbcaption">Bandset слой</div></div></div>

Слой *band set.vrt* образовался сразу же после первого введения композита.

<div class="thumb tnone"><div class="thumbinner" style="width:305px;"><a href="/images/wiki/qgis-sacp-sentinel2a/24_bs.png" class="image"><img alt="" src="/images/wiki/qgis-sacp-sentinel2a/24_bs.png" decoding="async" width="303" height="97" class="thumbimage"></a>  <div class="thumbcaption">Bandset в вкладке слои</div></div></div>

В ходе эксперимента был выбран композит из каналов 4-6-12. Визуализация снимка опциональна, в зависимости от объекта дешифрирования и физических параметров органов зрения исполнителя.

<div class="thumb tnone"><div class="thumbinner" style="width:905px;"><a href="/images/wiki/qgis-sacp-sentinel2a/25_%D0%B2_4-6-12_color_komposit.png" class="image"><img alt="" src="/images/wiki/qgis-sacp-sentinel2a/25_%D0%B2_4-6-12_color_komposit.png" decoding="async" width="903" height="885" class="thumbimage"></a>  <div class="thumbcaption">Композит 4-6-12</div></div></div>

Теперь переходим на вкладку:

<div class="thumb tnone"><div class="thumbinner" style="width:440px;"><a href="/images/wiki/qgis-sacp-sentinel2a/26_vkladka_classificatdoc.png" class="image"><img alt="" src="/images/wiki/qgis-sacp-sentinel2a/26_vkladka_classificatdoc.png" decoding="async" width="438" height="47" class="thumbimage"></a>  <div class="thumbcaption">Вкладка классификации</div></div></div>

Откроется следующая форма:

<div class="thumb tnone"><div class="thumbinner" style="width:459px;"><a href="/images/wiki/qgis-sacp-sentinel2a/27_forma_class-do.png" class="image"><img alt="" src="/images/wiki/qgis-sacp-sentinel2a/27_forma_class-do.png" decoding="async" width="457" height="881" class="thumbimage"></a>  <div class="thumbcaption">Форма ввода ROI</div></div></div>

Теперь нам необходимо набрать графические пробы (ROI) для осуществления полуавтоматической классификации. Выбираем на космоснимке участок водной поверхности и в верхней надстройке плагина нажимаем иконку «крестик»:

<div class="thumb tnone"><div class="thumbinner" style="width:298px;"><a href="/images/wiki/qgis-sacp-sentinel2a/28_water.png" class="image"><img alt="" src="/images/wiki/qgis-sacp-sentinel2a/28_water.png" decoding="async" width="296" height="701" class="thumbimage"></a>  <div class="thumbcaption">Водный объект. Захват пикселей</div></div></div>

Выделяем пиксели; для наилучшего захвата в соседнем с «крестиком» окошке вводим дистанцию захвата пикселей:

<div class="thumb tnone"><div class="thumbinner" style="width:436px;"><a href="/images/wiki/qgis-sacp-sentinel2a/29_water_pxl.png" class="image"><img alt="" src="/images/wiki/qgis-sacp-sentinel2a/29_water_pxl.png" decoding="async" width="434" height="337" class="thumbimage"></a>  <div class="thumbcaption">"Захваченные" пиксели воды</div></div></div>

Дистанция захвата подбирается опционально, до полной удовлетворенности результатом захватывания. Этот принцип будет также использоваться в наборе пикселей застройки, дорожной инфраструктуры, аграрного сектора и леса. Во вкладке ROI creation вводим классы, порядковые номера классов и подклассов и жмём на «дискету»:

<div class="thumb tnone"><div class="thumbinner" style="width:436px;"><a href="/images/wiki/qgis-sacp-sentinel2a/30_vkl_roicreation.png" class="image"><img alt="" src="/images/wiki/qgis-sacp-sentinel2a/30_vkl_roicreation.png" decoding="async" width="434" height="293" class="thumbimage"></a>  <div class="thumbcaption">Подписывание классов пикселей</div></div></div>

Файл записывается в *classification doc*. Здесь сразу меняем цвет на эквивалентный объекту (вода - синий):

<div class="thumb tnone"><div class="thumbinner" style="width:418px;"><a href="/images/wiki/qgis-sacp-sentinel2a/31_nastroyka_color.png" class="image"><img alt="" src="/images/wiki/qgis-sacp-sentinel2a/31_nastroyka_color.png" decoding="async" width="416" height="864" class="thumbimage"></a>  <div class="thumbcaption">Замена цвета пикселей объекта</div></div></div>

Следующим шагом заходим в *macroclasses* и также меняем цвет:

<div class="thumb tnone"><div class="thumbinner" style="width:418px;"><a href="/images/wiki/qgis-sacp-sentinel2a/32_color_macrocklass.png" class="image"><img alt="" src="/images/wiki/qgis-sacp-sentinel2a/32_color_macrocklass.png" decoding="async" width="416" height="422" class="thumbimage"></a>  <div class="thumbcaption">Замена цвета макрокласса</div></div></div>

Далее определяем пиксели застройки на космоснимке. В композите 4-3-2 отлично читаются элементы дорог и застройки :

<div class="thumb tnone"><div class="thumbinner" style="width:784px;"><a href="/images/wiki/qgis-sacp-sentinel2a/33_komposit_building.png" class="image"><img alt="" src="/images/wiki/qgis-sacp-sentinel2a/33_komposit_building.png" decoding="async" width="782" height="888" class="thumbimage"></a>  <div class="thumbcaption">Композит 4-3-2. Застройка и элементы дорожной сети. Параметры захвата в изображении</div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:825px;"><a href="/images/wiki/qgis-sacp-sentinel2a/34_zahvat_zastroyki.png" class="image"><img alt="" src="/images/wiki/qgis-sacp-sentinel2a/34_zahvat_zastroyki.png" decoding="async" width="823" height="897" class="thumbimage"></a>  <div class="thumbcaption">Захват пикселей застройки и дорог</div></div></div>

Помимо застройки, произошёл захват и пикселей дорожных полотен. Далее нам необходимо внести пиксели аграрных ландшафтов. Выбираем любой наиболее читаемый композит и поочередно выделяем пиксели. Так как обрабатываемые сельскохозяйственные территории имеют разные цвета, после отметки и захвата пикселей называем макроклассы каким-нибудь одним типом префикса, меняя только порядковый номер. В примере это <i>sh1-sh6\*</i>. В видеопримере разработчика данный набор пикселей называется "bare soil".

<div class="thumb tnone"><div class="thumbinner" style="width:390px;"><a href="/images/wiki/qgis-sacp-sentinel2a/35-vidi_bare_soil.png" class="image"><img alt="" src="/images/wiki/qgis-sacp-sentinel2a/35-vidi_bare_soil.png" decoding="async" width="388" height="713" class="thumbimage"></a>  <div class="thumbcaption">Пиксельные подклассы почвы</div></div></div>

Следующим шагом будет непосредственное определение усыханий еловых насаждений; разбиение снимка на хвою и листву, травянистую растительность. В проекте используются следующие сокращения: h- хвоя l- листва d- усыхание gras- трава

Перед захватом необходимых групп пикселей сверим снимок со слоем лесоустройства. Включаем подписи по породам, это необходимо для того, чтобы понять местоположение выделов ели и сосны. Мертвопокровная сосна ухудшает качество дешифрирования, т.к цвет её пикселей частично совпадает с цветом пикселей усыхания, именно поэтому необходимо знать повыдельное расположение культур.

<div class="thumb tnone"><div class="thumbinner" style="width:1189px;"><a href="/images/wiki/qgis-sacp-sentinel2a/36-LU_sravnenie.png" class="image"><img alt="" src="/images/wiki/qgis-sacp-sentinel2a/36-LU_sravnenie.png" decoding="async" width="1187" height="855" class="thumbimage"></a>  <div class="thumbcaption">Наложение лесоустроительных материалов на космоснимок</div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:387px;"><a href="/images/wiki/qgis-sacp-sentinel2a/37-vegklass-lhgd.png" class="image"><img alt="" src="/images/wiki/qgis-sacp-sentinel2a/37-vegklass-lhgd.png" decoding="async" width="385" height="506" class="thumbimage"></a>  <div class="thumbcaption">Выбранные классы растительности</div></div></div>

После выбранных групп пикселей (ROI) мы можем сделать предпросмотр перед осуществлением классификации, для чего нажимаем на иконку «цветной плюс».

<div class="thumb tnone"><div class="thumbinner" style="width:309px;"><a href="/images/wiki/qgis-sacp-sentinel2a/38-prew.png" class="image"><img alt="" src="/images/wiki/qgis-sacp-sentinel2a/38-prew.png" decoding="async" width="307" height="45" class="thumbimage"></a>  <div class="thumbcaption">Предпросмотр</div></div></div>

После нажатия на эту иконку нажимаем на космоснимок для оценки результативности отбора ROI [![39 prosmotr.png](/images/wiki/qgis-sacp-sentinel2a/39_prosmotr.png)](/images/wiki/qgis-sacp-sentinel2a/39_prosmotr.png). После выбираем алгоритм классификации снимка:

<div class="thumb tnone"><div class="thumbinner" style="width:406px;"><a href="/images/wiki/qgis-sacp-sentinel2a/39.1_algoritm.png" class="image"><img alt="" src="/images/wiki/qgis-sacp-sentinel2a/39.1_algoritm.png" decoding="async" width="404" height="268" class="thumbimage"></a>  <div class="thumbcaption">Выбор алгоритма обработки</div></div></div>

- В работе был выбран алгоритм максимального правдоподобия. Перед выполнением классификации были залиты белым цветом группы пикселей застройки, дорог, сельскохозяйственных зон, голых почв, лугов, т.к в работе нас интересует исключительно лес.

<div class="thumb tnone"><div class="thumbinner" style="width:1182px;"><a href="/images/wiki/qgis-sacp-sentinel2a/40-maximum_lik.png" class="image"><img alt="" src="/images/wiki/qgis-sacp-sentinel2a/40-maximum_lik.png" decoding="async" width="1180" height="853" class="thumbimage"></a>  <div class="thumbcaption">Алгоритм- максимальное правдоподобие. Результат</div></div></div>

Следующим шагом заходим в настройки [![41-save settings.png](/images/wiki/qgis-sacp-sentinel2a/41-save_settings.png)](/images/wiki/qgis-sacp-sentinel2a/41-save_settings.png) и нажимаем на вкладку Processing:

<div class="thumb tnone"><div class="thumbinner" style="width:883px;"><a href="/images/wiki/qgis-sacp-sentinel2a/42-processing.png" class="image"><img alt="" src="/images/wiki/qgis-sacp-sentinel2a/42-processing.png" decoding="async" width="881" height="54" class="thumbimage"></a>  <div class="thumbcaption">Настройка вывода 1</div></div></div>

Здесь мы выставляем следующий параметр — RAM=1024 — и закрываем вкладку.

<div class="thumb tnone"><div class="thumbinner" style="width:846px;"><a href="/images/wiki/qgis-sacp-sentinel2a/43_RAM.png" class="image"><img alt="" src="/images/wiki/qgis-sacp-sentinel2a/43_RAM.png" decoding="async" width="844" height="54" class="thumbimage"></a>  <div class="thumbcaption">Настройка вывода 2</div></div></div>

Далее заходим на вкладку *classification output*, жмём *run*, создаём папку *classification* и сохраняем; жмём на кнопку *Cохранить* и ждём окончания процесса.

<div class="thumb tnone"><div class="thumbinner" style="width:408px;"><a href="/images/wiki/qgis-sacp-sentinel2a/44_outpoot.png" class="image"><img alt="" src="/images/wiki/qgis-sacp-sentinel2a/44_outpoot.png" decoding="async" width="406" height="59" class="thumbimage"></a>  <div class="thumbcaption">Вывод</div></div></div>

<i>\*при подготовке выяснилось, что первый канал «шумит», так что он был исключён из синтеза</i>

## <a id=".D0.9F.D0.BE.D0.BA.D0.B0.D0.B7.D0.B0.D1.82.D0.B5.D0.BB.D1.8C_.D1.83.D1.81.D0.BF.D0.B5.D1.88.D0.BD.D0.BE.D1.81.D1.82.D0.B8"></a><a id="Показатель_успешности"></a>Показатель успешности

Изначальный снимок + слой *лу2006* (лесоустройство 2006 г.). Фиолетовый цвет под слоем лесоустройства — предполагаемое усыхание.

<div class="thumb tnone"><div class="thumbinner" style="width:1282px;"><a href="/images/wiki/qgis-sacp-sentinel2a/Problem-snimok.png" class="image"><img alt="" src="/images/wiki/qgis-sacp-sentinel2a/Problem-snimok.png" decoding="async" width="1280" height="1024" class="thumbimage"></a>  <div class="thumbcaption">Космоснимок до алгоритма</div></div></div>

Классифицированный снимок:

<div class="thumb tnone"><div class="thumbinner" style="width:1282px;"><a href="/images/wiki/qgis-sacp-sentinel2a/Problem_classif.png" class="image"><img alt="" src="/images/wiki/qgis-sacp-sentinel2a/Problem_classif.png" decoding="async" width="1280" height="1024" class="thumbimage"></a>  <div class="thumbcaption">Классифицированный снимок.  Оранжевый цвет(def)- лесонарушение</div></div></div>

Попадание по породам:

<div class="thumb tnone"><div class="thumbinner" style="width:1282px;"><a href="/images/wiki/qgis-sacp-sentinel2a/Popadporod.png" class="image"><img alt="" src="/images/wiki/qgis-sacp-sentinel2a/Popadporod.png" decoding="async" width="1280" height="1024" class="thumbimage"></a>  <div class="thumbcaption">Совпадение выделов слоя лесоустройства с классифицированным снимком</div></div></div>

## <a id=".D0.92.D1.8B.D0.B2.D0.BE.D0.B4"></a><a id="Вывод"></a>Вывод

Ранее уже предпринималась попытка использования Semi-Automatic Classification Plugin для классификации космоснимка Landsat ([http://gis-lab.info/qa/landsat_qgis_scp.html](/qa/landsat_qgis_scp/)), и обработка была успешной. Однако, результаты после обработки снимка Sentinel-2a стали более чёткими, и совпадение с графическими материалами лесоустройства стало более точным. Данное отличие обусловлено параметрами видимых каналов космоснимков: у Landsat он 30 м, у Sentinel-2a — 10 м, поэтому использование Sentinel в работах лесохозяйственного направления будет более целесообразно. Снимки Sentinel-2a дают возможность отображения различий в состоянии растительности, в том числе, и временные изменения.

## <a id=".D0.9B.D0.B8.D1.82.D0.B5.D1.80.D0.B0.D1.82.D1.83.D1.80.D0.B0"></a><a id="Литература"></a>Литература

1.<http://semiautomaticclassificationmanual-v4.readthedocs.org/en/latest/Tutorials.html>

2.Видеоматериалы от Luca Congedo.

3.Карпачев А.П. Опыт классификации космоснимка Landsat с помощью Semi-Automatic Classification Plugin в QGIS [http://gis-lab.info/qa/landsat_qgis_scp.html](/qa/landsat_qgis_scp/)

4.Крылов А. М., Соболев А. А., Владимирова Н. А. Выявление очагов короеда-типографа в Московской области с использованием снимков Landsat //Вестник Московского государственного университета леса - Лесной вестник. – 2011. – №. 4. – С. 54-60

5.Крылов А.М., Владимирова Н.А., Малахова Е.Г. Использование свободных ГИС в системе дистанционного лесопатологического мониторинга // Вестник Московского государственного университета леса - Лесной Вестник, №1 2012. С. 148-152

6.Крылов А.М., Владимирова Н.А. Дистанционный мониторинг состояния лесов по данным космической съемки // "ГЕОМАТИКА" №3(12), 2011 г. с. 53-57
