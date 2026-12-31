---
title: 'Описание данных мозаик Landsat/ETM+/TM'
ann: 'Подробности о данных'
created: 2010-03-27
authors:
  - name: 'Игорь Поспелов (taimyr)'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=3'
forumThread: 5044
---

Данные представляют собой трехканальные (используется комбинация каналов 7-4-2) мозаики из сцен [Landsat 7](/projects/ss/sat/landsat-7/)/[ETM+](/projects/ss/sensor/etmplus/). Актуальность данных 1999 - 2002 гг., в мозаике могут использоваться сцены за разные годы.

Данные GeoTIFF заархивированы RAR 3.71 и разбиты на 4 фрагмента (верхний-левый, верхний-правый, нижний-левый, нижний-правый), данные MrSID представлены мозаиками целиком и упакованы 7z.

Определить необходимую мозаику можно используя покрытие-разграфку для данных в формате shape ([скачать](/data/landsat-mosaic-etm-geotiff/landsat-mosaics-etm.7z)).

Источники данных:

- [Global Land Cover Facility](ftp://ftp.glcf.umiacs.umd.edu/glcf/Mosaic_Landsat/)
- [Glovis](http://glovis.usgs.gov)

Все данные - Public Domain.

Колонка MrSID дает доступ к единым мозаикам (не разбитым на четыре фрагмента), но сжатым с помощью MrSID, с определенными потерями качества.

Сравнительное качество MrSID и TIFF (для просмотра полного изображения - щелкните по картинке для получения изображения в масштабе 1:15 000):

| GeoTIFF | MrSID |
| --- | --- |
| [<img src="/images/landsat-mosaics-02.jpg" alt="MrSID" width="300" height="220" border="0">](/images/landsat-mosaics-02b.jpg)<a href="/images/landsat-mosaics-01b.jpg" target="_blank"></a> | [<img src="/images/landsat-mosaics-01.jpg" alt="GeoTIFF" width="300" height="220" border="0">](/images/landsat-mosaics-01b.jpg) |

## Ссылки по теме
