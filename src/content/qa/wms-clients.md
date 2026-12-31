---
title: 'Работа с WMS в ПО ГИС'
ann: 'О том, как использовать данные WMS-сервиса.'
created: 2009-09-28
authors:
  - name: 'Максим Дубинин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2'
forumThread: 3962
related:
  - title: 'Начало работы с MapServer'
    href: '/qa/mapserver-begin/'
  - title: 'Создание картографических сервисов с использованием MapServer. Введение'
    href: '/qa/mapserver/'
---

- **Используя:**

<ol>
<ul>
<li><a href="#qgis">QGIS</a></li>
<li><a href="#ag">ArcGIS</a></li>
<li><a href="#age">ArcGIS Explorer</a></li>
</ul>
</ol>

В большинстве современных ГИС есть средства загрузки и работы со слоями WMS. Мы иллюстрируем работу с созданным сервисом в QGIS, ArcGIS и ArcGIS Explorer.

**<a id="qgis"></a>QGIS**

WMS-слой в QGIS подключается с помощью Layer\\Add WMS layer. В появившемся окне нужно нажать на кнопку New (новый) и ввести параметры нового соединения. При этом URL должен быть равен значению параметра wms_onlineresource, включая знак "&" в конце строки.

![qgis-wms](/images/mapserver-wms-01.gif)

После установки соединения необходимо выбрать и слои для загрузки.

![qgis-wms](/images/mapserver-wms-02.gif)

**<a id="ag"></a>ArcGIS**

В ArcGIS загрузка WMS-слоев производится через добавление темы. После чего в выпадающем списке (Look in) нужно выбрать GIS Servers, нажать на WMS Servers и ввести URL WMS.

![arcgis-wms](/images/mapserver-wms-05.gif)

После ввода URL нужно нажать на Get Layers и выбрать загружаемые слои.

![arcgis-wms](/images/mapserver-wms-06.gif)

**<a id="age"></a>ArcGIS Explorer**

Подключение WMS-слоев, как и любых других данных в ArcGIS Explorer осуществляется через меню File\\Open..., в котором нужно переключиться на раздел Servers и выбрать кнопку WMS. В появившееся окно нужно ввести адрес WMS-сервиса в интернет.

![age-wms](/images/mapserver-wms-03.gif)

После нажатия на Ok, будет предложено также выбрать некоторые параметры отображения, такие как растровое разрешение, отображаемые слои и зумирование после загрузки на загруженные слои.

![age-wms](/images/mapserver-wms-04.gif)

Так как WMS выдает данные в растровом формате, на мелких масштабах может быть заметна пикселизация.
