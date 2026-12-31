---
title: 'Transfer vector features from QGIS to Google Earth'
ann: 'Instrument description and ways to get it.'
created: 2008-12-08
authors:
  - name: 'Максим Дубинин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2'
forumThread: 2615
---

This extensions allow running Google Earth and transfer vector objects from QGIS map canvas. Layers opened in GE are stored in temporary folder and removed after QGIS is closed. Layer symbology can be imported from QGIS layers or set up separately. If attribute table contains populated `NAME` field, its value is also imported. This tool works only with vector layers.

Native data CRS should be Geographic (lat/long), WGS 84 (EPSG:4326), data can also be in other geographic CRS, but will be treated as 4326. The CRS of the map canvas is not important, if you want you can set the projection to anything you'd like, only native CRS will matter. If after transfering, Google Earth zooms in to the area around 0,0, you need to check native CRS of your data, most probably it is not Geographic, but projected.

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Installation notes](#Installation_notes)
  - [1.1 Binary files](#Binary_files)
  - [1.2 Source code](#Source_code)
- [2 How does it work](#How_does_it_work)
  - [2.1 "Send feature" tool](#"Send_feature"_tool)
  - [2.2 "Send layer" tool](#"Send_layer"_tool)
  - [2.3 Plugin settings](#Plugin_settings)
- [3 Demo](#Demo)
- [4 Contacts](#Contacts)
- [5 Ссылки по теме](#Ссылки_по_теме)

### <a id="Installation_notes"></a>Installation notes

The plugin sources and ready to run binary files for Windows are available.

#### <a id="Binary_files"></a>Binary files

To work with plugin under Windows you need:

1. download and install QGIS 1.8 or higher ([read more](/qa/qgis-osgeo4w/))
2. [download](http://svn.gis-lab.info/qgis2google2/bin/qgis2googleplugin.dll) plugin
3. copy plugin into QGIS plugins directory (usually `C:\OSGeo4W\apps\qgis-dev\plugins`)

To work with plugin under Linux you need:

1. install QGIS 1.8 or higher. If packages for your distribution are not available — you need to compile QGIS from source
2. [download](http://svn.gis-lab.info/qgis2google2/bin/libqgis2googleplugin.so) plugin
3. copy plugin into QGIS plugins directory (usually `/usr/lib/qgis/plugins`)

After installing you should run QGIS and enable the qgis2google in Plugin Manager ("Modules → Manage plugins").

#### <a id="Source_code"></a>Source code

You can obtain sources (GNU GPL v2) from our [Github](https://github.com/nextgis/qgis2google) page:

```
git clone git@github.com:nextgis/qgis2google.git
```

### <a id="How_does_it_work"></a>How does it work

After plugin activation a new toolbar appears

[![Qgis2google-01.png](/images/wiki/_shared/Qgis2google-01.png)](/images/wiki/_shared/Qgis2google-01.png)

#### <a id=".22Send_feature.22_tool"></a><a id="&quot;Send_feature&quot;_tool"></a>"Send feature" tool

[![Qgis2google-02.png](/images/wiki/_shared/Qgis2google-02.png)](/images/wiki/_shared/Qgis2google-02.png)

This instrument is used to click on the feature of the active layer. The feature being clicked is converted in KML and transfered in Google Earth.

#### <a id=".22Send_layer.22_tool"></a><a id="&quot;Send_layer&quot;_tool"></a>"Send layer" tool

[![Qgis2google-03.png](/images/wiki/_shared/Qgis2google-03.png)](/images/wiki/_shared/Qgis2google-03.png)

This instrument transfers the whole active layer. Single symbol or unique value symbology can be imported as well as layer transparency.

#### <a id="Plugin_settings"></a>Plugin settings

[![Qgis2google-04.png](/images/wiki/_shared/Qgis2google-04.png)](/images/wiki/_shared/Qgis2google-04.png)

This button opens plugin settings dialog

[![Qgis2google-05.png](/images/wiki/_shared/Qgis2google-05.png)](/images/wiki/_shared/Qgis2google-05.png)

Here you can configures alternative symbology to used when "Override layer's current style settings" is switched on.

### <a id="Demo"></a>Demo

[Archived Flash demo](/images/qgis2google-09.swf) (how to open Ecoregions layer from [Geosample](/qa/geosample/) data set in Google Earth).

**Warning**: video size is about 100 Mb.

[![Qgis2google-06.gif](/images/wiki/_shared/Qgis2google-06.gif)](/images/wiki/_shared/Qgis2google-06.gif)

### <a id="Contacts"></a>Contacts

If you want report a bug, make suggestion or have a question about the plugin, please [contact us](/contacts/).

### <a id="Ссылки_по_теме"></a>Ссылки по теме

- [Открытие нужной точки из Arcview GIS в Google Maps/Earth](/qa/open-in-google/)
