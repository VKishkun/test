---
title: 'Краткое введение в ГИС. Часть 2: Векторные данные'
created: 2013-08-09
authors:
  - name: 'Алексей Еськов'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=15497'
forumThread: 14464
---

<a id="container"></a>

<table style="border-spacing:0;">
<tbody><tr>
<td style="background-color:#D3D3D3;border-top:0.5pt solid #000000;border-bottom:none;border-left:0.5pt solid #000000;border-right:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm; text-align:left;"><b>ГИС для преподавателей</b>
</td>
<td colspan="2" style="background-color:#D3D3D3;border-top:0.5pt solid #000000;border-bottom:none;border-left:0.5pt solid #000000;border-right:0.5pt solid #000000;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;"><b>Часть 2: Векторные данные</b>
</td></tr>
<tr>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;"><center><a href="/images/wiki/_shared/AGentleIntroductionToGIS_RU_html_m54b43492.png" class="image"><img alt="AGentleIntroductionToGIS RU html m54b43492.png" src="/images/wiki/_shared/AGentleIntroductionToGIS_RU_html_m54b43492.png" decoding="async" width="156" height="184"></a></center>
</td>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">Цель: Понимание векторных данных и их использования в ГИС.
<p><br>
Ключевые слова: Вектор, Точка, Полилиния, Полигон, Вершина, Геометрия, Масштаб, Качество Данных, Условные Обозначения, Источник Данных
</p>
</td></tr></tbody></table>

**Обзор:**

**Векторные данные** являются способом представления **объектов** реального мира в среде ГИС. Объект – это все, что Вы можете увидеть на ландшафте. Представьте себе, что Вы стоите на вершине холма. Глядя вниз, Вы различаете дома, дороги, деревья, реки и т.д. (см. Рисунок 14). Все это **объекты**, которые можно представить в ГИС-приложении. Векторные объекты имеют **атрибуты**, состоящие из текстовой и числовой информации, **описывающей** каждый объект.

[![AGentleIntroductionToGIS RU html 78417842.png](/images/wiki/gentle-intro-gis-2/AGentleIntroductionToGIS_RU_html_78417842.png)](/images/wiki/gentle-intro-gis-2/AGentleIntroductionToGIS_RU_html_78417842.png)

*Рисунок 14: Глядя на пейзаж, Вы можете различить основные объекты, такие как дома, дороги и деревья.*

Векторный объект имеет форму, записанную в виде **геометрии**. Геометрия состоит из одной или большего числа связанных **вершин**. Вершина описывает позицию в пространстве, используя оси **X**, **Y** и (возможно) **Z**. Геометрии, которые включают вертикальную ось Z, часто называются **2.5D**, т.к. они описывают только высоту или только глубину каждой вершины, но не оба параметра одновременно.

Если геометрия объекта состоит из единственной вершины, этот объект называется **точечным** (см. Рисунок 15 ниже). Когда геометрия состоит из двух и более вершин, формируется **полилиния** (см. Рисунок 16). Если первая вершина равна последней и вершин четыре и более, они составляют замкнутый **полигон** (см. Рисунок 17).

