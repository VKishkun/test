---
title: 'Calculating shortest path in QGIS using Road graph'
ann: 'Calculate the shortest path between two points on any polyline layer'
created: 2011-01-15
authors:
  - name: 'Alexander Bruy'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=5325'
forumThread: 6803
related:
  - title: 'pgRouting Project'
    href: 'http://www.pgrouting.org/'
  - title: 'pgRouting, OpenStreetMap, and QGIS'
    href: 'http://www.carsonfarmer.com/?p=799'
---

Road graph is a C++ plugin for QGIS, that calculates the shortest path between two points on any polyline layer and plots this path over the road network.

**Contents**

1. [Installation notes](#01)
2. [How does it work](#02)
3. [Contacts](#contacts)

## <a id="01"></a>1. Installation notes

Source code of the plugin and ready to run binary files for both Windows and Linux are available via SVN.

**Binary files**

To work with plugin under Windows you need:

1. download and install QGIS 1.6 or higher ([read more](/qa/qgis-osgeo4w/))
2. [download](http://svn.gis-lab.info/road-graph/binary/roadgraphplugin.dll) the plugin and copy it to the QGIS plugins folder

To work with plugin under Linux you need:

1. install QGIS 1.6 or higher. If packages for your distribution are not available — you need to compile QGIS from source
2. [download](http://svn.gis-lab.info/road-graph/binary/libroadgraphplugin.so) the plugin and copy it to the QGIS plugins folder. **NOTE:** plugin compiled under Debian Squeeze

We recommend to check md5sums after plugin download:

```
888c0ddf08384dde45a7e16ffeee6f8c roadgraphplugin.dll
f48a317381c8d0ef5098f1918f835ca9 libroadgraphplugin.so
```

After installing you should run QGIS and enable the Road graph plugin in Plugin manager («Modules → Manage plugins»).

**Source code**

You can obtain sources from SVN:

```
svn co http://svn.gis-lab.info/road-graph road-graph
```

Build instructions are located in the file INSTALL (or INSTALL.ru for Russian).

## <a id="02"></a>2. How does it work

After plugin activation you will see additional panel on the left side of the main QGIS window:

![Plugin panel](/images/road-graph-01.png)

Main features:

- calculate path, it's length and travel time;
- optimize by length or by travel time;
- export path in vector layer;
- highlight roads directions (this is slow, used mainly for debug purposes and for the settings testing)

As a roads layer you can use any polyline vector layer in any QGIS supported format. Two lines with a common point are considered connected. **WARNING:** It is required to use layer CRS as project CRS while editing roads layer. This is due to the fact that recalculation of the coordinates between different CRS introduce some errors that can result in discontinuities, even when the «snapping» is used.

In the layer attribute table the folloving fields can be used:

- speed on road section — numeric field;
- direction — any type, that can be casted to string. Forward and reverse directions are correspond to the one-way road, both directions — two-way road.

If some fields don't have any value or do not exists — default values are used. You can change defaults and some plugin settings in plugin settings dialog.

![Plugin settings](/images/road-graph-03.png)

You can select start and end points with special buttons <img src="/images/road-graph-02.png" alt="Select points tool" width="32" height="32"> near the fields or enter coordinates by hand.

Pressing «Calculate» button will run shortest path calculation using optimization criterion, selected in «Criterion» combobox. Button «Export» allow you exporting calculated path into new vector layer, and button «Clear» will erase all fields, remove points and calculated path from map camvas.

Here is screenshot of the plugin in action.

![Plugin in the action](/images/road-graph-04.png)

## <a id="contacts"></a>3. Contacts

If you want report a bug, make suggestion or have a question about the plugin, please [contact us](mailto:YakushevS@list.ru). Plugin author — Yakushev Sergey ([stopa85](https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=7751)).
