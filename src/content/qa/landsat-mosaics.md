---
title: 'Получение данных Landsat/ETM+ 2000 года в виде мозаик'
ann: 'Загрузка данных по РФ в разных форматах.'
created: 2010-03-27
authors:
  - name: 'Максим Дубинин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2'
  - name: 'Игорь Поспелов (taimyr)'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=3'
forumThread: 5044
---

Данные представляют собой трехканальные (используется комбинация каналов 7-4-2) мозаики из сцен [Landsat 7](/projects/ss/sat/landsat-7/)/[ETM+](/projects/ss/sensor/etmplus/). Актуальность данных 1999 - 2002 гг., в мозаике могут использоваться сцены за разные годы. Система координат данных - соответствующая зона UTM/WGS84, легко определить по названию мозаики, например: N-36-45 -\> 36N зона UTM.

Данные GeoTIFF заархивированы RAR 3.71 и разбиты на 4 фрагмента (верхний-левый, верхний-правый, нижний-левый, нижний-правый), данные MrSID представлены мозаиками целиком и упакованы 7z.

Определить необходимую мозаику можно используя покрытие-разграфку для данных MrSID ([скачать](/data/landsat-mosaic-etm-mrsid/mosaics-mrsid.7z)) или для данных GeoTIFF ([скачать](https://yadi.sk/d/5Q8nTvb0pKjPx/mosaics-geotiff.7z)) в формате shape.

Источники данных:

- [Global Land Cover Facility](ftp://ftp.glcf.umiacs.umd.edu/glcf/Mosaic_Landsat/)
- [Glovis](http://glovis.usgs.gov)

Колонка MrSID дает доступ к единым мозаикам (не разбитым на четыре фрагмента), но сжатым с помощью MrSID, с определенными потерями качества.

Сравнительное качество MrSID и TIFF (для просмотра полного изображения - щелкните по картинке для получения изображения в масштабе 1:15 000):

| GeoTIFF | MrSID |
| --- | --- |
| [![MrSID](/images/wiki/landsat-mosaics/Landsat-mosaics-02.jpg)](/images/landsat-mosaics-02b.jpg "MrSID") | [![GeoTIFF](/images/wiki/landsat-mosaics/Landsat-mosaics-01.jpg)](/images/landsat-mosaics-01b.jpg "GeoTIFF") |

### <a id="Таблица"></a>Таблица

Размеры в гигабайтах. <span style="background-color:Lightgray">Серым</span> отмечены ячейки на которые РФ не попадает, <span style="background-color:Lightpink">красным</span> - участки попадающие на РФ, но отсутствующие в каталоге Glovis или GLCF, "океан" - участки полностью попадающие в океан.

Посмотреть предварительное изображение полного фрагмента (мозаики MrSID) можно выбрав ссылку в колонке Preview. Скачать все превью можно [здесь](/data/landsat-mosaic-etm-preview).

Мозаики n-42-75 (Северный о-в Новой Земли), n-46-80 (Северная Земля), n-02-70 (о-в Врангеля), n-53-50 (недостающая часть, юг Хабаровского края) созданы вручную, специально для GIS-Lab. Автор: [taimyr](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=3)

<table class="wikitable" align="center">
<tbody><tr>
<th>Лист
</th>
<th>Preview
</th>
<th>UL
</th>
<th>UR
</th>
<th>LL
</th>
<th>LR
</th>
<th>MrSID
</th></tr>
<tr>
<td>N-34-50
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-34-50.jpg">посмотреть</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightgray">
</td>
<td style="background:Lightgray">
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-34-50.7z">0.18</a>
</p>
</td></tr>
<tr>
<td>N-34-55
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-34-55.jpg">посмотреть</a>
</p>
</td>
<td style="background:Lightgray">
</td>
<td style="background:Lightgray">
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-34-55-ll.rar">0.5</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-34-55-lr.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-34-55.7z">0.12</a>
</p>
</td></tr>
<tr>
<td>N-34-60
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-34-60.jpg">посмотреть</a>
</p>
</td>
<td style="background:Lightgray">
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightgray">
</td>
<td style="background:Lightgray">
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-34-60.7z">0.22</a>
</p>
</td></tr>
<tr>
<td>N-34-65
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-34-65.jpg">посмотреть</a>
</p>
</td>
<td style="background:Lightgray">
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-34-65-ur.rar">1.4</a>
</p>
</td>
<td style="background:Lightgray">
</td>
<td style="background:Lightpink">
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-34-65.7z">0.24</a>
</p>
</td></tr>
<tr>
<td>N-35-50
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-35-50.jpg">посмотреть</a>
</p>
</td>
<td style="background:Lightgray">
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-35-50-ur.rar">0.8</a>
</p>
</td>
<td style="background:Lightgray">
</td>
<td style="background:Lightgray">
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-35-50.7z">0.17</a>
</p>
</td></tr>
<tr>
<td>N-35-55
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-35-55.jpg">посмотреть</a>
</p>
</td>
<td style="background:Lightgray">
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-35-55-ur.rar">0.8</a>
</p>
</td>
<td style="background:Lightgray">
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-35-55-lr.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-35-55.7z">0.16</a>
</p>
</td></tr>
<tr>
<td>N-36-45
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-36-45.jpg">посмотреть</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightgray">
</td>
<td style="background:Lightgray">
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-36-45.7z">0.18</a>
</p>
</td></tr>
<tr>
<td>N-36-50
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-36-50.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-36-50-ul.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-36-50-ur.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-36-50-ll.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-36-50-lr.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-36-50.7z">0.17</a>
</p>
</td></tr>
<tr>
<td>N-36-55
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-36-55.jpg">посмотреть</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-36-55-ur.rar">0.9</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightpink">
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-36-55.7z">0.17</a>
</p>
</td></tr>
<tr>
<td>N-36-60
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-36-60.jpg">посмотреть</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightpink">
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-36-60.7z">0.23</a>
</p>
</td></tr>
<tr>
<td>N-36-65
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-36-65.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-36-65-ul.rar">1.4</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-36-65-ur.rar">0.8</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightpink">
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-36-65.7z">0.21</a>
</p>
</td></tr>
<tr>
<td>N-37-40
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-37-40.jpg">посмотреть</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightgray">
</td>
<td style="background:Lightgray">
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-37-40.7z">0.15</a>
</p>
</td></tr>
<tr>
<td>N-37-45
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-37-45.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-37-45-ul.rar">1.1</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-37-45-ur.rar">1.1</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-37-45-ll.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-37-45-lr.rar">1.1</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-37-45.7z">0.18</a>
</p>
</td></tr>
<tr>
<td>N-37-50
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-37-50.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-37-50-ul.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-37-50-ur.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-37-50-ll.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-37-50-lr.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-37-50.7z">0.16</a>
</p>
</td></tr>
<tr>
<td>N-37-55
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-37-55.jpg">посмотреть</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightpink">
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-37-55-ll.rar">0.9</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-37-55.7z">0.17</a>
</p>
</td></tr>
<tr>
<td>N-38-40
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-38-40.jpg">посмотреть</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightgray">
</td>
<td style="background:Lightpink">
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-38-40.7z">0.18</a>
</p>
</td></tr>
<tr>
<td>N-38-45
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-38-45.jpg">посмотреть</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightpink">
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-38-45.7z">0.20</a>
</p>
</td></tr>
<tr>
<td>N-38-50
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-38-50.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-38-50-ul.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-38-50-ur.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-38-50-ll.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-38-50-lr.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-38-50.7z">0.24</a>
</p>
</td></tr>
<tr>
<td>N-38-55
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-38-55.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-38-55-ul.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-38-55-ur.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-38-55-ll.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-38-55-lr.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-38-55.7z">0.24</a>
</p>
</td></tr>
<tr>
<td>N-38-60
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-38-60.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-38-60-ul.rar">1.3</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-38-60-ur.rar">1.5</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightpink">
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-38-60.7z">0.25</a>
</p>
</td></tr>
<tr>
<td>N-38-65
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-38-65.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-38-65-ul.rar">0.6</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-38-65-ur.rar">0.9</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightpink">
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-38-65.7z">0.18</a>
</p>
</td></tr>
<tr>
<td>N-39-45
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-39-45.jpg">посмотреть</a>
</p>
</td>
<td style="background:Lightgray">
</td>
<td style="background:Lightgray">
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-39-45-ur.rar">1.1</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightgray">
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-39-45.7z">0.17</a>
</p>
</td></tr>
<tr>
<td>N-39-50
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-39-50.jpg">посмотреть</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightpink">
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-39-50-ll.rar">0.9</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-39-50.7z">0.17</a>
</p>
</td></tr>
<tr>
<td>N-39-55
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-39-55.jpg">посмотреть</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-39-55-ur.rar">0.9</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightpink">
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-39-55.7z">0.17</a>
</p>
</td></tr>
<tr>
<td>N-40-50
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-40-50.jpg">посмотреть</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightpink">
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-40-50.7z">0.17</a>
</p>
</td></tr>
<tr>
<td>N-40-55
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-40-55.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-40-55-ul.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-40-55-ur.rar">0.9</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightpink">
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-40-55.7z">0.17</a>
</p>
</td></tr>
<tr>
<td>N-40-60
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-40-60.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-40-60-ul.rar">1.5</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-40-60-ur.rar">1.5</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-40-60-ll.rar">1.5</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-40-60-lr.rar">1.5</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-40-60.7z">0.25</a>
</p>
</td></tr>
<tr>
<td>N-40-65
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-40-65.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-40-65-ul.rar">1.0</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-40-65-ur.rar">1.3</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-40-65-ll.rar">1.5</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-40-65-lr.rar">1.5</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-40-65.7z">0.22</a>
</p>
</td></tr>
<tr>
<td>N-40-70
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-40-70.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-40-70-ul.rar">0.3</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-40-70-ur.rar">0.3</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-40-70-ll.rar">0.6</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-40-70-lr.rar">0.6</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-40-70.7z">0.09</a>
</p>
</td></tr>
<tr>
<td>N-41-50
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-41-50.jpg">посмотреть</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightgray">
</td>
<td style="background:Lightgray">
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-41-50.7z">0.18</a>
</p>
</td></tr>
<tr>
<td>N-41-55
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-41-55.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-41-55-ul.rar">0.9</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightpink">
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-41-55.7z">0.17</a>
</p>
</td></tr>
<tr>
<td>N-42-50
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-42-50.jpg">посмотреть</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightgray">
</td>
<td style="background:Lightgray">
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-42-50.7z">0.18</a>
</p>
</td></tr>
<tr>
<td>N-42-55
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-42-55.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-42-55-ul.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-42-55-ur.rar">0.9</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightpink">
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-42-55.7z">0.17</a>
</p>
</td></tr>
<tr>
<td>N-42-60
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-42-60.jpg">посмотреть</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-42-60-ur.rar">1.5</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightpink">
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-42-60.7z">0.50</a>
</p>
</td></tr>
<tr>
<td>N-42-65
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-42-65.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-42-65-ul.rar">1.3</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-42-65-ur.rar">1.3</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-42-65-ll.rar">1.5</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-42-65-lr.rar">1.4</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-42-65.7z">0.23</a>
</p>
</td></tr>
<tr>
<td>N-42-70
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-42-70.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-42-70-ul.rar">0.2</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-42-70-ur.rar">0.4</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-42-70-ll.rar">0.7</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-42-70-lr.rar">1.0</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-42-70.7z">0.17</a>
</p>
</td></tr>
<tr>
<td>N-42-75
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-42-75.jpg">посмотреть</a>
</p>
</td>
<td colspan="4">
<div><center><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-42-75.rar">0.3</a></center></div>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-42-75.7z">0.04</a>
</p>
</td></tr>
<tr>
<td>N-43-50
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-43-50.jpg">посмотреть</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightgray">
</td>
<td style="background:Lightgray">
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-43-50.7z">0.18</a>
</p>
</td></tr>
<tr>
<td>N-43-55
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-43-55.jpg">посмотреть</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-43-55-ur.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-43-55-ll.rar">1.0</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-43-55.7z">0.17</a>
</p>
</td></tr>
<tr>
<td>N-44-50
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-44-50.jpg">посмотреть</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-44-50-ur.rar">0.9</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-44-50-lr.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-44-50.7z">0.17</a>
</p>
</td></tr>
<tr>
<td>N-44-55
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-44-55.jpg">посмотреть</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-44-55-ur.rar">0.9</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-44-55-lr.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-44-55.7z">0.17</a>
</p>
</td></tr>
<tr>
<td>N-44-60
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-44-60.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-44-60-ul.rar">1.5</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-44-60-ur.rar">1.5</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-44-60-ll.rar">1.5</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-44-60-lr.rar">1.5</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-44-60.7z">0.25</a>
</p>
</td></tr>
<tr>
<td>N-44-65
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-44-65.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-44-65-ul.rar">1.4</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-44-65-ur.rar">1.5</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-44-65-ll.rar">1.5</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-44-65-lr.rar">1.4</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-44-65.7z">0.24</a>
</p>
</td></tr>
<tr>
<td>N-44-70
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-44-70.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-44-70-ul.rar">0.5</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-44-70-ur.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-44-70-ll.rar">1.0</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-44-70-lr.rar">1.1</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-44-70.7z">0.15</a>
</p>
</td></tr>
<tr>
<td>N-45-45
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-45-45.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-45-45-ul.rar">1.0</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-45-45-ur.rar">1.0</a>
</p>
</td>
<td style="background:Lightgray">
</td>
<td style="background:Lightgray">
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-45-45.7z">0.19</a>
</p>
</td></tr>
<tr>
<td>N-45-50
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-45-50.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-45-50-ul.rar">1.0</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-45-50-ur.rar">1.0</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-45-50-ll.rar">1.0</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-45-50-lr.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-45-50.7z">0.17</a>
</p>
</td></tr>
<tr>
<td>N-45-55
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-45-55.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-45-55-ul.rar">1.0</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-45-55-ur.rar">1.0</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-45-55-ll.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-45-55-lr.rar">1.0 </a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-45-55.7z">0.17</a>
</p>
</td></tr>
<tr>
<td>N-46-45
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-46-45.jpg">посмотреть</a>
</p>
</td>
<td style="background:Lightgray">
</td>
<td style="background:Lightgray">
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-46-45-ll.rar">1.1</a>
</p>
</td>
<td style="background:Lightgray">
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-46-45.7z">0.20</a>
</p>
</td></tr>
<tr>
<td>N-46-50
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-46-50.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-46-50-ul.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-46-50-ur.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-46-50-ll.rar">0.9</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-46-50.7z">0.17</a>
</p>
</td></tr>
<tr>
<td>N-46-55
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-46-55.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-46-55-ul.rar">1.0</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-46-55-ur.rar">1.0</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-46-55-ll.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-46-55-lr.rar">1.0</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-46-55.7z">0.17</a>
</p>
</td></tr>
<tr>
<td>N-46-60
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-46-60.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-46-60-ul.rar">1.5</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-46-60-ur.rar">1.4</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-46-60-ll.rar">1.5</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-46-60-lr.rar">1.5</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-46-60.7z">0.26</a>
</p>
</td></tr>
<tr>
<td>N-46-65
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-46-65.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-46-65-ul.rar">1.5</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-46-65-ur.rar">1.4</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-46-65-ll.rar">1.4</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-46-65-lr.rar">1.4</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-46-65.7z">0.25</a>
</p>
</td></tr>
<tr>
<td>N-46-70
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-46-70.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-46-70-ul.rar">1.0</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-46-70-ur.rar">1.0</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-46-70-ll.rar">1.1</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-46-70-lr.rar">1.1</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-46-70.7z">0.17</a>
</p>
</td></tr>
<tr>
<td>N-46-75
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-46-75.jpg">посмотреть</a>
</p>
</td>
<td style="background:Lightgray">
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-46-75-ur.rar">0.4</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-46-75-ll.rar">0.4</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-46-75-lr.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-46-75.7z">0.09</a>
</p>
</td></tr>
<tr>
<td>N-46-80
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-46-80.jpg">посмотреть</a>
</p>
</td>
<td colspan="4">
<div><center><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-46-80.rar">0.5</a></center></div>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-46-80.7z">0.06</a>
</p>
</td></tr>
<tr>
<td>N-47-45
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-47-45.jpg">посмотреть</a>
</p>
</td>
<td style="background:Lightgray">
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightgray">
</td>
<td style="background:Lightgray">
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-47-45.7z">0.21</a>
</p>
</td></tr>
<tr>
<td>N-47-50
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-47-50.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-47-50-ul.rar">1.0</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-47-50-ur.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-47-50-ll.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-47-50-lr.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-47-50.7z">0.17</a>
</p>
</td></tr>
<tr>
<td>N-47-55
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-47-55.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-47-55-ul.rar">1.0</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-47-55-ur.rar">1.0</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-47-55-ll.rar">1.0</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-47-55-lr.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-47-55.7z">0.18</a>
</p>
</td></tr>
<tr>
<td>N-48-45
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-48-45.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-48-45-ul.rar">1.1</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-48-45-ur.rar">1.0</a>
</p>
</td>
<td style="background:Lightgray">
</td>
<td style="background:Lightgray">
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-48-50.7z">0.21</a>
</p>
</td></tr>
<tr>
<td>N-48-50
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-48-50.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-48-50-ul.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-48-50-ur.rar">0.9</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightpink">
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-48-50.7z">0.17</a>
</p>
</td></tr>
<tr>
<td>N-48-55
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-48-55.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-48-65-ul.rar">1.0</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-48-65-ur.rar">1.0</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-48-65-ll.rar">0.9</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-48-55.7z">0.18</a>
</p>
</td></tr>
<tr>
<td>N-48-60
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-48-60.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-48-60-ul.rar">1.4</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-48-60-ur.rar">1.4</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-48-60-ll.rar">1.5</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-48-60-lr.rar">1.5</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-48-60.7z">0.27</a>
</p>
</td></tr>
<tr>
<td>N-48-65
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-48-65.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-48-65-ul.rar">1.3</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-48-65-ur.rar">1.4</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-48-65-ll.rar">1.4</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-48-65-lr.rar">1.5</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-48-65.7z">0.27</a>
</p>
</td></tr>
<tr>
<td>N-48-70
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-48-70.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-48-70-ul.rar">1.0</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-48-70-ur.rar">1.0</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-48-70-ll.rar">1.0</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-48-70-lr.rar">1.1</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-48-70.7z">0.17</a>
</p>
</td></tr>
<tr>
<td>N-48-75
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-48-75.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-48-75-ul.rar">0.5</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-48-75-ur.rar">0.2</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-48-75-ll.rar">1.0</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-48-75-lr.rar">0.8</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-48-75.7z">0.11</a>
</p>
</td></tr>
<tr>
<td>N-49-45
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-49-45.jpg">посмотреть</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightgray">
</td>
<td style="background:Lightgray">
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-49-45.7z">0.21</a>
</p>
</td></tr>
<tr>
<td>N-49-50
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-49-50.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-49-50-ul.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-49-50-ul.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-49-50-ll.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-49-50-lr.rar">1.0</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-49-50.7z">0.18</a>
</p>
</td></tr>
<tr>
<td>N-49-55
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-49-55.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-49-55-ul.rar">1.0</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-49-55-ur.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-49-55-ll.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-49-55-lr.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-49-55.7z">0.17</a>
</p>
</td></tr>
<tr>
<td>N-50-45
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-50-45.jpg">посмотреть</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightgray">
</td>
<td style="background:Lightgray">
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-50-45.7z">0.20</a>
</p>
</td></tr>
<tr>
<td>N-50-50
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-50-50.jpg">посмотреть</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightpink">
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-50-50.7z">0.18</a>
</p>
</td></tr>
<tr>
<td>N-50-55
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-50-55.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-50-55-ul.rar">1.0</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-50-55-ur.rar">0.9</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightpink">
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-50-55.7z">0.17</a>
</p>
</td></tr>
<tr>
<td>N-50-60
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-50-60.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-50-60-ul.rar">1.4</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-50-60-ur.rar">1.4</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-50-60-ll.rar">1.5</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-50-60-lr.rar">1.5</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-50-60.7z">0.26</a>
</p>
</td></tr>
<tr>
<td>N-50-65
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-50-65.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-50-65-ul.rar">1.4</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-50-65-ur.rar">1.5</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-50-65-ll.rar">1.5</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-50-65-lr.rar">1.5</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-50-65.7z">0.26</a>
</p>
</td></tr>
<tr>
<td>N-50-70
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-50-70.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-50-70-ul.rar">1.0</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-50-70-ur.rar">0.7</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-50-70-ll.rar">1.1</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-50-70-lr.rar">1.1</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-50-70.7z">0.16</a>
</p>
</td></tr>
<tr>
<td>N-51-50
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-51-50.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-51-50-ul.rar">1.0</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-51-50-ur.rar">1.0</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-51-50-ll.rar">1.0</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-51-50-lr.rar">1.0</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-51-50.7z">0.18</a>
</p>
</td></tr>
<tr>
<td>N-51-55
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-51-55.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-51-55-ul.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-51-55-ur.rar">1.0</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-51-55-ll.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-51-55-lr.rar">1.0</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-51-55.7z">0.18</a>
</p>
</td></tr>
<tr>
<td>N-52-40
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-52-40.jpg">посмотреть</a>
</p>
</td>
<td style="background:Lightgray">
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightgray">
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-52-40-lr.rar">0.4</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-52-40.7z">0.16</a>
</p>
</td></tr>
<tr>
<td>N-52-45
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-52-45.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-52-45-ul.rar">1.2</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightgray">
</td>
<td style="background:Lightpink">
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-52-45.7z">0.19</a>
</p>
</td></tr>
<tr>
<td>N-52-50
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-52-50.jpg">посмотреть</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightpink">
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-52-50.7z">0.24</a>
</p>
</td></tr>
<tr>
<td>N-52-55
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-52-55.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-52-55-ul.rar">1.0</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-52-55-ur.rar">1.0</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-52-55-ll.rar">0.9</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-52-55.7z">0.18</a>
</p>
</td></tr>
<tr>
<td>N-52-60
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-52-60.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-52-60-ul.rar">1.4</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-52-60-ur.rar">1.3</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-52-60-ll.rar">1.5</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-52-60-lr.rar">1.4</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-52-60.7z">0.27</a>
</p>
</td></tr>
<tr>
<td>N-52-65
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-52-65.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-52-65-ul.rar">1.5</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-52-65-ur.rar">1.5</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-52-65-ll.rar">1.4</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-52-65-lr.rar">1.4</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-52-65.7z">0.26</a>
</p>
</td></tr>
<tr>
<td>N-52-70
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-52-70.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-52-70-ul.rar">0.7</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-52-70-ur.rar">0.7</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-52-70-ll.rar">1.1</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-52-70-lr.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-52-70.7z">0.14</a>
</p>
</td></tr>
<tr>
<td>N-53-40
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-53-40.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-53-40-ul.rar">1.0</a>
</p>
</td>
<td style="background:Lightgray">
</td>
<td style="background:Lightgray">
</td>
<td style="background:Lightgray">
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-53-40.7z">0.07</a>
</p>
</td></tr>
<tr>
<td>N-53-45
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-53-45.jpg">посмотреть</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-53-45-ur.rar">1.2</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-53-45-lr.rar">1.0</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-53-45.7z">0.19</a>
</p>
</td></tr>
<tr>
<td>N-53-50
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-53-50.jpg">посмотреть</a>+<br><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-53-50a.jpg">доп.часть</a>
</p>
</td>
<td colspan="3">
<div><center><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-53-50.rar">0.8</a></center></div>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-53-50-lr.rar">1.0</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-53-50.7z">0.04 </a>+<br><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-53-50a.7z">0.16</a>
</p>
</td></tr>
<tr>
<td>N-53-55
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-53-55.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-53-55-ul.rar">1.0</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-53-55-ur.rar">1.0</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightpink">
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-53-55.7z">0.16</a>
</p>
</td></tr>
<tr>
<td>N-54-45
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-54-45.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-54-45-ul.rar">1.0</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-54-45-ur.rar">0.6</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-54-45-ll.rar">0.6</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-54-45-lr.rar">0.5</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-54-45.7z">0.11</a>
</p>
</td></tr>
<tr>
<td>N-54-50
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-54-50.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-54-50-ul.rar">0.7</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-54-50-ur.rar">0.5</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-54-50-ll.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-54-50-lr.rar">0.7</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-54-50.7z">0.12</a>
</p>
</td></tr>
<tr>
<td>N-54-55
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-54-55.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-54-55-ul.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-54-55-ur.rar">0.5</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightgray">
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-54-55.7z">0.08</a>
</p>
</td></tr>
<tr>
<td>N-54-60
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-54-60.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-54-60-ul.rar">1.3</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-54-60-ur.rar">1.3</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-54-60-ll.rar">1.4</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-54-60-lr.rar">1.3</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-54-60.7z">0.25</a>
</p>
</td></tr>
<tr>
<td>N-54-65
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-54-65.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-54-65-ul.rar">1.5</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-54-65-ur.rar">1.5</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-54-65-ll.rar">1.4</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-54-65-lr.rar">1.3</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-54-65.7z">0.24</a>
</p>
</td></tr>
<tr>
<td>N-54-70
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-54-70.jpg">посмотреть</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightpink">
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-54-70-ll.rar">0.9</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-54-70.7z">0.15</a>
</p>
</td></tr>
<tr>
<td>N-54-75
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-54-75.jpg">посмотреть</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightpink">
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-54-75.7z">0.05</a>
</p>
</td></tr>
<tr>
<td>N-55-40
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-55-40.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-55-40-ul.rar">0.5</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-55-40-ur.rar">0.3</a>
</p>
</td>
<td style="background:Lightgray">
</td>
<td style="background:Lightgray">
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-55-40.7z">0.04</a>
</p>
</td></tr>
<tr>
<td>N-55-45
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-55-45.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-55-45-ul.rar">0.4</a>
</p>
</td>
<td style="background:Lightgray">океан
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-55-45-ll.rar">0.2</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-55-45-lr.rar">0.3</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-55-45.7z">0.05</a>
</p>
</td></tr>
<tr>
<td>N-55-50
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-55-50.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-55-50-ul.rar">0.2</a>
</p>
</td>
<td style="background:Lightgray">океан
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-55-50-ll.rar">0.3</a>
</p>
</td>
<td style="background:Lightgray">океан
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-55-50.7z">0.03</a>
</p>
</td></tr>
<tr>
<td>N-55-55
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-55-55.jpg">посмотреть</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightpink">
</td>
<td style="background:Lightgray">океан
</td>
<td style="background:Lightgray">океан
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-55-55.7z">0.04</a>
</p>
</td></tr>
<tr>
<td>N-56-45
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-56-45.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-56-45-ul.rar">0.2</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-56-45-ur.rar">0.3</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-56-45-ll.rar">0.4</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-56-45-lr.rar">0.03</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-56-45.7z">0.06</a>
</p>
</td></tr>
<tr>
<td>N-56-50
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-56-50.jpg">посмотреть</a>
</p>
</td>
<td style="background:Lightgray">океан
</td>
<td style="background:Lightgray">океан
</td>
<td style="background:Lightgray">океан
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-56-50-lr.rar">0.4</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-56-50.7z">0.05</a>
</p>
</td></tr>
<tr>
<td>N-56-55
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-56-55.jpg">посмотреть</a>
</p>
</td>
<td>океан
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-56-55-ur.rar">0.4</a>
</p>
</td>
<td>океан
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-56-55-lr.rar">0.4</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-56-55.7z">0.06</a>
</p>
</td></tr>
<tr>
<td>N-56-60
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-56-60.jpg">посмотреть</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-56-60-ur.rar">1.4</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-56-60-lr.rar">1.1</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-56-60.7z">0.23</a>
</p>
</td></tr>
<tr>
<td>N-56-65
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-56-65.jpg">посмотреть</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-56-65-ur.rar">1.3</a>
</p>
</td>
<td style="background:Lightpink">
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-56-65-lr.rar">1.5</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-56-65.7z">0.25</a>
</p>
</td></tr>
<tr>
<td>N-56-70
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-56-70.jpg">посмотреть</a>
</p>
</td>
<td style="background:Lightgray">
</td>
<td style="background:Lightgray">
</td>
<td style="background:Lightpink">
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-56-70-lr.rar">0.7</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-56-70.7z">0.10</a>
</p>
</td></tr>
<tr>
<td>N-57-50
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-57-50.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-57-50-ul.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-57-50-ur.rar">0.5</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-57-50-ll.rar">0.5</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-57-50-lr.rar">0.03</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-57-50.7z">0.08</a>
</p>
</td></tr>
<tr>
<td>N-57-55
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-57-55.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-57-55-ul.rar">0.4</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-57-55-ur.rar">0.8</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-57-55-ll.rar">0.8</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-57-55-lr.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-57-55.7z">0.12</a>
</p>
</td></tr>
<tr>
<td>N-58-50
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-58-50.jpg">посмотреть</a>
</p>
</td>
<td style="background:Lightgray">
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-58-50-ur.rar">0.2</a>
</p>
</td>
<td style="background:Lightgray">
</td>
<td style="background:Lightgray">
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-58-50.7z">0.02</a>
</p>
</td></tr>
<tr>
<td>N-58-55
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-58-55.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-58-55-ul.rar">0.8</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-58-55-ur.rar">0.3</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-58-55-ll.rar">0.7</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-58-55-lr.rar">0.2</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-58-55.7z">0.08</a>
</p>
</td></tr>
<tr>
<td>N-58-60
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-58-60.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-58-60-ul.rar">1.3</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-58-60-ur.rar">1.4</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-58-60-ll.rar">1.0</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-58-60-lr.rar">1.2</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-58-60.7z">0.22</a>
</p>
</td></tr>
<tr>
<td>N-58-65
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-58-65.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-58-65-ul.rar">1.4</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-58-65-ur.rar">1.3</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-58-65-ll.rar">1.5</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-58-65-lr.rar">1.5</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-58-65.7z">0.24</a>
</p>
</td></tr>
<tr>
<td>N-58-70
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-58-70.jpg">посмотреть</a>
</p>
</td>
<td style="background:Lightgray">океан
</td>
<td style="background:Lightgray">океан
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-58-70-ll.rar">0.5</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-58-70-lr.rar">0.2</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-58-70.7z">0.04</a>
</p>
</td></tr>
<tr>
<td>N-59-55
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-59-55.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-59-55-ul.rar">0.1</a>
</p>
</td>
<td style="background:Lightgray">океан
</td>
<td style="background:Lightgray">океан
</td>
<td style="background:Lightgray">океан
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-59-55.7z">0.005</a>
</p>
</td></tr>
<tr>
<td>N-60-60
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-60-60.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-60-60-ul.rar">1.4</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-60-60-ur.rar">0.5</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-60-60-ll.rar">0.9</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-60-60-lr.rar">0.1</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-60-60.7z">0.26</a>
</p>
</td></tr>
<tr>
<td>N-60-65
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-60-65.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-60-65-ul.rar">1.3</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-60-65-ur.rar">1.0</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-60-65-ll.rar">1.5</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-60-65-lr.rar">1.3</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-60-65.7z">0.22</a>
</p>
</td></tr>
<tr>
<td>N-60-70
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-60-70.jpg">посмотреть</a>
</p>
</td>
<td style="background:Lightgray">океан
</td>
<td style="background:Lightgray">океан
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-60-70-ll.rar">0.2</a>
</p>
</td>
<td>океан
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-60-70.7z">0.01</a>
</p>
</td></tr>
<tr>
<td>N-02-60
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-02-60.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-02-60-ul.rar">0.6</a>
</p>
</td>
<td style="background:Lightgray">
</td>
<td style="background:Lightgray">
</td>
<td style="background:Lightgray">
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-02-60.7z">0.10</a>
</p>
</td></tr>
<tr>
<td>N-02-65
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-02-65.jpg">посмотреть</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-02-65-ul.rar">0.7</a>
</p>
</td>
<td style="background:Lightgray">
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-02-65-ll.rar">1.1</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-02-65-lr.rar">0.8</a>
</p>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-02-65.7z">0.15</a>
</p>
</td></tr>
<tr>
<td>N-02-70
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-preview/n-02-70.jpg">посмотреть</a>
</p>
</td>
<td colspan="4">
<div><center><a rel="nofollow" class="external text" href="https://yadi.sk/d/5Q8nTvb0pKjPx/n-02-70.rar">0.1</a></center></div>
</td>
<td>
<p><a rel="nofollow" class="external text" href="/data/landsat-mosaic-etm-mrsid/n-02-70.7z">0.11</a>
</p>
</td></tr></tbody></table>

### <a id="Карта"></a>Карта

Нажмите на картинке для просмотра увеличенной версии.\
Покрытие мозаиками в формате GeoTIFF. [Скачать](https://yadi.sk/d/5Q8nTvb0pKjPx/mosaics-geotiff.7z) покрытие доступных данных в формате shape.

[![Landsat-merge-t01.gif](/images/wiki/landsat-mosaics/Landsat-merge-t01.gif)](/images/landsat-merge-t01b.gif)

Мозаики в формате MrSID. [Скачать](/data/landsat-mosaic-etm-mrsid/mosaics-mrsid.7z) покрытие доступных данных в формате shape.

[![Landsat-merge-01.gif](/images/wiki/landsat-mosaics/Landsat-merge-01.gif)](/images/landsat-merge-01b.gif)

### <a id="Ссылки_по_теме"></a>Ссылки по теме

- [Описание и получение данных Blue Marble Next Generation](/qa/bluemarble/)
