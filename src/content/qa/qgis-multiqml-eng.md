---
title: 'Applying single legend to multiple layers'
ann: 'Tool background and description.'
created: 2009-01-10
authors:
  - name: 'Максим Дубинин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2'
forumThread: 9793
---

This tool can be used for applying a single legend file (qml) for multiple raster or vector layers in QGIS.

<table bgcolor="Lightblue">
<tbody><tr>
<td>Made by
</td>
<td><a href="http://nextgis.ru" rel="nofollow"><img alt="Nextgis.png" src="/images/wiki/_shared/Nextgis.png" decoding="async" width="100" height="33"></a>
</td>
<td>Opensource GIS development and projects
</td></tr></tbody></table>

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Installation notes](#Installation_notes)
- [2 How does it work](#How_does_it_work)
- [3 Demo](#Demo)
- [4 Contacts](#Contacts)
- [5 Links](#Links)

### <a id="Installation_notes"></a>Installation notes

Plugin is available via QGIS [official repository](http://plugins.qgis.org/plugins/plugins.xml).

MultiQML is under development and tested with QGIS 2.0 and higher.

You can obtain sources with this command:

```
git pull git@github.com:nextgis/MultiQML.git
```

### <a id="How_does_it_work"></a>How does it work

After plugin installation and startup by clicking

[![Multiqml-icon.png](/images/wiki/_shared/Multiqml-icon.png)](/images/wiki/_shared/Multiqml-icon.png)

main window will appear:

[![Multiqml-01-eng.png](/images/wiki/qgis-multiqml-eng/Multiqml-01-eng.png)](/images/wiki/qgis-multiqml-eng/Multiqml-01-eng.png)

At left there is a layers list which shows layers depending of the active selector «Raster» or «Vector». To apply style to layers:

- select layers in list (press "Select all layers" to select all available layers of the given type)
- if you want to make style default — check "Save as default" checkbox
- press "Apply style" button and select desired `.qml`

To restore original styles: select layers and press "Restore initial style".

### <a id="Demo"></a>Demo

In this demo, the tool is used to apply a single legend to series of uniformly indexed raster, that have comparable color tables. During demo it is also used to use single min-max legends for series of USGS dems.

\<object width="943" height="576"\>

```
 <param name="movie" value="/images/qgis-multiqml-01.swf">
 <embed src="/images/qgis-multiqml-01.swf" width="943" height="576">
 </embed>
```

\</object\>

### <a id="Contacts"></a>Contacts

If you want report a bug or want make suggestion — use [bugtracker](https://github.com/nextgis/MultiQML/issues). Also if you have a question about the script or plugin usage, you can [contact us](http://nextgis.ru/contact/) directly.

### <a id="Links"></a>Links

- [Installing QGIS plugins (RU)](/qa/qgis-install-plugin/)
- [QGIS documentation (RU)](/docs/qgis/)
