---
title: 'Creating tiles from QGIS projects using QTiles'
ann: 'Tool for creating tiles from QGIS projects.'
created: 2012-12-26
authors:
  - name: 'Aexander Bruy'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=5325'
forumThread: 12521
---

QTiles is a QGIS plugin that is designed to create multilevel tile cache according to the [Slippy Map](http://wiki.openstreetmap.org/wiki/Slippy_map_tilenames) specification. Such cache can be than used in mobile apps, web maps or used on desktop. Target software should be able to work with tile caches and understand specification.

<table bgcolor="Lightblue">
<tbody><tr>
<td>Made by
</td>
<td><a href="http://nextgis.ru" rel="nofollow"><img alt="Nextgis.png" src="/images/wiki/_shared/Nextgis.png" decoding="async" width="100" height="33"></a>
</td>
<td>Opensource GIS development and projects
</td></tr></tbody></table>

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Installation](#Installation)
- [2 How does it work](#How_does_it_work)
- [3 Contacts](#Contacts)
- [4 Links](#Links)

## <a id="Installation"></a>Installation

Plugin is available via [official repository](http://plugins.qgis.org/plugins/).

QTiles is designed for QGIS version 1.9.0 and higher. There are no dependencies, all necessary files are included in package.

You can also obtain Python sources from our SVN:

```
git clone https://github.com/nextgis/QTiles
```

If you don't see the plugin, have a look at [Installing plugins](/qa/qgis-install-plugin/).

## <a id="How_does_it_work"></a>How does it work

After plugin installation and startup by clicking

[![Plugin button](/images/wiki/_shared/Qtiles-01.png)](/images/wiki/_shared/Qtiles-01.png "Plugin button")

main window will appear

[![Plugin main window](/images/wiki/qtiles-eng/Qtiles-02-eng.png)](/images/wiki/qtiles-eng/Qtiles-02-eng.png "Plugin main window")

"Output" group is used to select output type: as directory structure or as ZIP-archive. Tiles themselves are saved in PNG format.

Group «Extent» allow to set desired geographic extent of the map. You can select one of the following options:

- Canvas extent — current canvas extent will be used
- Full extent — **full** extent of **all** project layers will be used
- Layer extent — output extent will be the same as extent of the selected layer

In «Zoom» group one can set zoom levels. In most cases maximum zoom 18 is enough, but plugin can generate tiles for "deeper" zoom levels. "Depth" depends on the map detalization on certain scales.

"Parameters" group is used to define tile size. Supported values are 128 - 2048 pixels per side.

Press "ОК" to start tile generation and "Cancel" to terminate it.

## <a id="Contacts"></a>Contacts

If you want to report a bug or want to make a suggestion — use [bugtracker](http://hub.qgis.org/projects/qtiles/issues). If you have any other inquiry, you can [contact us](http://www.nextgis.org/contact/) directly.

This plugin was developed by [NextGIS](http://nextgis.ru) for the UNDP/GEF «Developing GIS-based interactive maps territory control system for pilot steppe reserves» ([more in Russian](http://savesteppe.org/project/ru/archives/1262)).

## <a id="Links"></a>Links

- [Installing plugins in QGIS](/qa/qgis-install-plugin/)
- [QGIS documentation](http://qgis.org/en/docs/index.html)
