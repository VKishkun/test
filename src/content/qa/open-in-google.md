---
title: 'Открытие нужной точки из Arcview GIS в Google Maps/Earth'
ann: 'О том как быстро, выбрав нужную точку на карте в Arcview открыть ее в браузере с Google Maps или Google Earth.'
created: 2007-04-15
authors:
  - name: 'Александр Маниша'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=1394'
forumThread: 1471
---

Данное расширение дает возможность открыть окно Google Maps или запустить Google Earth с фокусом в точке, указанной пользователем в окне вида Arcview GIS. Для работы необходимо загрузить ([версия 1](/programs/avenue/open-in-google-maps-earth.zip), [версия 2](/programs/avenue/open-in-google-maps-earth-v2.7z), [версия 3](/programs/avenue/open-in-google-maps-earth-v3.7z) - увеличена числовая разрядность результа) и включить расширение в списке дополнительных модулей ArcView (File\\Extensions...).

[![описание](/images/wiki/_shared/Open-in-google-01.gif)](/images/wiki/_shared/Open-in-google-01.gif "описание")

На панели инструментов появится набор из двух кнопок Открыть в Google Maps/Earth, позволяющий для выбранной точки запустить по выбору пользователя окно браузера с Google Maps (GM) или запустить Google Earth (GE). При это в GM и GE изображение будет отцентрировано по точке, выбранной в Arcview.

[![описание](/images/wiki/_shared/Open-in-google-04.gif)](/images/wiki/_shared/Open-in-google-04.gif "описание")

Расширение работает как со спроецированным видом, так и в географической системе координат. Для работы нужно выбрать нужный инструмент, и просто щелкнуть в интересующей точке в Виде Arcview GIS.

Так как снимки в базе данных Google, весьма разнородны (это и Landsat, и Quickbird, и различные аэрофотоснимки), пользователю предоставляется возможность выбрать уровень детализации (Level of Detail (LOD), или проще говоря увеличение, при котором он хочет увидеть снимок. Однако, при выборе большого увеличения, для данной точки, если подробная съемка отсутствует, Google Maps будет показывать соответствующее сообщение об ошибке и нужно будет уменьшить масштаб.

[![описание](/images/wiki/_shared/Open-in-google-02.gif)](/images/wiki/_shared/Open-in-google-02.gif "описание")

[![описание](/images/wiki/_shared/Open-in-google-03.gif)](/images/wiki/_shared/Open-in-google-03.gif "описание")

При выборе инструмента GE, в котором увеличение происходит "на лету", выбирать LOD нет необходимости. Нужно иметь ввиду, что с некоторыми версиями Google Earth программа может работать некорректно или GE может не запускаться. В такой ситуации необходимо в свойствах файла googleearth.exe (Properties\\Compatibility\\Run this program in compatibility mode) в параметрах совместимости выбрать систему Windows NT ([подробнее](/qa/hotlink-anytype/)). Если и это не помогло, то необходимо попробовать, перед использованием расширения открыть Google Earth или браузер.

## <a id="См._также"></a>См. также

- [Открытие объектов из QGIS в Google Maps/Earth](/qa/qgis2google/)
