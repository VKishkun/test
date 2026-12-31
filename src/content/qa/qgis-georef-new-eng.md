---
title: 'Georeferencing raster data in QGIS using polynomials'
ann: 'Description and latests news about development of enhanced Georeferencer plugin.'
forumThread: 2602
related:
  - title: 'Географическая привязка данных с помощью QGIS'
    href: '/qa/georef-qgis/'
---

Important: this page is outdated and left for historical purposes. Georeferencing module is included in QGIS core and does not require separate installation anymore. The process of georeferencing is described in details in "[Geographic referencing of the data with QGIS](/qa/georef-qgis/)" (article available only in Russian).

**Contents**

1. [Description](#01)
2. [Download](#02)
3. [Install](#03)

## <a id="01"></a>1. Description

Georeferencing of raster data in QGIS is accomplished using Georeferencer plugin ([more](/qa/georef-qgis/) in Russian). However this module allows transforming rasters using so called Helmert transformation, which is shifting and translating rasters. Obviously, this is not enough to georeference distorted materials, like scanned ones.

It is possible to use other software, such as GDAL ([more](/qa/georef-gdal/) in Russian), which allows to use more appropriate polynomial transformations ([more](/qa/polynom/) in Russian). As QGIS includes GDAL functions, it is possible to use them to enhance Georeferencer functionality using them.

Enhanced Georeferencer can perform 1st, 2nd, 3rd order polynomial and thin plate splines transformation.

## <a id="02"></a>2. Download

Source code for the enhanced Georeferencer module can be obtained from SVN.

```
svn checkout http://svn.gis-lab.info/qgis-gdal-georef/trunk/ georeferencer
```

Or get separate binary dll for Windows ([latest trunk](http://svn.gis-lab.info/qgis-gdal-georef/libs/georefplugin_latest.dll)).

## <a id="03"></a>3. Install

To install on Windows, copy dll to C:\\OSGeo4W\\apps\\qgis-dev\\plugins\\

To install this plugin from source code, it is necessary to first install from source codes QGIS itself ([more in Russian](http://blog.gis-lab.info/2008-11/install-qgisubuntu/)), after the plugin is installed like that:

```
cd build
rm -rfv src/plugins/georeferencer
cd ../src/plugins/
rm -rvf georeferencer
svn co http://svn.gis-lab.info/qgis-gdal-georef/trunk georeferencer
cd -
make georefplugin
make install
```

Installed plugin replaces current Georeferencer. Plugin is tested in OSGeo4W QGIS-1.5 and under Mandriva Linux.

![georef interface](/images/qgis-georef-new-03.gif)
