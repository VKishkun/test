---
title: 'Using WMS data in desktop GIS'
ann: 'How to make use of WMS data'
created: 2009-09-28
authors:
  - name: 'Максим Дубинин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2'
forumThread: 3962
related:
  - title: 'Begin working with MapServer'
    href: '/qa/mapserver-begin/'
  - title: 'Create web-map usign MapServer. Introduction'
    href: '/qa/mapserver/'
---

Let say you have a link to some WMS service, this article describes what you need to do to make use of this link and load data using this service in your GIS software. We show how tos for 3 widely used software, starting from free one. Most of the other commercial and free GIS software have ability to work with WMS.

1. Using WMS in:
   - [QGIS](#qgis)
   - [ArcGIS](#ag)
   - [ArcGIS Explorer](#age)

**<a id="qgis"></a>QGIS**

WMS-layer in QGIS is loaded using menu option Layer\\Add WMS layer. Click on New button in the window and enter parameters of the connection. Most often the needed parameters are arbitrary name of the service and its URL, which often includes signs "&" or "?" in the end of the line.

You can try this examples:

```
http://gis-lab.info/cgi-bin/wmsworld?
```

```
http://gis-lab.info/cgi-bin/wmsopenifl?
```

![qgis-wms](/images/mapserver-wms-01.gif)

Click OK and then Connect. After the connection is set, choose layers and click Add. Layers will be added to the list of layers of the main map window.

![qgis-wms](/images/mapserver-wms-02.gif)

If there are several possible options for graphic formats, try PNG first, as the background will be transparent, this helps.

**<a id="ag"></a>ArcGIS**

In ArcGIS you can load WMS-layers through Add Data window. After opening this window, select GIS Servers under Look in: in the top right area of the window and hit WMS Servers, which will ask you for the URL of the WMS.

![arcgis-wms](/images/mapserver-wms-05.gif)

After you've entered URL click Get Layers and select needed layers.

![arcgis-wms](/images/mapserver-wms-06.gif)

**<a id="age"></a>ArcGIS Explorer**

WMS-layers in ArcGIS Explorer are opened as any other data using File\\Open... menu,where you need to switch to Servers section and hit WMS. In the new dialog, enter URL of WMS.

![age-wms](/images/mapserver-wms-03.gif)

After clicking Ok, you will be asked to select some parameters, such as raster resolution, layers used and zoom level after layers are loaded.

![age-wms](/images/mapserver-wms-04.gif)

As WMS serves data in raster format, on smaller scales you can see pixelization effect - this is normal.
