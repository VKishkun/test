---
title: 'Трансформация описания систем координат из формата MapInfo в WKT и PROJ.4'
created: 2014-08-31
authors:
  - name: 'trir'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=9318'
forumThread: 17377
---

*Примечание: для понимания статьи необходимо иметь представление о том, что такое система координат, датум, проекция, эллипсоид.*

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Введение](#Введение)
- [2 Формат описания СК в MapInfo](#Формат_описания_СК_в_MapInfo)
- [3 Формат описания датума в MapInfo](#Формат_описания_датума_в_MapInfo)
- [4 Примечания](#Примечания)
- [5 Ссылки](#Ссылки)

## <a id="Введение"></a>Введение

В настоящее время в среде ГИС самыми распространёнными форматами для описания систем координат являются WKT и PROJ.4.

**WKT** — ["Well-known text"](https://en.wikipedia.org/wiki/Well-known_text) — текстовый формат представления геометрии и описания систем координат. Также существует WKB (well-known binary) – двоичный аналог WKT. Данный формат впервые был официально представлен в документе [OGC 99-049](https://portal.opengeospatial.org/files/?artifact_id=829) (OGC — это Open GIS Consortium до 2004г и Open Geospatial Consortium после), в настоящее время актуальная редакция — [OGC 06-103r3](http://portal.opengeospatial.org/files/?artifact_id=18241) и проект новой редакции [OGC 12-063r2](https://portal.opengeospatial.org/files/?artifact_id=54797). Данный формат является частью технологии ["Simple Feature Access"](https://en.wikipedia.org/wiki/Simple_Features), созданной для предоставления общего интерфейса для обмена пространственными данными между различными программами и сервисами.

Компания ESRI использует несколько иную реализацию формата WKT для описания СК, она обычно называется **ESRI WKT** и используется, в частности, в ArcGIS.

Вторым по распространённости форматом описания СК является так называемая **строка в формате PROJ.4**, используемая библиотекой картографических проекций PROJ.4 и, соответственно, многочисленными программами и сервисами, поддерживающими эту библиотеку. Структура формата описана в документации ([1](http://trac.osgeo.org/proj/), [2](http://trac.osgeo.org/proj/wiki/GenParms)).

Описание СК в ГИС MapInfo находится в **mapinfo.prj**, структура этого формата изложена в документации MapInfo ([8.5(ru,pdf)](http://www.google.ru/url?sa=t&amp;rct=j&amp;q=&amp;esrc=s&amp;source=web&amp;cd=1&amp;cad=rja&amp;uact=8&amp;ved=0CBwQFjAA&amp;url=http%3A%2F%2Fwww.mapbasic.ru%2Fsoft%2F8.5%2FMI_UG.pdf&amp;ei=S9syVOWyEsr8ywO204Jw&amp;usg=AFQjCNFrGn7m9Kc1T2cj6CmlEPNIo7NaXg&amp;sig2=UMVg1coUa68ITdmi7VoRpw&amp;bvm=bv.76802529,d.bGQ), [10.5(en,pdf)](http://ftp.ntu.edu.tw/cpatch/gis/mapinfo/source/mipro105ug.pdf), [11.0(ru,pdf)](http://www.google.ru/url?sa=t&amp;rct=j&amp;q=&amp;esrc=s&amp;source=web&amp;cd=4&amp;cad=rja&amp;uact=8&amp;ved=0CC4QFjAD&amp;url=http%3A%2F%2Fservice.rintd.ru%2Fsites%2Fdefault%2Ffiles%2FMapInfo%2520Professional%252011.0.%2520%25D0%25A0%25D1%2583%25D0%25BA%25D0%25BE%25D0%25B2%25D0%25BE%25D0%25B4%25D1%2581%25D1%2582%25D0%25B2%25D0%25BE%2520%25D0%25BF%25D0%25BE%25D0%25BB%25D1%258C%25D0%25B7%25D0%25BE%25D0%25B2%25D0%25B0%25D1%2582%25D0%25B5%25D0%25BB%25D1%258F%2520-%25202011.pdf&amp;ei=S9syVOWyEsr8ywO204Jw&amp;usg=AFQjCNFIYwspK4Tp5IOppl4PsxcucJJ_GA&amp;sig2=urnGVQFWax5mzeNUHCOIww&amp;bvm=bv.76802529,d.bGQ), [12.0(en,pdf)](http://reference.mapinfo.com/software/mapinfo_pro/english/12.0/MapInfoProfessionalUserGuide.pdf)).

Примеры описания СК (WGS84.LL):

**OGC WKT**

```
GEOGCS["WGS 84",
    DATUM["WGS_1984",
        SPHEROID["WGS 84",6378137,298.257223563,
            AUTHORITY["EPSG","7030"]],
        AUTHORITY["EPSG","6326"]],
    PRIMEM["Greenwich",0,
        AUTHORITY["EPSG","8901"]],
    UNIT["degree",0.01745329251994328,
        AUTHORITY["EPSG","9122"]],
    AUTHORITY["EPSG","4326"]]
```

**ESRI WKT**

```
GEOGCS["GCS_WGS_1984",
    DATUM["D_WGS_1984",
        SPHEROID["WGS_1984",6378137,298.257223563]],
    PRIMEM["Greenwich",0],
    UNIT["Degree",0.017453292519943295]]
```

**PROJ.4**

```
+proj=longlat +ellps=WGS84 +datum=WGS84 +no_defs
```

**MapInfo**

```
"Долгота / Широта (WGS 84)", 1, 104
```

*Примечание: в описании OGC WKT часто встречается аббревиатура EPSG, она расшифровывается как "European Petroleum Survey Group", эта организация в настоящее время называется The International Association of Oil & Gas Producers (IOGP). IOGP ведёт базу данных систем координат, которая в настоящее время является стандартом de facto в сфере ГИС. Поэтому часто вместо полного описания СК достаточно указать её EPSG-код, который являются её ключом в базе данных.*

## <a id="Формат_описания_СК_в_MapInfo"></a>Формат описания СК в MapInfo

Рассмотрим формат описания СК в MapInfo. Начнём с уже указанной выше СК:

```
"Долгота / Широта (WGS 84)", 1, 104
```

Данную строку следует читать следующим образом: *Имя проекции*, *Тип проекции*, *Датум*

Тип проекции определяют последующие параметры, также существуют модификаторы этого параметра (модификатор + номер типа проекции). Типы проекции перечислены в документации (таблица 1).

<table class="wikitable collapsible" style="width:70%">
<tbody><tr>
<th colspan="13">Таблица  №1. Типы  проекций
</th></tr>
<tr>
<th>Название<br>проекции</th>
<th>Тип<br>проекции</th>
<th>Датум</th>
<th>Еди<br>ницы<br>изме<br>рения</th>
<th>Дол<br>гота<br>нуле<br>вая</th>
<th>Широ<br>та<br>нуле<br>вая</th>
<th>Стандарт<br>ная парал<br>лель 1</th>
<th>Стандарт<br>ная парал<br>лель 2</th>
<th>Ази<br>мут</th>
<th>Коэф<br>фици<br>ент</th>
<th>Восточ<br>ное<br>смеще<br>ние</th>
<th>Север<br>ное<br>смеще<br>ние</th>
<th>Диа<br>па<br>зон
</th></tr>
<tr>
<td>Долгота-Широта</td>
<td>1</td>
<td>Х</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>
</td></tr>
<tr>
<td>Равноплощадная цилиндрическая</td>
<td>2</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td></td>
<td>Х</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>
</td></tr>
<tr>
<td>Равноугольная коническая проекция Ламберта</td>
<td>3</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td></td>
<td></td>
<td>Х</td>
<td>Х</td>
<td>
</td></tr>
<tr>
<td>Равноплощадная азимутальная Ламберта (только в полярной области)</td>
<td>4</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>Х
</td></tr>
<tr>
<td>Равнопромежуточная коническая (только для полярных областей)</td>
<td>5</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>Х
</td></tr>
<tr>
<td>Равнопромежуточная коническая</td>
<td>6</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td>X</td>
<td>X</td>
<td></td>
<td></td>
<td>X</td>
<td>X</td>
<td>
</td></tr>
<tr>
<td>Косая Меркатора – Хотина</td>
<td>7</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td></td>
<td></td>
<td>X</td>
<td>X</td>
<td>X</td>
<td>X</td>
<td>
</td></tr>
<tr>
<td>Поперечная Меркатора</td>
<td>8</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td></td>
<td></td>
<td></td>
<td>X</td>
<td>X</td>
<td>X</td>
<td>
</td></tr>
<tr>
<td>Коническая равноплощадная Алберса</td>
<td>9</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td>X</td>
<td>X</td>
<td></td>
<td></td>
<td>X</td>
<td>X</td>
<td>
</td></tr>
<tr>
<td>Меркатора</td>
<td>10</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>
</td></tr>
<tr>
<td>Миллера</td>
<td>11</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>
</td></tr>
<tr>
<td>Робинсона</td>
<td>12</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>
</td></tr>
<tr>
<td>Мольвейде</td>
<td>13</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>
</td></tr>
<tr>
<td>Эккерта IV</td>
<td>14</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>
</td></tr>
<tr>
<td>Эккерта VI</td>
<td>15</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>
</td></tr>
<tr>
<td>Синусоидальная</td>
<td>16</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>
</td></tr>
<tr>
<td>Галла</td>
<td>17</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>
</td></tr>
<tr>
<td>Новозеландская картографическая</td>
<td>18</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>Х</td>
<td>Х</td>
<td>
</td></tr>
<tr>
<td>Равноугольная коническая Ламберта (для Бельгии 1972)</td>
<td>19</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td></td>
<td></td>
<td>Х</td>
<td>Х</td>
<td>
</td></tr>
<tr>
<td>Стереографическая</td>
<td>20</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td></td>
<td></td>
<td></td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td>
</td></tr>
<tr>
<td>Поперечная Меркатора (для голландской системы 34 для района Юланд-Фин)</td>
<td>21</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td></td>
<td></td>
<td></td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td>
</td></tr>
<tr>
<td>Поперечная Меркатора (зона 34 Голландии Съеланд)</td>
<td>22</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td></td>
<td></td>
<td></td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td>
</td></tr>
<tr>
<td>Поперечная Меркатора (34/35 зоны для Голландии: Борнхольм)</td>
<td>23</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td></td>
<td></td>
<td></td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td>
</td></tr>
<tr>
<td>Поперечная проекция Меркатора (для Финляндии KKJ)</td>
<td>24</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td></td>
<td></td>
<td></td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td>
</td></tr>
<tr>
<td>Косая Меркатора для Швейцарии</td>
<td>25</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>Х</td>
<td>Х</td>
<td>
</td></tr>
<tr>
<td>Региональная Меркатора</td>
<td>26</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td></td>
<td>Х</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>
</td></tr>
<tr>
<td>Поликоническая</td>
<td>27</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>Х</td>
<td>Х</td>
<td>
</td></tr>
<tr>
<td>Равнопромежуточная коническая</td>
<td>28</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>Х
</td></tr>
<tr>
<td>Равноплощадная азимутальная Ламберта</td>
<td>29</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>Х
</td></tr>
<tr>
<td>Кассини-Солднера</td>
<td>30</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td></td>
<td></td>
<td></td>
<td></td>
<td>Х</td>
<td>Х</td>
<td>
</td></tr>
<tr>
<td>Двойная стереографическая</td>
<td>31</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td></td>
<td></td>
<td></td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td>
</td></tr>
<tr>
<td>Косая равноугольная коническая проекция Кровак (JTSKc)</td>
<td>32</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td>X</td>
<td></td>
<td>X</td>
<td></td>
<td>Х</td>
<td>Х</td>
<td>
</td></tr>
<tr>
<td>Равнопромежуточная цилиндрическая</td>
<td>33</td>
<td>Х</td>
<td>Х</td>
<td>Х</td>
<td></td>
<td>Х</td>
<td></td>
<td></td>
<td></td>
<td>Х</td>
<td>Х</td>
<td>
</td></tr></tbody></table>

<table class="wikitable collapsible" style="width:70%">
<tbody><tr>
<th colspan="13">Таблица  №2. Модификаторы типа проекции
</th></tr>
<tr>
<td align="center" style="background:#f0f0f0;"><b>Значение</b>
</td>
<td align="center" style="background:#f0f0f0;"><b>Определение</b>
</td>
<td align="center" style="background:#f0f0f0;"><b>Параметры</b>
</td></tr>
<tr>
<td>1000</td>
<td>Система с аффинных преобразованиями</td>
<td>Спецификатор аффинных единиц и коэффициенты следуют после основных параметров для системы
</td></tr>
<tr>
<td>2000</td>
<td>Система с явно заданными границами</td>
<td>Значения границ следуют после основных параметров для системы
</td></tr>
<tr>
<td>3000</td>
<td>Система с аффинными преобразованиями и границами</td>
<td>Параметры аффинных преобразований следуют за параметрами системы, а границы следуют за параметрами аффинных преобразований
</td></tr>
</tbody></table>

<table class="wikitable collapsible" style="width:70%">
<tbody><tr>
<th colspan="13">Таблица  №3. Соответствие типов проекции
</th></tr>
<tr>
<td align="center" style="background:#f0f0f0;"><b>№</b>
</td>
<td align="center" style="background:#f0f0f0;"><b>Название</b>
</td>
<td align="center" style="background:#f0f0f0;"><b>Название (рус.)</b>
</td>
<td align="center" style="background:#f0f0f0;"><b>WKT</b>
</td>
<td align="center" style="background:#f0f0f0;"><b>EPSG</b>
</td>
<td align="center" style="background:#f0f0f0;"><b>PROJ.4</b>
</td></tr>
<tr>
<td>1</td>
<td>Longitude/Latitude</td>
<td>Долгота-Широта</td>
<td></td>
<td>4326, 9659</td>
<td>lonlat
</td></tr>
<tr>
<td>2</td>
<td>Cylindrical Equal-Area</td>
<td>Равноплощадная цилиндрическая</td>
<td></td>
<td>9835 (+x_0=0 +y_0=0)</td>
<td>cea
</td></tr>
<tr>
<td>3</td>
<td>Lambert Conformal Conic</td>
<td>Равноугольная коническая проекция Ламберта</td>
<td>Lambert conformal conic</td>
<td>9801, 9802</td>
<td>lcc
</td></tr>
<tr>
<td>4</td>
<td>Lambert Azimuthal Equal-Area (polar aspect only)</td>
<td>Равноплощадная азимутальная Ламберта (только в полярной области)</td>
<td></td>
<td>9820</td>
<td>laea
</td></tr>
<tr>
<td>5</td>
<td>Azimuthal Equidistant (polar aspect only)</td>
<td>Равнопромежуточная коническая (только для полярных областей)</td>
<td>Azimuthal or Planar Projections ?</td>
<td>4326?</td>
<td>aeqd
</td></tr>
<tr>
<td>6</td>
<td>Equidistant Conic, also known as Simple Conic</td>
<td>Равнопромежуточная коническая</td>
<td></td>
<td>54027</td>
<td>eqdc
</td></tr>
<tr>
<td>7</td>
<td>Hotine Oblique Mercator</td>
<td>Косая Меркатора – Хотина</td>
<td>Oblique Mercator</td>
<td>9812, 9815</td>
<td>omerc
</td></tr>
<tr>
<td>8</td>
<td>Transverse Mercator, (also known as Gauss-Kruger)</td>
<td>Поперечная Меркатора</td>
<td>Gauss-Kruger, Transverse Mercator</td>
<td>9807, 9808</td>
<td>tmerc
</td></tr>
<tr>
<td>9</td>
<td>Albers Equal-Area Conic</td>
<td>Коническая равноплощадная Алберса</td>
<td>Albers conic equal-area</td>
<td>9822</td>
<td>aea
</td></tr>
<tr>
<td>10</td>
<td>Mercator</td>
<td>Меркатора</td>
<td>Mercator</td>
<td>9804, 9805</td>
<td>merc
</td></tr>
<tr>
<td>11</td>
<td>Miller Cylindrical</td>
<td>Миллера</td>
<td></td>
<td>54003</td>
<td>mill
</td></tr>
<tr>
<td>12</td>
<td>Robinson</td>
<td>Робинсона</td>
<td></td>
<td>54030</td>
<td>robin
</td></tr>
<tr>
<td>13</td>
<td>Mollweide</td>
<td>Мольвейде</td>
<td></td>
<td>54009</td>
<td>moll
</td></tr>
<tr>
<td>14</td>
<td>Eckert IV</td>
<td>Эккерта IV</td>
<td></td>
<td>54012</td>
<td>eck4
</td></tr>
<tr>
<td>15</td>
<td>Eckert VI</td>
<td>Эккерта VI</td>
<td></td>
<td>54010</td>
<td>eck6
</td></tr>
<tr>
<td>16</td>
<td>Sinusoidal</td>
<td>Синусоидальная</td>
<td></td>
<td>54008</td>
<td>sinu
</td></tr>
<tr>
<td>17</td>
<td>Gall</td>
<td>Галла</td>
<td></td>
<td>54016</td>
<td>gall
</td></tr>
<tr>
<td>18</td>
<td>New Zealand Map Grid</td>
<td>Новозеландская картографическая</td>
<td></td>
<td>27200</td>
<td>nzmg
</td></tr>
<tr>
<td>19</td>
<td>Lambert Conformal Conic (modified for Belgium 1972)</td>
<td>Равноугольная коническая Ламберта (для Бельгии 1972)</td>
<td></td>
<td></td>
<td>lcca
</td></tr>
<tr>
<td>20</td>
<td>Stereographic</td>
<td>Стереографическая</td>
<td>Stereographic</td>
<td>54026</td>
<td>stere
</td></tr>
<tr>
<td>21</td>
<td>Transverse Mercator, (modified for Danish System 34 Jylland-Fyn)</td>
<td>Поперечная Меркатора (для голландской системы 34 для района Юланд-Фин)</td>
<td>Transverse Mercator?</td>
<td></td>
<td>
</td></tr>
<tr>
<td>22</td>
<td>Transverse Mercator, (modified for Danish System 34 Sjaelland)</td>
<td>Поперечная Меркатора (зона 34 Голландии Съеланд)</td>
<td>Transverse Mercator?</td>
<td></td>
<td>
</td></tr>
<tr>
<td>23</td>
<td>Transverse Mercator, (modified for Danish System 34/45 Bornholm)</td>
<td>Поперечная Меркатора (34/35 зоны для Голландии: Борнхольм)</td>
<td>Transverse Mercator?</td>
<td></td>
<td>
</td></tr>
<tr>
<td>24</td>
<td>Transverse Mercator, (modified for Finnish KKJ)</td>
<td>Поперечная проекция Меркатора (для Финляндии KKJ)</td>
<td>Transverse Mercator?</td>
<td></td>
<td>
</td></tr>
<tr>
<td>25</td>
<td>Swiss Oblique Mercator</td>
<td>Косая Меркатора для Швейцарии</td>
<td>Transverse Mercator?</td>
<td>9815</td>
<td>somerc
</td></tr>
<tr>
<td>26</td>
<td>Regional Mercator</td>
<td>Региональная Меркатора</td>
<td></td>
<td></td>
<td>merc
</td></tr>
<tr>
<td>27</td>
<td>Polyconic</td>
<td>Поликоническая</td>
<td>American Polyconic ?</td>
<td>9818</td>
<td>poly
</td></tr>
<tr>
<td>28</td>
<td>Azimuthal Equidistant (all origin latitudes)</td>
<td>Равнопромежуточная коническая</td>
<td></td>
<td>4326?</td>
<td>aeqd
</td></tr>
<tr>
<td>29</td>
<td>Lambert Azimuthal Equal-Area</td>
<td>Равноплощадная азимутальная Ламберта</td>
<td>Lambert Azimuthal Equal Area</td>
<td>9820</td>
<td>laea
</td></tr>
<tr>
<td>30</td>
<td>Cassini-Soldner</td>
<td>Кассини-Солднера</td>
<td>Cassini-Soldner</td>
<td>9806</td>
<td>cass
</td></tr>
<tr>
<td>31</td>
<td>Double Stereographic</td>
<td>Двойная стереографическая</td>
<td>Oblique stereographic</td>
<td>9809</td>
<td>sterea
</td></tr>
<tr>
<td>32</td>
<td>Krovak Oblique Conformal Conic (JTSKc)</td>
<td>Косая равноугольная коническая проекция Кровак (JTSKc)</td>
<td></td>
<td>9819</td>
<td>krovak
</td></tr>
<tr>
<td>33</td>
<td>Equidistant Cylindrical</td>
<td>Равнопромежуточная цилиндрическая</td>
<td></td>
<td>9842</td>
<td>eqc
</td></tr>
</tbody></table>

<table class="wikitable collapsible" style="width:70%">
<tbody><tr>
<th colspan="13">Таблица  №4. Список  Датумов (3 параметра)
</th></tr>
<tr>
<td align="center" style="background:#f0f0f0;"><b>Datum</b>
</td>
<td align="center" style="background:#f0f0f0;"><b>Datum_Name</b>
</td>
<td align="center" style="background:#f0f0f0;"><b>Ellipsoid_Name</b>
</td>
<td align="center" style="background:#f0f0f0;"><b>ShiftX</b>
</td>
<td align="center" style="background:#f0f0f0;"><b>ShiftY</b>
</td>
<td align="center" style="background:#f0f0f0;"><b>ShiftZ</b>
</td></tr>
<tr>
<td>1</td>
<td>Adindan</td>
<td>CLARKE80</td>
<td>-162</td>
<td>-12</td>
<td>206
</td></tr>
<tr>
<td>2</td>
<td>Afgooye</td>
<td>KRASSOVSKY</td>
<td>-43</td>
<td>-163</td>
<td>45
</td></tr>
<tr>
<td>3</td>
<td>AinelAbd1970</td>
<td>INTERNATIONAL</td>
<td>-150</td>
<td>-251</td>
<td>-2
</td></tr>
<tr>
<td>4</td>
<td>Anna1Astro1965</td>
<td>AUSTRALIAN</td>
<td>-491</td>
<td>-22</td>
<td>435
</td></tr>
<tr>
<td>5</td>
<td>Arc1950</td>
<td>MOD1_CLARKE80</td>
<td>-143</td>
<td>-90</td>
<td>-294
</td></tr>
<tr>
<td>6</td>
<td>Arc1960</td>
<td>CLARKE80</td>
<td>-160</td>
<td>-8</td>
<td>-300
</td></tr>
<tr>
<td>7</td>
<td>AscensionIsland1958</td>
<td>INTERNATIONAL</td>
<td>-207</td>
<td>107</td>
<td>52
</td></tr>
<tr>
<td>8</td>
<td>AstroBeacon "E"</td>
<td>INTERNATIONAL</td>
<td>145</td>
<td>75</td>
<td>-272
</td></tr>
<tr>
<td>9</td>
<td>AstroB4SorolAtoll</td>
<td>INTERNATIONAL</td>
<td>114</td>
<td>-116</td>
<td>-333
</td></tr>
<tr>
<td>10</td>
<td>AstroDOS71/4</td>
<td>INTERNATIONAL</td>
<td>-320</td>
<td>550</td>
<td>-494
</td></tr>
<tr>
<td>11</td>
<td>AstronomicStation1952</td>
<td>INTERNATIONAL</td>
<td>124</td>
<td>-234</td>
<td>-25
</td></tr>
<tr>
<td>12</td>
<td>AustralianGeodetic1966</td>
<td>AUSTRALIAN</td>
<td>-133</td>
<td>-48</td>
<td>148
</td></tr>
<tr>
<td>13</td>
<td>AustralianGeodetic1984</td>
<td>AUSTRALIAN</td>
<td>-134</td>
<td>-48</td>
<td>149
</td></tr>
<tr>
<td>14</td>
<td>Bellevue(IGN)</td>
<td>INTERNATIONAL</td>
<td>-127</td>
<td>-769</td>
<td>472
</td></tr>
<tr>
<td>15</td>
<td>Bermuda1957</td>
<td>CLARKE66</td>
<td>-73</td>
<td>213</td>
<td>296
</td></tr>
<tr>
<td>16</td>
<td>BogotaObservatory</td>
<td>INTERNATIONAL</td>
<td>307</td>
<td>304</td>
<td>-318
</td></tr>
<tr>
<td>17</td>
<td>CampoInchauspe</td>
<td>INTERNATIONAL</td>
<td>-148</td>
<td>136</td>
<td>90
</td></tr>
<tr>
<td>18</td>
<td>CantonAstro1966</td>
<td>INTERNATIONAL</td>
<td>298</td>
<td>-304</td>
<td>-375
</td></tr>
<tr>
<td>19</td>
<td>Cape</td>
<td>CLARKE80</td>
<td>-136</td>
<td>-108</td>
<td>-292
</td></tr>
<tr>
<td>20</td>
<td>CapeCanaveral</td>
<td>CLARKE66</td>
<td>-2</td>
<td>150</td>
<td>181
</td></tr>
<tr>
<td>21</td>
<td>Carthage</td>
<td>CLARKE80</td>
<td>-263</td>
<td>6</td>
<td>431
</td></tr>
<tr>
<td>22</td>
<td>Chatham1971</td>
<td>INTERNATIONAL</td>
<td>175</td>
<td>-38</td>
<td>113
</td></tr>
<tr>
<td>23</td>
<td>ChuaAstro</td>
<td>INTERNATIONAL</td>
<td>-134</td>
<td>229</td>
<td>-29
</td></tr>
<tr>
<td>24</td>
<td>CorregoAlegre</td>
<td>INTERNATIONAL</td>
<td>-206</td>
<td>172</td>
<td>-6
</td></tr>
<tr>
<td>25</td>
<td>Djakarta(Batavia)</td>
<td>BESSEL</td>
<td>-377</td>
<td>681</td>
<td>-50
</td></tr>
<tr>
<td>26</td>
<td>DOS1968</td>
<td>INTERNATIONAL</td>
<td>230</td>
<td>-199</td>
<td>-752
</td></tr>
<tr>
<td>27</td>
<td>EasterIsland1967</td>
<td>INTERNATIONAL</td>
<td>211</td>
<td>147</td>
<td>111
</td></tr>
<tr>
<td>28</td>
<td>European1950</td>
<td>INTERNATIONAL</td>
<td>-87</td>
<td>-98</td>
<td>-121
</td></tr>
<tr>
<td>29</td>
<td>European1979</td>
<td>INTERNATIONAL</td>
<td>-86</td>
<td>-98</td>
<td>-119
</td></tr>
<tr>
<td>30</td>
<td>GandajikaBase</td>
<td>INTERNATIONAL</td>
<td>-133</td>
<td>-321</td>
<td>50
</td></tr>
<tr>
<td>31</td>
<td>GeodeticDatum1949</td>
<td>INTERNATIONAL</td>
<td>84</td>
<td>-22</td>
<td>209
</td></tr>
<tr>
<td>32</td>
<td>GRS67</td>
<td>GRS67</td>
<td>0</td>
<td>0</td>
<td>0
</td></tr>
<tr>
<td>33</td>
<td>GRS80</td>
<td>GRS80</td>
<td>0</td>
<td>0</td>
<td>0
</td></tr>
<tr>
<td>34</td>
<td>Guam1963</td>
<td>CLARKE66</td>
<td>-100</td>
<td>-248</td>
<td>259
</td></tr>
<tr>
<td>35</td>
<td>GUX1Astro</td>
<td>INTERNATIONAL</td>
<td>252</td>
<td>-209</td>
<td>-751
</td></tr>
<tr>
<td>36</td>
<td>HitoXVIII1963</td>
<td>INTERNATIONAL</td>
<td>16</td>
<td>196</td>
<td>93
</td></tr>
<tr>
<td>37</td>
<td>Hjorsey1955</td>
<td>INTERNATIONAL</td>
<td>-73</td>
<td>46</td>
<td>-86
</td></tr>
<tr>
<td>38</td>
<td>HongKong1963</td>
<td>INTERNATIONAL</td>
<td>-156</td>
<td>-271</td>
<td>-189
</td></tr>
<tr>
<td>39</td>
<td>Hu-Tzu-Shan</td>
<td>INTERNATIONAL</td>
<td>-634</td>
<td>-549</td>
<td>-201
</td></tr>
<tr>
<td>40</td>
<td>Indian(Thailand/Vietnam)</td>
<td>EVEREST</td>
<td>214</td>
<td>836</td>
<td>303
</td></tr>
<tr>
<td>41</td>
<td>Indian(Bangladesh</td>
<td>EVEREST</td>
<td>289</td>
<td>734</td>
<td>257
</td></tr>
<tr>
<td>42</td>
<td>Ireland1965</td>
<td>MOD_AIRY</td>
<td>506</td>
<td>-122</td>
<td>611
</td></tr>
<tr>
<td>43</td>
<td>ISTS073Astro1969</td>
<td>INTERNATIONAL</td>
<td>208</td>
<td>-435</td>
<td>-229
</td></tr>
<tr>
<td>44</td>
<td>JohnstonIsland1961</td>
<td>INTERNATIONAL</td>
<td>191</td>
<td>-77</td>
<td>-204
</td></tr>
<tr>
<td>45</td>
<td>Kandawala</td>
<td>EVEREST</td>
<td>-97</td>
<td>787</td>
<td>86
</td></tr>
<tr>
<td>46</td>
<td>KerguelenIsland</td>
<td>INTERNATIONAL</td>
<td>145</td>
<td>-187</td>
<td>103
</td></tr>
<tr>
<td>47</td>
<td>Kertau1948</td>
<td>MOD1_EVEREST</td>
<td>-11</td>
<td>851</td>
<td>5
</td></tr>
<tr>
<td>48</td>
<td>L.C.5Astro</td>
<td>CLARKE66</td>
<td>42</td>
<td>124</td>
<td>147
</td></tr>
<tr>
<td>49</td>
<td>Liberia1964</td>
<td>CLARKE80</td>
<td>-90</td>
<td>40</td>
<td>88
</td></tr>
<tr>
<td>50</td>
<td>Luzon(Philippines)</td>
<td>CLARKE66</td>
<td>-133</td>
<td>-77</td>
<td>-51
</td></tr>
<tr>
<td>51</td>
<td>Luzon(MindanaoIsland)</td>
<td>CLARKE66</td>
<td>-133</td>
<td>-79</td>
<td>-72
</td></tr>
<tr>
<td>52</td>
<td>Mahe1971</td>
<td>CLARKE80</td>
<td>41</td>
<td>-220</td>
<td>-134
</td></tr>
<tr>
<td>53</td>
<td>MarcoAstro</td>
<td>INTERNATIONAL</td>
<td>-289</td>
<td>-124</td>
<td>60
</td></tr>
<tr>
<td>54</td>
<td>Massawa</td>
<td>BESSEL</td>
<td>639</td>
<td>405</td>
<td>60
</td></tr>
<tr>
<td>55</td>
<td>Merchich</td>
<td>MOD2_CLARKE80</td>
<td>31</td>
<td>146</td>
<td>47
</td></tr>
<tr>
<td>56</td>
<td>MidwayAstro1961</td>
<td>INTERNATIONAL</td>
<td>912</td>
<td>-58</td>
<td>1227
</td></tr>
<tr>
<td>57</td>
<td>Minna</td>
<td>CLARKE80</td>
<td>-92</td>
<td>-93</td>
<td>122
</td></tr>
<tr>
<td>58</td>
<td>Nahrwan(MasirahIsland)</td>
<td>CLARKE80</td>
<td>-247</td>
<td>-148</td>
<td>369
</td></tr>
<tr>
<td>59</td>
<td>Nahrwan(Un.ArabEmirates)</td>
<td>CLARKE80</td>
<td>-249</td>
<td>-156</td>
<td>381
</td></tr>
<tr>
<td>60</td>
<td>Nahrwan(SaudiArabia)</td>
<td>CLARKE80</td>
<td>-231</td>
<td>-196</td>
<td>482
</td></tr>
<tr>
<td>61</td>
<td>Naparima</td>
<td>INTERNATIONAL</td>
<td>-2</td>
<td>374</td>
<td>172
</td></tr>
<tr>
<td>62</td>
<td>NAD27(ContinentalUS)</td>
<td>CLARKE66</td>
<td>-8</td>
<td>160</td>
<td>176
</td></tr>
<tr>
<td>63</td>
<td>NAD27(Alaska)</td>
<td>CLARKE66</td>
<td>-5</td>
<td>135</td>
<td>172
</td></tr>
<tr>
<td>64</td>
<td>NAD27(Bahamas)</td>
<td>CLARKE66</td>
<td>-4</td>
<td>154</td>
<td>178
</td></tr>
<tr>
<td>65</td>
<td>NAD27(SanSalvador)</td>
<td>CLARKE66</td>
<td>1</td>
<td>140</td>
<td>165
</td></tr>
<tr>
<td>66</td>
<td>NAD27(Canada)</td>
<td>CLARKE66</td>
<td>-10</td>
<td>158</td>
<td>187
</td></tr>
<tr>
<td>67</td>
<td>NAD27(CanalZone)</td>
<td>CLARKE66</td>
<td>0</td>
<td>125</td>
<td>201
</td></tr>
<tr>
<td>68</td>
<td>NAD27(Caribbean)</td>
<td>CLARKE66</td>
<td>-7</td>
<td>152</td>
<td>178
</td></tr>
<tr>
<td>69</td>
<td>NAD27(CentralAmerica)</td>
<td>CLARKE66</td>
<td>0</td>
<td>125</td>
<td>194
</td></tr>
<tr>
<td>70</td>
<td>NAD27(Cuba)</td>
<td>CLARKE66</td>
<td>-9</td>
<td>152</td>
<td>178
</td></tr>
<tr>
<td>71</td>
<td>NAD27(Greenland)</td>
<td>CLARKE66</td>
<td>11</td>
<td>114</td>
<td>195
</td></tr>
<tr>
<td>72</td>
<td>NAD27(Mexico)</td>
<td>CLARKE66</td>
<td>-12</td>
<td>130</td>
<td>190
</td></tr>
<tr>
<td>73</td>
<td>NAD27(Michigan)</td>
<td>MOD_CLARKE66</td>
<td>-8</td>
<td>160</td>
<td>176
</td></tr>
<tr>
<td>74</td>
<td>NAD83</td>
<td>GRS80</td>
<td>0</td>
<td>0</td>
<td>0
</td></tr>
<tr>
<td>75</td>
<td>Observatorio1966</td>
<td>INTERNATIONAL</td>
<td>-425</td>
<td>-169</td>
<td>81
</td></tr>
<tr>
<td>76</td>
<td>OldEgyptian</td>
<td>HELMERT</td>
<td>-130</td>
<td>110</td>
<td>-13
</td></tr>
<tr>
<td>77</td>
<td>OldHawaiian</td>
<td>CLARKE66</td>
<td>61</td>
<td>-285</td>
<td>-181
</td></tr>
<tr>
<td>78</td>
<td>Oman</td>
<td>CLARKE80</td>
<td>-346</td>
<td>-1</td>
<td>224
</td></tr>
<tr>
<td>79</td>
<td>OrdnanceSurveyGreatBrit.</td>
<td>AIRY</td>
<td>375</td>
<td>-111</td>
<td>431
</td></tr>
<tr>
<td>80</td>
<td>PicodelasNieves</td>
<td>INTERNATIONAL</td>
<td>-307</td>
<td>-92</td>
<td>127
</td></tr>
<tr>
<td>81</td>
<td>PitcairnAstro1967</td>
<td>INTERNATIONAL</td>
<td>185</td>
<td>165</td>
<td>42
</td></tr>
<tr>
<td>82</td>
<td>ProvisionalSouthAmerican</td>
<td>INTERNATIONAL</td>
<td>-288</td>
<td>175</td>
<td>-376
</td></tr>
<tr>
<td>83</td>
<td>PuertoRico</td>
<td>CLARKE66</td>
<td>11</td>
<td>72</td>
<td>-101
</td></tr>
<tr>
<td>84</td>
<td>QatarNational</td>
<td>INTERNATIONAL</td>
<td>-128</td>
<td>-283</td>
<td>22
</td></tr>
<tr>
<td>85</td>
<td>Qornoq</td>
<td>INTERNATIONAL</td>
<td>164</td>
<td>138</td>
<td>-189
</td></tr>
<tr>
<td>86</td>
<td>Reunion</td>
<td>INTERNATIONAL</td>
<td>94</td>
<td>-948</td>
<td>-1262
</td></tr>
<tr>
<td>87</td>
<td>Rome1940</td>
<td>INTERNATIONAL</td>
<td>-225</td>
<td>-65</td>
<td>9
</td></tr>
<tr>
<td>88</td>
<td>Santo(DOS)</td>
<td>INTERNATIONAL</td>
<td>170</td>
<td>42</td>
<td>84
</td></tr>
<tr>
<td>89</td>
<td>SaoBraz</td>
<td>INTERNATIONAL</td>
<td>-203</td>
<td>141</td>
<td>53
</td></tr>
<tr>
<td>90</td>
<td>SapperHill1943</td>
<td>INTERNATIONAL</td>
<td>-355</td>
<td>16</td>
<td>74
</td></tr>
<tr>
<td>91</td>
<td>Schwarzeck</td>
<td>MOD1_BESSEL</td>
<td>616</td>
<td>97</td>
<td>-251
</td></tr>
<tr>
<td>92</td>
<td>SouthAmerican1969</td>
<td>SOUTH_AMERICAN</td>
<td>-57</td>
<td>1</td>
<td>-41
</td></tr>
<tr>
<td>93</td>
<td>SouthAsia</td>
<td>MOD_FISCHER60</td>
<td>7</td>
<td>-10</td>
<td>-26
</td></tr>
<tr>
<td>94</td>
<td>SoutheastBase</td>
<td>INTERNATIONAL</td>
<td>-499</td>
<td>-249</td>
<td>314
</td></tr>
<tr>
<td>95</td>
<td>SouthwestBase</td>
<td>INTERNATIONAL</td>
<td>-104</td>
<td>167</td>
<td>-38
</td></tr>
<tr>
<td>96</td>
<td>Timbalai1948</td>
<td>EVEREST</td>
<td>-689</td>
<td>691</td>
<td>-46
</td></tr>
<tr>
<td>97</td>
<td>Tokyo</td>
<td>BESSEL</td>
<td>-128</td>
<td>481</td>
<td>664
</td></tr>
<tr>
<td>98</td>
<td>TristanAstro1968</td>
<td>INTERNATIONAL</td>
<td>-632</td>
<td>438</td>
<td>-609
</td></tr>
<tr>
<td>99</td>
<td>VitiLevu1916</td>
<td>CLARKE80</td>
<td>51</td>
<td>391</td>
<td>-36
</td></tr>
<tr>
<td>100</td>
<td>Wake-Eniwetok1960</td>
<td>HOUGH</td>
<td>101</td>
<td>52</td>
<td>-39
</td></tr>
<tr>
<td>101</td>
<td>WGS60</td>
<td>WGS60</td>
<td>0</td>
<td>0</td>
<td>0
</td></tr>
<tr>
<td>102</td>
<td>WGS66</td>
<td>WGS66</td>
<td>0</td>
<td>0</td>
<td>0
</td></tr>
<tr>
<td>103</td>
<td>WGS72</td>
<td>WGS72</td>
<td>0</td>
<td>8</td>
<td>10
</td></tr>
<tr>
<td>104</td>
<td>WGS84</td>
<td>WGS84</td>
<td>0</td>
<td>0</td>
<td>0
</td></tr>
<tr>
<td>105</td>
<td>Yacare</td>
<td>INTERNATIONAL</td>
<td>-155</td>
<td>171</td>
<td>37
</td></tr>
<tr>
<td>106</td>
<td>Zanderij</td>
<td>INTERNATIONAL</td>
<td>-265</td>
<td>120</td>
<td>-358
</td></tr>
<tr>
<td>107</td>
<td>NTF(Greenwichmeridian)</td>
<td>CLARKE80_IGN</td>
<td>-168</td>
<td>-60</td>
<td>320
</td></tr>
<tr>
<td>108</td>
<td>European1987</td>
<td>INTERNATIONAL</td>
<td>-83</td>
<td>-96</td>
<td>-113
</td></tr>
<tr>
<td>109</td>
<td>NetherlandsBessel</td>
<td>BESSEL</td>
<td>593</td>
<td>26</td>
<td>478
</td></tr>
<tr>
<td>110</td>
<td>BelgiumHayford</td>
<td>INTERNATIONAL</td>
<td>81</td>
<td>120</td>
<td>129
</td></tr>
<tr>
<td>111</td>
<td>NWGL10</td>
<td>WGS72</td>
<td>-1</td>
<td>15</td>
<td>1
</td></tr>
<tr>
<td>112</td>
<td>RT90(Sweden)</td>
<td>BESSEL</td>
<td>498</td>
<td>-36</td>
<td>568
</td></tr>
<tr>
<td>113</td>
<td>Lisboa(DLx)</td>
<td>INTERNATIONAL</td>
<td>-303</td>
<td>-62</td>
<td>105
</td></tr>
<tr>
<td>114</td>
<td>Melrica1973(D73)</td>
<td>INTERNATIONAL</td>
<td>-223</td>
<td>110</td>
<td>37
</td></tr>
<tr>
<td>115</td>
<td>EUREF89</td>
<td>GRS80</td>
<td>0</td>
<td>0</td>
<td>0
</td></tr>
<tr>
<td>116</td>
<td>GDA94</td>
<td>GRS80</td>
<td>0</td>
<td>0</td>
<td>0
</td></tr>
<tr>
<td>117</td>
<td>NZGD2000</td>
<td>GRS80</td>
<td>0</td>
<td>0</td>
<td>0
</td></tr>
<tr>
<td>118</td>
<td>AmericanSamoa</td>
<td>CLARKE66</td>
<td>-115</td>
<td>118</td>
<td>426
</td></tr>
<tr>
<td>119</td>
<td>AntiguaIslandAstro1943</td>
<td>CLARKE80</td>
<td>-270</td>
<td>13</td>
<td>62
</td></tr>
<tr>
<td>120</td>
<td>AyabelleLighthouse</td>
<td>CLARKE80</td>
<td>-79</td>
<td>-129</td>
<td>145
</td></tr>
<tr>
<td>121</td>
<td>BukitRimpah</td>
<td>BESSEL</td>
<td>-384</td>
<td>664</td>
<td>-48
</td></tr>
<tr>
<td>122</td>
<td>Estonia1937</td>
<td>BESSEL</td>
<td>374</td>
<td>150</td>
<td>588
</td></tr>
<tr>
<td>123</td>
<td>Dabola</td>
<td>CLARKE80</td>
<td>-83</td>
<td>37</td>
<td>124
</td></tr>
<tr>
<td>124</td>
<td>DeceptionIsland</td>
<td>CLARKE80</td>
<td>260</td>
<td>12</td>
<td>-147
</td></tr>
<tr>
<td>125</td>
<td>FortThomas1955</td>
<td>CLARKE80</td>
<td>-7</td>
<td>215</td>
<td>225
</td></tr>
<tr>
<td>126</td>
<td>GraciosaBaseSW1948</td>
<td>INTERNATIONAL</td>
<td>-104</td>
<td>167</td>
<td>-38
</td></tr>
<tr>
<td>127</td>
<td>HeratNorth</td>
<td>INTERNATIONAL</td>
<td>-333</td>
<td>-222</td>
<td>114
</td></tr>
<tr>
<td>128</td>
<td>Hermannskogel</td>
<td>BESSEL</td>
<td>682</td>
<td>-203</td>
<td>480
</td></tr>
<tr>
<td>129</td>
<td>Indian(Pakistan)</td>
<td>EVEREST_PAKISTAN</td>
<td>283</td>
<td>682</td>
<td>231
</td></tr>
<tr>
<td>130</td>
<td>Indian1954</td>
<td>EVEREST</td>
<td>217</td>
<td>823</td>
<td>299
</td></tr>
<tr>
<td>131</td>
<td>Indian1960</td>
<td>EVEREST</td>
<td>198</td>
<td>881</td>
<td>317
</td></tr>
<tr>
<td>132</td>
<td>Indian1975</td>
<td>EVEREST</td>
<td>210</td>
<td>814</td>
<td>289
</td></tr>
<tr>
<td>133</td>
<td>Indonesian1974</td>
<td>INDONESIAN</td>
<td>-24</td>
<td>-15</td>
<td>5
</td></tr>
<tr>
<td>134</td>
<td>ISTS061Astro1968</td>
<td>INTERNATIONAL</td>
<td>-794</td>
<td>119</td>
<td>-298
</td></tr>
<tr>
<td>135</td>
<td>KusaieAstro1951</td>
<td>INTERNATIONAL</td>
<td>647</td>
<td>1777</td>
<td>-1124
</td></tr>
<tr>
<td>136</td>
<td>Leigon</td>
<td>CLARKE80</td>
<td>-130</td>
<td>29</td>
<td>364
</td></tr>
<tr>
<td>137</td>
<td>MontserratIsl.Astro1958</td>
<td>CLARKE80</td>
<td>174</td>
<td>359</td>
<td>365
</td></tr>
<tr>
<td>138</td>
<td>M'Poraloko</td>
<td>CLARKE80</td>
<td>-74</td>
<td>-130</td>
<td>42
</td></tr>
<tr>
<td>139</td>
<td>NorthSahara1959</td>
<td>CLARKE80</td>
<td>-186</td>
<td>-93</td>
<td>310
</td></tr>
<tr>
<td>140</td>
<td>ObservatorioMeteor.1939</td>
<td>INTERNATIONAL</td>
<td>-425</td>
<td>-169</td>
<td>81
</td></tr>
<tr>
<td>141</td>
<td>Point58</td>
<td>CLARKE80</td>
<td>-106</td>
<td>-129</td>
<td>165
</td></tr>
<tr>
<td>142</td>
<td>PointeNoire1948</td>
<td>CLARKE80</td>
<td>-148</td>
<td>51</td>
<td>-291
</td></tr>
<tr>
<td>143</td>
<td>PortoSanto1936</td>
<td>INTERNATIONAL</td>
<td>-499</td>
<td>-249</td>
<td>314
</td></tr>
<tr>
<td>144</td>
<td>SelvagemGrande1938</td>
<td>INTERNATIONAL</td>
<td>-289</td>
<td>-124</td>
<td>60
</td></tr>
<tr>
<td>145</td>
<td>SierraLeone1960</td>
<td>CLARKE80</td>
<td>-88</td>
<td>4</td>
<td>101
</td></tr>
<tr>
<td>146</td>
<td>S-JTSK</td>
<td>BESSEL</td>
<td>589</td>
<td>76</td>
<td>480
</td></tr>
<tr>
<td>147</td>
<td>TananariveObservatory1925</td>
<td>INTERNATIONAL</td>
<td>-189</td>
<td>-242</td>
<td>-91
</td></tr>
<tr>
<td>148</td>
<td>Voirol1874</td>
<td>CLARKE80</td>
<td>-73</td>
<td>-247</td>
<td>227
</td></tr>
<tr>
<td>149</td>
<td>Voirol1960</td>
<td>CLARKE80</td>
<td>-123</td>
<td>-206</td>
<td>219
</td></tr>
<tr>
<td>150</td>
<td>Hartbeesthoek94</td>
<td>WGS84</td>
<td>0</td>
<td>0</td>
<td>0
</td></tr>
<tr>
<td>151</td>
<td>ATS77</td>
<td>ATS77</td>
<td>0</td>
<td>0</td>
<td>0
</td></tr>
<tr>
<td>152</td>
<td>JGD2000</td>
<td>GRS80</td>
<td>0</td>
<td>0</td>
<td>0
</td></tr>
<tr>
<td>153</td>
<td>HGRS87</td>
<td>GRS80</td>
<td>-199.87</td>
<td>74.79</td>
<td>246.62
</td></tr>
<tr>
<td>154</td>
<td>Beijing 1954</td>
<td>KRASSOVSKY</td>
<td>-31.4</td>
<td>144.3</td>
<td>81.2
</td></tr>
</tbody></table>

<table class="wikitable collapsible" style="width:70%">
<tbody><tr>
<th colspan="13">Таблица  №5. Список  Датумов (7 параметров)
</th></tr>
<tr>
<td align="center" style="background:#f0f0f0;"><b>Datum_</b>
</td>
<td align="center" style="background:#f0f0f0;"><b>Datum_<br>Name</b>
</td>
<td align="center" style="background:#f0f0f0;"><b>Ellipsoid_<br>Name</b>
</td>
<td align="center" style="background:#f0f0f0;"><b>ShiftX</b>
</td>
<td align="center" style="background:#f0f0f0;"><b>ShiftY</b>
</td>
<td align="center" style="background:#f0f0f0;"><b>ShiftZ</b>
</td>
<td align="center" style="background:#f0f0f0;"><b>RotationX</b>
</td>
<td align="center" style="background:#f0f0f0;"><b>RotationY</b>
</td>
<td align="center" style="background:#f0f0f0;"><b>RotationZ</b>
</td>
<td align="center" style="background:#f0f0f0;"><b>scale_ppm</b>
</td>
<td align="center" style="background:#f0f0f0;"><b>Prime_<br>Meridian</b>
</td></tr>
<tr>
<td>1000</td>
<td>DHDN (Potsdam/<br>Rauenberg)</td>
<td>BESSEL</td>
<td>582</td>
<td>105</td>
<td>414</td>
<td>-1.04</td>
<td>-0.35</td>
<td>3.08</td>
<td>8.3</td>
<td>0
</td></tr>
<tr>
<td>1001</td>
<td>Pulkovo 1942</td>
<td>KRASSOVSKY</td>
<td>24</td>
<td>-123</td>
<td>-94</td>
<td>-0.02</td>
<td>0.25</td>
<td>0.13</td>
<td>1.1</td>
<td>0
</td></tr>
<tr>
<td>1002</td>
<td>NTF (Paris<br>meridian)</td>
<td>CLARKE80_IGN</td>
<td>-168</td>
<td>-60</td>
<td>320</td>
<td>0</td>
<td>0</td>
<td>0</td>
<td>0</td>
<td>2.337229167
</td></tr>
<tr>
<td>1003</td>
<td>CH 1903 (Switzerland)</td>
<td>BESSEL</td>
<td>660.077</td>
<td>13.551</td>
<td>369.344</td>
<td>0.804816</td>
<td>0.577692</td>
<td>0.952236</td>
<td>5.66</td>
<td>0
</td></tr>
<tr>
<td>1004</td>
<td>HD72 (Hungarian<br>Datum<br>of 1972)</td>
<td>GRS67</td>
<td>-56</td>
<td>75.77</td>
<td>15.31</td>
<td>-0.37</td>
<td>-0.2</td>
<td>-0.21</td>
<td>-1.01</td>
<td>0
</td></tr>
<tr>
<td>1005</td>
<td>Cape (South Africa)</td>
<td>WGS84</td>
<td>-134.73</td>
<td>-110.92</td>
<td>-292.66</td>
<td>0</td>
<td>0</td>
<td>0</td>
<td>1</td>
<td>0
</td></tr>
<tr>
<td>1006</td>
<td>Australia National (AGD84)</td>
<td>AUSTRALIAN</td>
<td>-117.763</td>
<td>-51.51</td>
<td>139.061</td>
<td>-0.292</td>
<td>-0.443</td>
<td>-0.277</td>
<td>-0.191</td>
<td>0
</td></tr>
<tr>
<td>1007</td>
<td>Australia A.C.T. (AGD66)</td>
<td>AUSTRALIAN</td>
<td>-129.193</td>
<td>-41.212</td>
<td>130.73</td>
<td>-0.246</td>
<td>-0.374</td>
<td>-0.329</td>
<td>-2.955</td>
<td>0
</td></tr>
<tr>
<td>1008</td>
<td>Australia Tasmania (AGD66)</td>
<td>AUSTRALIAN</td>
<td>-120.271</td>
<td>-64.543</td>
<td>161.632</td>
<td>-0.2175</td>
<td>0.0672</td>
<td>0.1291</td>
<td>2.4985</td>
<td>0
</td></tr>
<tr>
<td>1009</td>
<td>Australia Victoria/NSW (AGD66)</td>
<td>AUSTRALIAN</td>
<td>-119.353</td>
<td>-48.301</td>
<td>139.484</td>
<td>-0.415</td>
<td>-0.26</td>
<td>-0.437</td>
<td>-0.613</td>
<td>0
</td></tr>
<tr>
<td>1010</td>
<td>New Zealand Geodetic Datum 1949</td>
<td>INTERNATIONAL</td>
<td>59.47</td>
<td>-5.04</td>
<td>187.44</td>
<td>-0.47</td>
<td>0.1</td>
<td>-1.024</td>
<td>-4.5993</td>
<td>0
</td></tr>
<tr>
<td>1011</td>
<td>Sweden (RT 90)</td>
<td>BESSEL</td>
<td>419.3836</td>
<td>99.3335</td>
<td>591.3451</td>
<td>-0.850389</td>
<td>-1.817277</td>
<td>7.862238</td>
<td>-0.99496</td>
<td>0
</td></tr>
<tr>
<td>1012</td>
<td>Russia PZ90</td>
<td>PZ90</td>
<td>-1.08</td>
<td>-0.27</td>
<td>-0.9</td>
<td>0</td>
<td>0</td>
<td>-0.16</td>
<td>-0.12</td>
<td>0
</td></tr>
<tr>
<td>1013</td>
<td>Russia SK42</td>
<td>PZ90</td>
<td>23.92</td>
<td>-141.27</td>
<td>-80.9</td>
<td>0</td>
<td>-0.35</td>
<td>-0.82</td>
<td>-0.12</td>
<td>0
</td></tr>
<tr>
<td>1014</td>
<td>Russia SK95</td>
<td>PZ90</td>
<td>24.82</td>
<td>-131.21</td>
<td>-82.66</td>
<td>0</td>
<td>0</td>
<td>-0.16</td>
<td>-0.12</td>
<td>0
</td></tr>
<tr>
<td>1015</td>
<td>Tokyo97</td>
<td>BESSEL</td>
<td>-146.414</td>
<td>507.337</td>
<td>680.507</td>
<td>0</td>
<td>0</td>
<td>0</td>
<td>0</td>
<td>0
</td></tr>
<tr>
<td>1016</td>
<td>KKJ</td>
<td>INTER<br>NATIONAL</td>
<td>-96.062</td>
<td>-82.428</td>
<td>-121.754</td>
<td>-4.801</td>
<td>-0.345</td>
<td>1.376</td>
<td>1.496</td>
<td>0
</td></tr>
<tr>
<td>1017</td>
<td>Xian 1980</td>
<td>XIAN_1980</td>
<td>24</td>
<td>-123</td>
<td>-94</td>
<td>-0.02</td>
<td>-0.25</td>
<td>0.13</td>
<td>1.1</td>
<td>0
</td></tr>
<tr>
<td>1018</td>
<td>Lithuanian<br>Pulkovo<br>1942</td>
<td>KRASSOVSKY</td>
<td>-40.59527</td>
<td>-18.54979</td>
<td>-69.33956</td>
<td>-2.508</td>
<td>-1.8319</td>
<td>2.6114</td>
<td>-4.2991</td>
<td>0
</td></tr>
<tr>
<td>1019</td>
<td>Belgian<br>1972 7<br>Parameter</td>
<td>INTERNATIONAL</td>
<td>-99.059</td>
<td>53.322</td>
<td>-112.486</td>
<td>-0.419</td>
<td>0.83</td>
<td>-1.885</td>
<td>0.999999</td>
<td>0
</td></tr>
</tbody></table>

<table class="wikitable collapsible">
<tbody><tr>
<th colspan="13">Таблица  №6. Соответствие параметров
</th></tr>
<tr>
<td align="center" style="background:#f0f0f0;"><b>Тип проекции</b>
</td>
<td align="center" style="background:#f0f0f0;"><b>Coordinate operation method</b>
</td>
<td align="center" style="background:#f0f0f0;"><b>EPSG</b>
</td>
<td align="center" style="background:#f0f0f0;"><b>PROJ.4</b>
</td></tr>
<tr>
<td>датум</td>
<td>Datum</td>
<td></td>
<td>+datum
</td></tr>
<tr>
<td>Ед. измерения</td>
<td>Unit</td>
<td></td>
<td>+units
</td></tr>
<tr>
<td>Нулевая долгота</td>
<td>longitude of natural origin</td>
<td>8802</td>
<td>+lon_0
</td></tr>
<tr>
<td>Нулевая широта</td>
<td>latitude of natural origin</td>
<td>8801</td>
<td>+lat_0
</td></tr>
<tr>
<td>Стандартная параллель 1</td>
<td>latitude of 1st standard parallel</td>
<td>8823</td>
<td>+lat_1
</td></tr>
<tr>
<td>Стандартная параллель 2</td>
<td>latitude of 2nd standard parallel</td>
<td>8824</td>
<td>+lat_2
</td></tr>
<tr>
<td>Азимут</td>
<td>azimuth of initial line</td>
<td>8813</td>
<td>+alpha
</td></tr>
<tr>
<td>Масштабный множитель</td>
<td>scale factor at natural origin</td>
<td>8805</td>
<td>+k_0 (+k)
</td></tr>
<tr>
<td>Восточное смещение</td>
<td>false easting</td>
<td>8806</td>
<td>+x_0
</td></tr>
<tr>
<td>Северное смещение</td>
<td>false northing</td>
<td>8807</td>
<td>+y_0
</td></tr>
<tr>
<td>Охват</td>
<td></td>
<td></td>
<td>
</td></tr></tbody></table>

<table class="wikitable collapsible" style="width:70%">
<tbody><tr>
<th colspan="13">Таблица  №7. Единицы измерений
</th></tr>
<tr>
<td align="center" style="background:#f0f0f0;"><b>№</b>
</td>
<td align="center" style="background:#f0f0f0;"><b>Units</b>
</td>
<td align="center" style="background:#f0f0f0;"><b>Ru_name</b>
</td>
<td align="center" style="background:#f0f0f0;"><b>proj</b>
</td></tr>
<tr>
<td>0</td>
<td>Miles</td>
<td>мили</td>
<td>mi
</td></tr>
<tr>
<td>1</td>
<td>Kilometers</td>
<td>Километры</td>
<td>km
</td></tr>
<tr>
<td>2</td>
<td>Inches</td>
<td>Дюймы</td>
<td>in
</td></tr>
<tr>
<td>3</td>
<td>Feet (also called International Feet)</td>
<td>Фут (также называется международный фут) Один международный фут равен точно 30.48 см</td>
<td>ft
</td></tr>
<tr>
<td>4</td>
<td>Yards</td>
<td>ярд</td>
<td>yd
</td></tr>
<tr>
<td>5</td>
<td>Millimeters</td>
<td>миллиметры</td>
<td>mm
</td></tr>
<tr>
<td>6</td>
<td>Centimeters</td>
<td>Сантиметры</td>
<td>cm
</td></tr>
<tr>
<td>7</td>
<td>Meters</td>
<td>метры</td>
<td>m
</td></tr>
<tr>
<td>8</td>
<td>US Survey Feet (used for 1927 State Plane)</td>
<td>геодезический фут США (принятый для плановых систем штатов 1927) один геодезический фут США равен точно 12/39.37 метра или прблизительно 30.48006 см</td>
<td>us-ft
</td></tr>
<tr>
<td>9</td>
<td>Nautical Miles</td>
<td>морская миля (одна морская миля равно точно 1852 метрам)</td>
<td>kmi
</td></tr>
<tr>
<td>30</td>
<td>Links</td>
<td>линк</td>
<td>link
</td></tr>
<tr>
<td>31</td>
<td>Chains</td>
<td>чейн</td>
<td>ch
</td></tr>
<tr>
<td>32</td>
<td>Rods</td>
<td>род</td>
<td>
</td></tr>
</tbody></table>

Рассмотрим ещё один пример

```
"МСК-66 зона 1, 6 градусная", 8, 1001, 7, 60.05, 0, 1, 1500000, -5911057.63
```

Данную строку следует читать следующим образом (и попробуем сразу переводить в строку PROJ.4): *Имя проекции*, *Тип проекции*(Таблица №1=+proj=tmerc), *Датум* (Таблица №2=+ellps=krass +towgs84=24,-123,-94,-0.02,0.25,0.13,1.1), *Единицы измерения* (Таблица №7=+units=m), Нулевая широта, Нулевая долгота (Таблица №6=+lon_0=60.05 +lat_0=0), Масштабный множитель (Таблица №6=+k=1), Восточное смещение, Северное смещение (Таблица №6=+x_0=1500000 +y_0=-5911057.63)

```
+proj=tmerc +lat_0=0 +lon_0=60.05 +k=1 +x_0=1500000 +y_0=-5911057.63 +ellps=krass +towgs84=24,-123,-94,-0.02,0.25,0.13,1.1 +units=m +no_defs
```

## <a id="Формат_описания_датума_в_MapInfo"></a>Формат описания датума в MapInfo

Вам может встретиться описание СК, где в качестве номера датума будет стоять "9999" или подобный номер, которого нет в таблице — это номер пользовательского датума.

```
"МСК-27 зона 1", 8, 9999, 3, 23.57, -140.95, -79.8, 0, -0.35, -0.79, -0.22, 0, 7, 130.71666666666, 0, 1, 1300000, -4916586.44
```

Описание датума имеет следующую структуру:\
9999, НомерЭллипсоида, dX, dY, dZ, EX, EY, EZ, m, ОсновнойМеридиан\
Или упрощённая форма:\
999, НомерЭллипсоида, dX, dY, dZ

Этим параметрам ответствуют TOWGS84(WKT) и towgs84(PROJ.4), ОсновнойМеридиан это PRIMEM(WKT) и pm(PROJ.4)

<table class="wikitable collapsible">
<tbody><tr>
<th colspan="13">Таблица  №8. Список эллипсоидов*
</th></tr>
<tr>
<td>Number</td>
<td>Ellipsoid</td>
<td>a</td>
<td>1/f</td>
<td>epsg**
</td></tr>
<tr>
<td>0</td>
<td>GRS 80</td>
<td>6378137</td>
<td>298.2572221</td>
<td>7019
</td></tr>
<tr>
<td>1</td>
<td>WGS 72</td>
<td>6378135</td>
<td>298.26</td>
<td>7043
</td></tr>
<tr>
<td>2</td>
<td>Australian</td>
<td>6378160</td>
<td>298.25</td>
<td>7003
</td></tr>
<tr>
<td>3</td>
<td>Krassovsky</td>
<td>6378245</td>
<td>298.3</td>
<td>7024
</td></tr>
<tr>
<td>4</td>
<td>International 1924</td>
<td>6378388</td>
<td>297</td>
<td>7022
</td></tr>
<tr>
<td>5</td>
<td>Hayford</td>
<td>6378388</td>
<td>297</td>
<td>7022
</td></tr>
<tr>
<td>6</td>
<td>Clarke 1880</td>
<td>6378249.145</td>
<td>293.465</td>
<td>7012
</td></tr>
<tr>
<td>7</td>
<td>Clarke 1866</td>
<td>6378206.4</td>
<td>294.9786982</td>
<td>7008
</td></tr>
<tr>
<td>8</td>
<td>Clarke 1866 (modified for Michigan)</td>
<td>6378450.047</td>
<td>294.9786982</td>
<td>7009
</td></tr>
<tr>
<td>9</td>
<td>Airy 1930</td>
<td>6377563.396</td>
<td>299.3249646</td>
<td>7001
</td></tr>
<tr>
<td>10</td>
<td>Bessel 1841</td>
<td>6377397.155</td>
<td>299.1528128</td>
<td>7004
</td></tr>
<tr>
<td>11</td>
<td>Everest 1830</td>
<td>6377276.345</td>
<td>300.8017</td>
<td>7015
</td></tr>
<tr>
<td>12</td>
<td>Sphere</td>
<td>6370997</td>
<td>0</td>
<td>7035
</td></tr>
<tr>
<td>13</td>
<td>Airy 1930 (modified for Ireland 1965)</td>
<td>6377340.189</td>
<td>299.3249646</td>
<td>7002
</td></tr>
<tr>
<td>14</td>
<td>Bessel 1841 (modified for Schwarzeck)</td>
<td>6377483.865</td>
<td>299.1528128</td>
<td>7006
</td></tr>
<tr>
<td>15</td>
<td>Clarke 1880 (modified for Arc 1950)</td>
<td>6378249.145</td>
<td>293.4663076</td>
<td>7013
</td></tr>
<tr>
<td>16</td>
<td>Clarke 1880 (modified for Merchich)</td>
<td>6378249.2</td>
<td>293.46598</td>
<td>7014
</td></tr>
<tr>
<td>17</td>
<td>Everest 1830 (modified for Kertau)</td>
<td>6377304.063</td>
<td>300.8017</td>
<td>7018
</td></tr>
<tr>
<td>18</td>
<td>Fischer 1960</td>
<td>6378166</td>
<td>298.3</td>
<td>-1
</td></tr>
<tr>
<td>19</td>
<td>Fischer 1960 (modified for South Asia)</td>
<td>6378155</td>
<td>298.3</td>
<td>-1
</td></tr>
<tr>
<td>20</td>
<td>Fischer 1968</td>
<td>6378150</td>
<td>298.3</td>
<td>-1
</td></tr>
<tr>
<td>21</td>
<td>GRS 67</td>
<td>6378160</td>
<td>298.2471674</td>
<td>7036
</td></tr>
<tr>
<td>22</td>
<td>Helmert 1906</td>
<td>6378200</td>
<td>298.3</td>
<td>7020
</td></tr>
<tr>
<td>23</td>
<td>Hough</td>
<td>6378270</td>
<td>297</td>
<td>7053
</td></tr>
<tr>
<td>24</td>
<td>South American</td>
<td>6378160</td>
<td>298.25</td>
<td>7050
</td></tr>
<tr>
<td>25</td>
<td>War Office</td>
<td>6378300.583</td>
<td>296</td>
<td>7029
</td></tr>
<tr>
<td>26</td>
<td>WGS 60</td>
<td>6378165</td>
<td>298.3</td>
<td>-1
</td></tr>
<tr>
<td>27</td>
<td>WGS 66</td>
<td>6378145</td>
<td>298.25</td>
<td>7025
</td></tr>
<tr>
<td>28</td>
<td>WGS 84</td>
<td>6378137</td>
<td>298.2572236</td>
<td>7030
</td></tr>
<tr>
<td>30</td>
<td>Clarke 1880 (modified for IGN)</td>
<td>6378249.2</td>
<td>293.4660213</td>
<td>7011
</td></tr>
<tr>
<td>31</td>
<td>IAG 75</td>
<td>6378140</td>
<td>298.257222</td>
<td>7049
</td></tr>
<tr>
<td>32</td>
<td>MERIT 83</td>
<td>6378137</td>
<td>298.257</td>
<td>-1
</td></tr>
<tr>
<td>33</td>
<td>New International 1967</td>
<td>6378157.5</td>
<td>298.25</td>
<td>-1
</td></tr>
<tr>
<td>34</td>
<td>Walbeck</td>
<td>6376896</td>
<td>302.78</td>
<td>-1
</td></tr>
<tr>
<td>35</td>
<td>Bessel 1841 (modified for NGO 1948)</td>
<td>6377492.018</td>
<td>299.15281</td>
<td>7005
</td></tr>
<tr>
<td>36</td>
<td>Clarke 1858</td>
<td>6378293.639</td>
<td>294.26068</td>
<td>7007
</td></tr>
<tr>
<td>37</td>
<td>Clarke 1880 (modified for Jamaica)</td>
<td>6378249.136</td>
<td>293.46631</td>
<td>7013
</td></tr>
<tr>
<td>38</td>
<td>Clarke 1880 (modified for Palestine)</td>
<td>6378300.79</td>
<td>293.46623</td>
<td>7010
</td></tr>
<tr>
<td>39</td>
<td>Everest 1830 (modified for Timbalai)</td>
<td>6377298.556</td>
<td>300.8017</td>
<td>7016
</td></tr>
<tr>
<td>40</td>
<td>Everest 1830 (modified for Kalianpur)</td>
<td>6377301.243</td>
<td>300.80174</td>
<td>7044
</td></tr>
<tr>
<td>41</td>
<td>Indonesian</td>
<td>6378160</td>
<td>298.247</td>
<td>7021
</td></tr>
<tr>
<td>42</td>
<td>NWL 9D</td>
<td>6378145</td>
<td>298.25</td>
<td>7025
</td></tr>
<tr>
<td>43</td>
<td>NWL 10D</td>
<td>6378135</td>
<td>298.26</td>
<td>7043
</td></tr>
<tr>
<td>44</td>
<td>OSU86F</td>
<td>6378136.2</td>
<td>298.25722</td>
<td>7032
</td></tr>
<tr>
<td>45</td>
<td>OSU91A</td>
<td>6378136.3</td>
<td>298.25722</td>
<td>7033
</td></tr>
<tr>
<td>46</td>
<td>Plessis 1817</td>
<td>6376523</td>
<td>308.64</td>
<td>7027
</td></tr>
<tr>
<td>47</td>
<td>Struve 1860</td>
<td>6378297</td>
<td>294.73</td>
<td>7028
</td></tr>
<tr>
<td>48</td>
<td>Everest 1830 (modified for West Malaysia)</td>
<td>6377295.664</td>
<td>300.8017</td>
<td>7056
</td></tr>
<tr>
<td>49</td>
<td>Irish (WOFO)</td>
<td>6377542.178</td>
<td>299.325</td>
<td>-1
</td></tr>
<tr>
<td>50</td>
<td>Everest (Pakistan)</td>
<td>6377309.613</td>
<td>300.8017</td>
<td>-1
</td></tr>
<tr>
<td>51</td>
<td>ATS 77 (Average Terrestrial System 1977)</td>
<td>6378135</td>
<td>298.257</td>
<td>7041
</td></tr>
<tr>
<td>52</td>
<td>PZ90 (Russia)</td>
<td>6378136</td>
<td>298.2578393</td>
<td>7054
</td></tr>
<tr>
<td>53</td>
<td>Xian 1980</td>
<td>6378140</td>
<td>298.25</td>
<td>-1
</td></tr>
<tr>
<td colspan="5">*Примечание: Список зависит от версии
</td></tr>
<tr>
<td colspan="5">**Примечание: В EPSG параметры могут незначительно отличатся (например - количество знаков, после запятой)
</td></tr></tbody></table>

<table class="wikitable collapsible">
<tbody><tr>
<th colspan="13">Таблица  №9. Список нулевых меридианов
</th></tr>
<tr>
<td align="center" style="background:#f0f0f0;"><b>EPSG</b>
</td>
<td align="center" style="background:#f0f0f0;"><b>Prime Merid Name</b>
</td>
<td align="center" style="background:#f0f0f0;"><b>Longitude from Greenwich</b>
</td>
<td align="center" style="background:#f0f0f0;"><b>proj</b>
</td></tr>
<tr>
<td>8901</td>
<td>Greenwich</td>
<td>0</td>
<td>greenwich
</td></tr>
<tr>
<td>8902</td>
<td>Lisbon</td>
<td>-9.0754862</td>
<td>lisbon
</td></tr>
<tr>
<td>8903</td>
<td>Paris</td>
<td>2.5969213</td>
<td>paris
</td></tr>
<tr>
<td>8904</td>
<td>Bogota</td>
<td>-74.04513</td>
<td>bogota
</td></tr>
<tr>
<td>8905</td>
<td>Madrid</td>
<td>-3.411658</td>
<td>madrid
</td></tr>
<tr>
<td>8906</td>
<td>Rome</td>
<td>12.27084</td>
<td>rome
</td></tr>
<tr>
<td>8907</td>
<td>Bern</td>
<td>7.26225</td>
<td>bern
</td></tr>
<tr>
<td>8908</td>
<td>Jakarta</td>
<td>106.482779</td>
<td>jakarta
</td></tr>
<tr>
<td>8909</td>
<td>Ferro</td>
<td>-17.4</td>
<td>ferro
</td></tr>
<tr>
<td>8910</td>
<td>Brussels</td>
<td>4.220471</td>
<td>brussels
</td></tr>
<tr>
<td>8911</td>
<td>Stockholm</td>
<td>18.03298</td>
<td>stockholm
</td></tr>
<tr>
<td>8912</td>
<td>Athens</td>
<td>23.4258815</td>
<td>athens
</td></tr>
<tr>
<td>8913</td>
<td>Oslo</td>
<td>10.43225</td>
<td>oslo
</td></tr>
<tr>
<td>8914</td>
<td>Paris RGS</td>
<td>2.201395</td>
<td>
</td></tr>
</tbody></table>

## <a id="Примечания"></a>Примечания

1. WKT — это спецификация, причём рекомендательного характера. Это значит, что если вы записали свою проекцию в этом формате, то не факт, что конкретное ПО поймет её, и наоборот — конкретное ПО может понимать описание, официально не поддерживаемое спецификацией. Смотрите документацию к ПО.
2. К таблице №1. Типы проекций могут немного различаться в разных версиях MapInfo.
3. С помощью утилиты [gdalsrsinfo](http://www.gdal.org/gdalsrsinfo.html), входящей в состав GDAL, можно получить описание СК в любом из основных форматов для конкретного набора данных.

## <a id="Ссылки"></a>Ссылки

1. MapInfo Руководство пользователя [8.5(ru,pdf)](http://www.google.ru/url?sa=t&amp;rct=j&amp;q=&amp;esrc=s&amp;source=web&amp;cd=1&amp;cad=rja&amp;uact=8&amp;ved=0CBwQFjAA&amp;url=http%3A%2F%2Fwww.mapbasic.ru%2Fsoft%2F8.5%2FMI_UG.pdf&amp;ei=S9syVOWyEsr8ywO204Jw&amp;usg=AFQjCNFrGn7m9Kc1T2cj6CmlEPNIo7NaXg&amp;sig2=UMVg1coUa68ITdmi7VoRpw&amp;bvm=bv.76802529,d.bGQ) [10.5(en,pdf)](http://ftp.ntu.edu.tw/cpatch/gis/mapinfo/source/mipro105ug.pdf) [11.0(ru,pdf)](http://www.google.ru/url?sa=t&amp;rct=j&amp;q=&amp;esrc=s&amp;source=web&amp;cd=4&amp;cad=rja&amp;uact=8&amp;ved=0CC4QFjAD&amp;url=http%3A%2F%2Fservice.rintd.ru%2Fsites%2Fdefault%2Ffiles%2FMapInfo%2520Professional%252011.0.%2520%25D0%25A0%25D1%2583%25D0%25BA%25D0%25BE%25D0%25B2%25D0%25BE%25D0%25B4%25D1%2581%25D1%2582%25D0%25B2%25D0%25BE%2520%25D0%25BF%25D0%25BE%25D0%25BB%25D1%258C%25D0%25B7%25D0%25BE%25D0%25B2%25D0%25B0%25D1%2582%25D0%25B5%25D0%25BB%25D1%258F%2520-%25202011.pdf&amp;ei=S9syVOWyEsr8ywO204Jw&amp;usg=AFQjCNFIYwspK4Tp5IOppl4PsxcucJJ_GA&amp;sig2=urnGVQFWax5mzeNUHCOIww&amp;bvm=bv.76802529,d.bGQ) [12.0(en,pdf)](http://reference.mapinfo.com/software/mapinfo_pro/english/12.0/MapInfoProfessionalUserGuide.pdf)
2. [OGC](http://www.opengeospatial.org/) [99-049](https://www.google.ru/url?sa=t&amp;rct=j&amp;q=&amp;esrc=s&amp;source=web&amp;cd=1&amp;cad=rja&amp;uact=8&amp;sqi=2&amp;ved=0CB8QFjAA&amp;url=https%3A%2F%2Fportal.opengeospatial.org%2Ffiles%2F%3Fartifact_id%3D829&amp;ei=ztwyVMCjMaO7ygPH3oHAAQ&amp;usg=AFQjCNHaa38eN6n9MbnUk3ec9Ujx9UUeHg&amp;sig2=juqi-kvkgi3scUGnJ8Dsng&amp;bvm=bv.76802529,d.bGQ) ([SFA](/docs/ogc-sfa-1.html))
3. [proj](http://trac.osgeo.org/proj/) [General Parameters](http://trac.osgeo.org/proj/wiki/GenParms) [UNITS LIST](http://trac.osgeo.org/proj/browser/branches/4.9/proj/src/pj_units.c)
4. [MITAB](http://mitab.maptools.org/)
5. [gdalsrsinfo](http://www.gdal.org/gdalsrsinfo.html)
6. [Custom Datum documentation](http://testdrive.mapinfo.com/TechSupp/MIProd.nsf/5c41496d5951a49c852562b5004f3a44/bfa42e1599b981f185256273006da795?OpenDocument)
7. [datum parameters](http://testdrive.mapinfo.com/TechSupp/MIProd.nsf/2dcd2e03799251b185257125006b1089/71c24d1304c4a05785256dd600641eb2?OpenDocument)
8. [Реализация алгоритма из статьи (VB.NET)](https://gis-lab.info/forum/download/file.php?id=10125)
9. [Кадастровые системы координат в формате proj](https://gis-lab.info/forum/download/file.php?id=10124)