<table style="border-spacing:0;">
<tbody><tr>
<td colspan="3" style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;"><center><b>Точечный объект</b></center>
</td>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">
</td>
<td colspan="3" style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;"><center><b>Линейный объект</b></center>
</td>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">
</td>
<td colspan="3" style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;"><center><b>Полигональный объект</b></center>
</td></tr>
<tr>
<td colspan="3" style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;"><center><b>Геометрия точки</b></center>
</td>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">
</td>
<td colspan="3" style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;"><center><b>Геометрия линии</b></center>
</td>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">
</td>
<td colspan="3" style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;"><center><b>Геометрия полигона</b></center>
</td></tr>
<tr>
<td colspan="3" style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;"><center><a href="/images/wiki/gentle-intro-gis-2/AGentleIntroductionToGIS_RU_html_3ffcad67.png" class="image"><img alt="AGentleIntroductionToGIS RU html 3ffcad67.png" src="/images/wiki/gentle-intro-gis-2/AGentleIntroductionToGIS_RU_html_3ffcad67.png" decoding="async" width="194" height="171"></a></center>
</td>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">
</td>
<td colspan="3" style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;"><center><a href="/images/wiki/gentle-intro-gis-2/AGentleIntroductionToGIS_RU_html_m3d1b96b6.png" class="image"><img alt="AGentleIntroductionToGIS RU html m3d1b96b6.png" src="/images/wiki/gentle-intro-gis-2/AGentleIntroductionToGIS_RU_html_m3d1b96b6.png" decoding="async" width="265" height="161"></a></center>
</td>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">
</td>
<td colspan="3" style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;"><center><a href="/images/wiki/gentle-intro-gis-2/AGentleIntroductionToGIS_RU_html_4413516a.png" class="image"><img alt="AGentleIntroductionToGIS RU html 4413516a.png" src="/images/wiki/gentle-intro-gis-2/AGentleIntroductionToGIS_RU_html_4413516a.png" decoding="async" width="271" height="166"></a></center>
</td></tr>
<tr>
<td colspan="3" style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;"><center><b>Атрибуты точки (описание)</b></center>
</td>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">
</td>
<td colspan="3" style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;"><center><b>Атрибуты линии (описание)</b></center>
</td>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">
</td>
<td colspan="3" style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;"><center><b>Атрибуты полигона (описание)</b></center>
</td></tr>
<tr>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">№
</td>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">Имя
</td>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">Описание
</td>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">
</td>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">№
</td>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">Имя
</td>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">Описание
</td>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">
</td>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">№
</td>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">Имя
</td>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">Описание
</td></tr>
<tr>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">1
</td>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">Дерево
</td>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">Снаружи классной комнаты
</td>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">
</td>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">1
</td>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">Тропинка 1
</td>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">От класса до стадиона
</td>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">
</td>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">1
</td>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">Граница школы
</td>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">Линия школьного забора
</td></tr>
<tr>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">2
</td>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">Фонарь
</td>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">На выходе из школы
</td>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">
</td>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">2
</td>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">Тропинка 2
</td>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">От школьных ворот до зала
</td>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">
</td>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">2
</td>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">Футбольное поле
</td>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">Здесь мы играем в футбол
</td></tr>
<tr>
<td colspan="4" style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;"><i>Рисунок 15: Точечный объект, описываемый координатами X, Y и (возможно) Z. Атрибуты описывают каждую точку.</i>
</td>
<td colspan="4" style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;"><i>Рисунок 16: Полилиния – это последовательность связанных вершин. Каждая вершина имеет координаты X, Y и (возможно) Z. Атрибуты описывают каждую полилинию.</i>
</td>
<td colspan="3" style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;"><i>Рисунок 17: Полигон, как и полилиния, является последовательностью вершин. При этом, первая и последняя вершины всегда совпадают.</i>
</td></tr></tbody></table>

Взглянув на фотографию ландшафта еще раз, Вы сможете увидеть различные типы объектов в том виде, в каком их можно представить в геоинформационной системе (см. Рисунок 18 ниже).

**Подробнее о точечных объектах:**

Первая вещь, которую надо отметить, говоря о точках, – это условность выбора точечного представления объекта и его зависимость от масштаба. В качестве примера рассмотрим города. Если у Вас мелкомасштабная карта (т.е. она покрывает большую площадь), целесообразно будет представить города в виде точек. Тем не менее, в случае увеличения масштаба (приближения) лучше показать границы городов в виде полигонов. При выборе точек для представления объектов необходимо руководствоваться масштабом карты (как мелко показаны объекты), удобством (проще и быстрее поставить точку, нежели нарисовать полигон) и типом объектов (такие объекты, как телефонные столбы, не имеет смысла представлять в виде полигонов даже в крупном масштабе).

[![AGentleIntroductionToGIS RU html 74dbd571.png](/images/wiki/gentle-intro-gis-2/AGentleIntroductionToGIS_RU_html_74dbd571.png)](/images/wiki/gentle-intro-gis-2/AGentleIntroductionToGIS_RU_html_74dbd571.png)

<i>Рисунок 18: Представления объектов ландшафта в геоинформационной системе. Реки (синий цвет) и дороги (зеленый) могут быть представлены\
как линии, деревья (красный) как точки, а дома – как полигоны (белый).</i>

