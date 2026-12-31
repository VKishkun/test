---
title: 'Описание и получение данных MODIS Blue Marble Next Generation'
ann: 'Описание и загрузка данных'
created: 2010-03-27
authors:
  - name: 'Максим Дубинин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2'
forumThread: 5104
---

Эта статья представляет краткое описание данных Blue Marble Next Generation, набора данных о рельефе и растительном покрове Земли глобального охвата. Набор может быть полезен в первую очередь для иллюстративных и образовательных целей. Так как данные распространяются в графических форматах (JPEG, PNG), обычных геоданных в них нет. Например, в файле рельефа нет данных о высотах, они редуцированы до диапазона 0-255. Он годится как, например, источник данных о яркости пикселя в зависимости от высоты и создания цветовых отмывок рельефа в совокупности с данными из других источников (см. например Рельеф+снимок).

## <a id="О_данных"></a>О данных

Источник данных: [Earth Observatory](http://earthobservatory.nasa.gov/Features/BlueMarble/BlueMarble_monthlies.php)

Данные находятся в географической (Plate Carree) проекции на эллипсоиде WGS84.

Данные распространяются в трех разрешениях:

- 8000 м на пиксел - глобально, размер файла 1-2 Mb, 5400x2700 пикселей, формат JPEG.
- 2000 м на пиксел - глобально, размер файла 6-20 Mb, 21600x10800 пикселей, формат JPEG.
- 2000 м на пиксел - 8 блоков, размер файла 100-300 Mb, 21600x10800 пикселей каждый блок, формат PNG.

Схема разбивки блоков ([скачать](/data/bluemarble/bmgrid.7z) схему в формате shape):

[![Bluemarble-01.gif](/images/wiki/_shared/Bluemarble-01.gif)](/images/wiki/_shared/Bluemarble-01.gif)

Тематика данных:

- Батиметрия (поверхность дна океанов). Источник: [GEBCO](http://www.bodc.ac.uk/projects/international/gebco/gebco_digital_atlas/)
- Рельеф земной поверхности. Источник: [SRTM](/qa/srtm/)
- Ежемесячный ландшафтный покров земной поверхности. Источник: [MODIS](/projects/ss/sensor/modis/), съемка 2004 года.
- Теневая отмывка рельефа суши. Источники: MODIS, июль 2004 и SRTM
- Теневая отмывка рельефа суши и подводного рельефа. Источники: MODIS, июль 2004, SRTM и GEBCO.

Данным добавлены [world-файлы](/qa/tfw/) обеспечивающие привязку в систему координат WGS84 с достаточной степенью точности.

Имена файлов данных укорочены и упрощены по сравнению с оригинальными. Пример оригинального названия: world.200409.3x5400x2700.jpg, упрощенного: world_200409.jpg. Для 500-метровых фрагментов, исходное: world.topo.bathy.200401.3x21600x21600.A1.png, упрощенное: world_topo_bathy_200401_A1.png.

Подробная информация:

- R. Stöckli, E. Vermote, N. Saleous, R. Simmon, and D. Herring. True color earth data set includes seasonal dynamics. EOS, 87(5):49, 55, 2006 ([PDF](http://www.iac.ethz.ch/staff/stockli/publications/stockli_bluemarble_EOS.2006.pdf)).
- Reto Stöckli, Eric Vermote, Nazmi Saleous, Robert Simmon and David Herring. The Blue Marble Next Generation - A true color earth dataset including seasonal dynamics from MODIS. May 30, 2007 ([PDF](http://snowy.arsc.alaska.edu/nasa/readme.pdf)).

## <a id="Получение_данных"></a>Получение данных

Если вам необходимы географически привязанные данные, скачайте так же файл по ссылке wld. Для получения данных 500-метрового разрешения, определите нужный фрагмент по разграфке приведенной выше и перейдите в нужную папку используя ссылку в таблице. Для предварительного просмотра можно использовать ссылку из колонки превью, по ссылке находится уменьшенное до 600 пикселей по ширине 8000-метровое изображение.

| Тема/Разрешение | Превью | 8000 м | 2000 м | 500 м |
| --- | --- | --- | --- | --- |
| Батиметрия | [посмотреть](/data/bluemarble/preview/gebco_bathy_8km.jpg) | [1 Mb](/data/bluemarble/8000m/gebco_bathy_8km.jpg) / [wld](/data/bluemarble/8000m/gebco_bathy_8km.jgw) | [7 Mb](/data/bluemarble/2000m/gebco_bathy_2km.jpg)/ [wld](/data/bluemarble/2000m/gebco_bathy_2km.jgw) |  |
| Рельеф | [посмотреть](/data/bluemarble/preview/srtm_8km.jpg) | [1 Mb](/data/bluemarble/8000m/srtm_8km.jpg) / [wld](/data/bluemarble/8000m/srtm_8km.jgw) | [7 Mb](/data/bluemarble/2000m/srtm_2km.jpg) / [wld](/data/bluemarble/2000m/srtm_2km.jgw) |  |
| Рельеф+снимок | [посмотреть](/data/bluemarble/preview/world_topo_200407_8km.jpg) | [2 Mb](/data/bluemarble/8000m/world_topo_200407_8km.jpg) / [wld](/data/bluemarble/8000m/world_topo_200407_8km.jgw) | [22 Mb](/data/bluemarble/2000m/world_topo_200407_2km.jpg) / [wld](/data/bluemarble/2000m/world_topo_200407_2km.jgw) |  |
| Рельеф+батиметрия+снимок | [посмотреть](/data/bluemarble/preview/world_topo_bathy_200407_8km.jpg) | [2 Mb](/data/bluemarble/8000m/world_topo_bathy_200407_8km.jpg) / [wld](/data/bluemarble/8000m/world_topo_bathy_200407_8km.jgw) | [22 Mb](/data/bluemarble/2000m/world_topo_bathy_200407_2km.jpg) / [wld](/data/bluemarble/2000m/world_topo_bathy_200407_2km.jgw) | [список](/data/bluemarble/500m/00TopoBathy) |
| Январь | [посмотреть](/data/bluemarble/preview/world_200401_8km.jpg) | [2 Mb](/data/bluemarble/8000m/world_200401_8km.jpg) / [wld](/data/bluemarble/8000m/world_200401_8km.jgw) | [22 Mb](/data/bluemarble/2000m/world_200401_2km.jpg) / [wld](/data/bluemarble/2000m/world_200401_2km.jgw) | [список](/data/bluemarble/500m/01January) |
| Февраль | [посмотреть](/data/bluemarble/preview/world_200402_8km.jpg) | [2 Mb](/data/bluemarble/8000m/world_200402_8km.jpg) / [wld](/data/bluemarble/8000m/world_200402_8km.jgw) | [22 Mb](/data/bluemarble/2000m/world_200402_2km.jpg) / [wld](/data/bluemarble/2000m/world_200402_2km.jgw) | [список](/data/bluemarble/500m/02February) |
| Март | [посмотреть](/data/bluemarble/preview/world_200403_8km.jpg) | [2 Mb](/data/bluemarble/8000m/world_200403_8km.jpg) / [wld](/data/bluemarble/8000m/world_200403_8km.jgw) | [22 Mb](/data/bluemarble/2000m/world_200403_2km.jpg) / [wld](/data/bluemarble/2000m/world_200403_2km.jgw) | [список](/data/bluemarble/500m/03March) |
| Апрель | [посмотреть](/data/bluemarble/preview/world_200404_8km.jpg) | [2 Mb](/data/bluemarble/8000m/world_200404_8km.jpg) / [wld](/data/bluemarble/8000m/world_200404_8km.jgw) | [22 Mb](/data/bluemarble/2000m/world_200404_2km.jpg) / [wld](/data/bluemarble/2000m/world_200404_2km.jgw) | [список](/data/bluemarble/500m/04April) |
| Май | [посмотреть](/data/bluemarble/preview/world_200405_8km.jpg) | [2 Mb](/data/bluemarble/8000m/world_200405_8km.jpg) / [wld](/data/bluemarble/8000m/world_200405_8km.jgw) | [22 Mb](/data/bluemarble/2000m/world_200405_2km.jpg) / [wld](/data/bluemarble/2000m/world_200405_2km.jgw) | [список](/data/bluemarble/500m/05May) |
| Июнь | [посмотреть](/data/bluemarble/preview/world_200406_8km.jpg) | [2 Mb](/data/bluemarble/8000m/world_200406_8km.jpg) / [wld](/data/bluemarble/8000m/world_200406_8km.jgw) | [22 Mb](/data/bluemarble/2000m/world_200406_2km.jpg) / [wld](/data/bluemarble/2000m/world_200406_2km.jgw) | [список](/data/bluemarble/500m/06June) |
| Июль | [посмотреть](/data/bluemarble/preview/world_200407_8km.jpg) | [2 Mb](/data/bluemarble/8000m/world_200407_8km.jpg) / [wld](/data/bluemarble/8000m/world_200407_8km.jgw) | [20 Mb](/data/bluemarble/2000m/world_200407_2km.jpg) / [wld](/data/bluemarble/2000m/world_200407_2km.jgw) | [список](/data/bluemarble/500m/07July) |
| Август | [посмотреть](/data/bluemarble/preview/world_200408_8km.jpg) | [2 Mb](/data/bluemarble/8000m/world_200408_8km.jpg) / [wld](/data/bluemarble/8000m/world_200408_8km.jgw) | [20 Mb](/data/bluemarble/2000m/world_200408_2km.jpg) / [wld](/data/bluemarble/2000m/world_200408_2km.jgw) | [список](/data/bluemarble/500m/08August) |
| Сентябрь | [посмотреть](/data/bluemarble/preview/world_200409_8km.jpg) | [2 Mb](/data/bluemarble/8000m/world_200409_8km.jpg) / [wld](/data/bluemarble/8000m/world_200409_8km.jgw) | [20 Mb](/data/bluemarble/2000m/world_200409_2km.jpg) / [wld](/data/bluemarble/2000m/world_200409_2km.jgw) | [список](/data/bluemarble/500m/09September) |
| Октябрь | [посмотреть](/data/bluemarble/preview/world_200410_8km.jpg) | [2 Mb](/data/bluemarble/8000m/world_200410_8km.jpg) / [wld](/data/bluemarble/8000m/world_200410_8km.jgw) | [22 Mb](/data/bluemarble/2000m/world_200410_2km.jpg) / [wld](/data/bluemarble/2000m/world_200408_2km.jgw) | [список](/data/bluemarble/500m/10October) |
| Ноябрь | [посмотреть](/data/bluemarble/preview/world_200411_8km.jpg) | [2 Mb](/data/bluemarble/8000m/world_200411_8km.jpg) / [wld](/data/bluemarble/8000m/world_200411_8km.jgw) | [22 Mb](/data/bluemarble/2000m/world_200411_2km.jpg) / [wld](/data/bluemarble/2000m/world_200411_2km.jgw) | [список](/data/bluemarble/500m/11November) |
| Декабрь | [посмотреть](/data/bluemarble/preview/world_200412_8km.jpg) | [2 Mb](/data/bluemarble/8000m/world_200412_8km.jpg) / [wld](/data/bluemarble/8000m/world_200412_8km.jgw) | [22 Mb](/data/bluemarble/2000m/world_200412_2km.jpg) / [wld](/data/bluemarble/2000m/world_200412_2km.jgw) | [список](/data/bluemarble/500m/12December) |

### <a id="Ссылки_по_теме"></a>Ссылки по теме

- [Получение данных Landsat/ETM+ 2000 года в виде мозаик](/qa/landsat-mosaics/)