Как показано на Рисунке 15, точечный объект имеет значения X, Y и (возможно) Z. Значения X и Y зависят от используемой **системы координат** (СК). Координатные системы будут рассмотрены более подробно в дальнейшем содержании руководства. На данный момент уточним, что СК используются для указания конкретных местоположений на поверхности Земли. Одна из наиболее распространенных координатных систем – **географическая**, состоящая из **долготы** и **широты**. Линии долготы (меридианы) пролегают от Северного до Южного полюса. Линии широты (параллели) идут с Запада на Восток. Вы можете точно описать свое местонахождение за Земле с помощью значений долготы (X) и широты (Y). Если Вы сделаете соответствующее измерение для дерева или телефонного столба и отметите его на карте, Вы создадите точечный объект. Так как мы знаем, что поверхность Земли не является плоской, часто бывает полезно добавить значение Z для каждой точки. Оно показывает, насколько высоко точка находится над уровнем моря.

**Подробнее о полилиниях:**

Если точечный объект состоит из одной вершины, то **полилиния имеет две и более вершины**. Полилиния – это непрерывная линия, соединяющая последовательность вершин, как показано на Рисунке 16. Когда соединяются две вершины, создается линия. Когда к ним добавляются последующие вершины, получается «линия из линий», то есть **полилиния**. Полилинии используются для хранения геометрии линейных объектов, таких как дороги, реки, изолинии, маршруты и др. Иногда в добавление к основной геометрии для полилиний устанавливаются специальные правила. Например, горизонтали высот могут касаться друг друга (в случае отвесного склона), но никогда не должны пересекаться, а полилинии, используемые для хранения данных о дорожной сети, должны быть связаны в местах перекрестков. В некоторых ГИС-приложениях Вы можете устанавливать набор подобных правил для определенных типов объектов (т.е. дорог), и программа будет проверять полилинии на соответствие этим правилам. Мы рассмотрим эти правила в разделе «**Топология**».

Если волнистая полилиния имеет большие расстояния между вершинами, она может показаться угловатой или зубчатой, в зависимости от масштаба просмотра (см. Рисунок 19 ниже). Поэтому важно, чтобы полилинии были оцифрованы (отрисованы на компьютере) с такими расстояниями между вершинами, которые соответствовали бы масштабу предполагаемых карт.

**Атрибуты** полилиний описывают их свойства и характеристики. Например, полилиния дороги может иметь атрибуты, описывающие дорожное покрытие (асфальт, гравий и др.), количество полос, характер движения (одностороннее или двустороннее), и другие. ГИС может использовать эти атрибуты для присвоения полилиниям определенных цветов и стилей.

[![AGentleIntroductionToGIS RU html 644943a4.png](/images/wiki/gentle-intro-gis-2/AGentleIntroductionToGIS_RU_html_644943a4.png)](/images/wiki/gentle-intro-gis-2/AGentleIntroductionToGIS_RU_html_644943a4.png)

<i>Рисунок 19: Полилиния, отображенная в мелком масштабе (1:20 000 слева), может показаться гладкой и изогнутой. Приближенная в более крупном\
масштабе (1:500 справа), та же линия будет выглядеть угловатой.</i>

**Подробнее о полигональных объектах:**

Полигональные объекты соответствуют **замкнутым площадям**, таким как острова, озера, границы государств и др. Подобно полилиниям, полигоны состоят из серии вершин, связанных непрерывной линией. В то же время, полигон всегда показывает замкнутую площадь, поэтому первая и последняя вершины всегда совпадают! Полигоны часто имеют **общую геометрию**, например границы прилегающих полигонов. Многие ГИС-приложения имеют возможность проверки точности прилегания соседних полигонов. Мы изучим подобные возможности в разделе «**Топология**» данного руководства.

Подобно точкам и полилиниям, полигоны имеют свои **атрибуты**, описывающие каждый полигон. Например, полигонам государственных границ можно присвоить имена, численность населения и значения ВВП на душу населения.

**Векторные данные в слоях:**

Теперь, когда мы описали векторные данные, взглянем, как они управляются и используются в среде ГИС. Большинство ГИС-приложений группирует векторные объекты в **слои**. Объекты одного слоя имеют один тип геометрии (например, только точки) и один и тот же набор атрибутов (например, биологический вид и высота для точечного слоя деревьев). Допустим, Вы создали набор информации о тропинках, тогда он хранится в виде отдельного файла на жестком диске компьютера и показан в ГИС как отдельный слой. Это удобно, т.к. позволяет показать или скрыть все объекты слоя в ГИС-приложении с помощью единственного клика мышью.

**Редактирование векторных данных:**

ГИС-приложение позволяет создавать и изменять геометрию данных в слое. Этот процесс называется **оцифровкой**, и мы рассмотрим его более внимательно в последующем содержании руководства. Если слой содержит полигоны (например, сельско-хозяйственные дамбы), ГИС-приложение не позволит создавать линии в этом слое. Аналогично, если Вы хотите изменить форму объекта, то приложение позволит Вам это сделать только в том случае, если новая форма допустима. Например, он не позволит вам редактировать линию таким образом, чтобы она имела только одну вершину – как сказано выше, каждая линия должна иметь по крайней мере две вершины.

Создание и редактирование векторных данных является важной функцией ГИС, так как это

один из основных способов создания новых данных об интересующих Вас объектах. Например, вы отслеживаете речное загрязнение. Вы могли бы использовать ГИС для оцифровки всех ливневых водостоков в виде точечных объектов. Кроме того, можно оцифровать саму реку в виде полилинии. И наконец, вы можете взять пробы уровня кислотности вдоль течения реки и оцифровать места забора в виде точек.

Помимо создания собственных данных, существует множество бесплатных векторных данных, которыми Вы можете пользоваться. Например, Вы можете получить данные, обратившись в официальную картографическую службу своей страны.

**Масштаб и векторные данные:**

**Масштаб карты** – важная проблема, о которой необходимо помнить, работая с векторными данными в ГИС. Создание новых данных чаще всего происходит путем оцифровки существующих бумажных карт или съемкой на местности с помощью геодезического и GPS-оборудования. Карты имеют различные масштабы, и если Вы переносите векторные данные из карты в среду ГИС (например, оцифровывая бумажные карты), эти данные будут иметь те же проблемы, что и исходные данные. Пример показан ниже на Рисунках 20 и 21. Из-за неверно выбранного масштаба могут возникнуть многие проблемы. Например, использование векторных данных, показанных на Рисунке 20, для планирования заповедной части болота может привести к исключению важных частей болот из заповедника! С другой стороны, если Вы хотите создать региональную карту, эти данные могут быть достаточны, и Вы сохраните время и усилия при их создании.

<table style="border-spacing:0;">
<tbody><tr>
<td colspan="3" style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;"><a href="/images/wiki/gentle-intro-gis-2/AGentleIntroductionToGIS_RU_html_m7cd48e8.png" class="image"><img alt="AGentleIntroductionToGIS RU html m7cd48e8.png" src="/images/wiki/gentle-intro-gis-2/AGentleIntroductionToGIS_RU_html_m7cd48e8.png" decoding="async" width="919" height="349"></a>
</td></tr>
<tr>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;"><i>Рисунок 20: Векторные данные (красные линии), оцифрованные<br>с мелко-масштабной карты (1:1 000 000).</i>
</td>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">
</td>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.891cm;padding-right:0.191cm;"><i>Рисунок 21: Векторные данные (красные линии), оцифрованные<br>с крупно-масштабной карты (1:50 000).</i>
</td></tr></tbody></table>

**Условные обозначения:**

Когда Вы добавляете векторный слой на карту в ГИС-приложении, он отображается с помощью случайного цвета и базовых символов. Одно из больших преимуществ ГИС состоит в том, что Вы можете очень легко настраивать карту. ГИС-приложение позволяет выбирать цвета, соответствующие объектам (например, Вы можете настроить отображение слоя водных объектов голубым цветом). ГИС также позволяет изменить используемые символы. Так, если у Вас есть точечный слой деревьев, Вы можете отображать каждое дерево в виде маленькой картинки дерева вместо обычного круглого маркера, используемого при изначальной загрузке слоя в приложение (см. Рисунки 22-24 ниже).

[![AGentleIntroductionToGIS RU html m455f7ca4.png](/images/wiki/gentle-intro-gis-2/AGentleIntroductionToGIS_RU_html_m455f7ca4.png)](/images/wiki/gentle-intro-gis-2/AGentleIntroductionToGIS_RU_html_m455f7ca4.png)

*Рисунок 22: Когда слой (в данном случае слой деревьев)*

*загружается в первый раз, ГИС-приложение присваивает*

*ему базовый символ случайного цвета.*

[![AGentleIntroductionToGIS RU html m7fa6e1da.png](/images/wiki/gentle-intro-gis-2/AGentleIntroductionToGIS_RU_html_m7fa6e1da.png)](/images/wiki/gentle-intro-gis-2/AGentleIntroductionToGIS_RU_html_m7fa6e1da.png)

*Рисунок 23: Каждое ГИС-приложение имеет наборы символов,*

*которые можно выбирать для отображения слоев.*

[![AGentleIntroductionToGIS RU html 3cc85c91.png](/images/wiki/gentle-intro-gis-2/AGentleIntroductionToGIS_RU_html_3cc85c91.png)](/images/wiki/gentle-intro-gis-2/AGentleIntroductionToGIS_RU_html_3cc85c91.png)

*Рисунок 24: После изменения настроек гораздо проще*

*понять, что на карте изображены деревья.*

Условные обозначения – мощный инструмент для придания картам более «живого» вида и упрощения понимания данных, которыми располагает Ваша система. В следующей части («**Атрибутивные данные**») Вы подробнее узнаете, как символы помогают пользователю считывать данные с карты.

**Что мы можем делать с векторными данными в ГИС?**

На самом простом уровне мы можем использовать векторные данные в ГИС-приложении так же, как мы используем обычные топографическые карты. Реальные возможности ГИС начинают проявляться, когда вы начинаете задавать вопросы вроде «какие дома находятся в 100-летней зоне затопления близлежащей реки?», «где лучше разместить больницу, чтобы она была легко доступна как можно большему количеству людей?», «какие учащиеся проживают в определенном пригороде?» и т.д. ГИС является отличным инструментом для ответа на подобные вопросы с помощью векторных данных. Мы называем процесс ответа на такие вопросы **пространственным анализом**. В дальнейших разделах данного руководства мы рассмотрим пространственный анализ более детально.

**Распространенные проблемы с векторными данными:**

Работа с векторными данными связана с некоторыми проблемами. Мы уже упомянули вопрос различающихся масштабов. Также векторные данные требуют немалой работы и текущего обслуживания для поддержания точности и достоверности данных. Неточные данные могут появиться, когда инструменты для их создания неверно настроены или люди, создающие данные, были невнимательны, а также когда время и финансы не позволяют достаточной степени точности сбора данных, и т.д. Если Вы располагаете некачественными векторными данными, Вы часто можете обнаружить это, просматривая данные в ГИС-приложении. Например, Вы можете видеть **разрывы**, когда края прилегающих полигонов некорректно состыкованы (см. Рисунок 25 ниже). Когда линейный объект неточно прилегает к другому объекту, с которым он должен быть связан, например дорога не доходит до перекрестка или приток не впадает в реку, это также может вызвать проблемы. Рисунок 26 показывает, как выглядят подобные «**недолеты**» и «**перелеты**». Из-за возможности подобных ошибок очень важна внимательная и точная оцифровка. В последующем разделе «**Топология**» мы рассмотрим некоторые типы ошибок более детально.

[![AGentleIntroductionToGIS RU html 73001d67.png](/images/wiki/gentle-intro-gis-2/AGentleIntroductionToGIS_RU_html_73001d67.png)](/images/wiki/gentle-intro-gis-2/AGentleIntroductionToGIS_RU_html_73001d67.png)

<i>Рисунок 25: Когда вершины двух полигонов на их границах не совпадают, появляются разрывы. При мелком масштабе (слева) подобные ошибки\
могут быть не видны, но при более крупном масштабе можно увидеть небольшой пробел между двумя полигонами. </i>

[![AGentleIntroductionToGIS RU html 3bbfc10d.png](/images/wiki/gentle-intro-gis-2/AGentleIntroductionToGIS_RU_html_3bbfc10d.png)](/images/wiki/gentle-intro-gis-2/AGentleIntroductionToGIS_RU_html_3bbfc10d.png)

<i>Рисунок 26: «Недолеты» (1) случаются, когда оцифрованная векторная линия, которая должна соединяться с другой, немного не доходит\
до нее. «Перелеты» (2) появляются, когда линия пересекает другую линию, с которой она должна быть связана.</i>

**Что мы узнали?**

Закрепим изученный материал:

- **Векторные данные** служат для представления **объектов** реального мира в ГИС.
- Векторный объект может иметь один из следующих типов **геометрии**: **точка**, **линия** или **полигон**.
- Каждый векторный объект имеет **атрибутивные данные**, описывающие его.
- Геометрия объектов записана в виде **вершин**.
- Точечная геометрия состоит из **одной** **вершины** (**X,Y** и возможно **Z**).
- Линейная геометрия состоит из **двух и более** **вершин**, формирующих связанную линию.
- Полигональная геометрия состоит из **четырех и более вершин**, формирующих замкнутый контур, т.е. первая и последняя вершины всегда совпадают.
- Выбор типа геометрии зависит от масштаба, удобства и задач, которые должна решать ГИС.
- **Оцифровка** – это процесс создания цифровых векторных данных путем отрисовки в ГИС-приложении.
- Векторные данные связаны с такими проблемами качества данных, как «**перелеты**», «**недолеты**» и **разрывы**, и о них необходимо помнить.
- Векторные данные можно использовать для **пространственного анализа** в ГИС-приложении, например для поиска ближайшей к школе больницы.
- Концепция векторных геоданных кратко изложена на Рисунке 27.

[![AGentleIntroductionToGIS RU html m625a86ca.jpg](/images/wiki/gentle-intro-gis-2/AGentleIntroductionToGIS_RU_html_m625a86ca.jpg)](/images/wiki/gentle-intro-gis-2/AGentleIntroductionToGIS_RU_html_m625a86ca.jpg)

*Рисунок 27: Диаграмма, показывающая как ГИС-приложения работают с векторными данными.*

**Попробуйте сами!**

Ниже приведено несколько примеров практических заданий для Ваших учеников:

- Используя лист топографической карты (такой, как изображен на Рисунке 28), определить различные типы векторных данных и выделить их на карте.
- Подумайте, как Вы создали бы векторные объекты в ГИС для представления реальных объектов вокруг Вашего учебного заведения или дома. Создайте таблицу объектов и попросите учеников решить, какой тип геометрии лучше всего подойдет каждому объекту – точка, линия или полигон. Пример таблицы приведен ниже (Таблица 1).

[![AGentleIntroductionToGIS RU html m62586153.png](/images/wiki/gentle-intro-gis-2/AGentleIntroductionToGIS_RU_html_m62586153.png)](/images/wiki/gentle-intro-gis-2/AGentleIntroductionToGIS_RU_html_m62586153.png)

*Рисунок 28: На это карте можно найти два точечных, четыре линейных*

*и один полигональный объект.*

<table style="border-spacing:0;">
<tbody><tr>
<td style="background-color:#000000;border-top:0.5pt solid #000000;border-bottom:0.5pt solid #000000;border-left:0.5pt solid #000000;border-right:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;color:#FFFFFF">Объект реального мира
</td>
<td style="background-color:#000000;border:0.5pt solid #000000;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;color:#FFFFFF">Подходящий тип геометрии
</td></tr>
<tr>
<td style="border-top:0.5pt solid #000000;border-bottom:0.5pt solid #000000;border-left:0.5pt solid #000000;border-right:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">Футбольное поле
</td>
<td style="border:0.5pt solid #000000;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">
</td></tr>
<tr>
<td style="border-top:0.5pt solid #000000;border-bottom:0.5pt solid #000000;border-left:0.5pt solid #000000;border-right:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">Питьевые фонтаны
</td>
<td style="border:0.5pt solid #000000;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">
</td></tr>
<tr>
<td style="border-top:0.5pt solid #000000;border-bottom:0.5pt solid #000000;border-left:0.5pt solid #000000;border-right:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">Тропинки на территории
</td>
<td style="border:0.5pt solid #000000;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">
</td></tr></tbody></table>

*Таблица 1: Создайте подобную таблицу и попросите учеников заполнить колонку с типами геометрии*

**Если у Вас нет компьютера:**

Вы можете использовать топографическую карту и кальку для демонстрации концепции векторных данных.

**Дополнительные материалы:**

Руководство Пользователя QGIS включает более детальную информацию по работе с векторными данными в QGIS.

**Что дальше?**

В  [**следующем разделе**](/qa/gentle-intro-gis-3/ "Плавное введение в ГИС. Часть 3: Атрибутивные данные") мы подробнее рассмотрим **атрибутивные данные** и их возможности в области описания векторных данных.
