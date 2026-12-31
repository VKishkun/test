---
title: 'Line simplification with DPSimplify for QGIS'
ann: 'Reducing the number of points in a curve/polyline.'
created: 2010-03-27
authors:
  - name: 'Александр Бруй'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=5325'
forumThread: 4974
---

Tool for line simplification/generalization with [Douglas–Peucker algorithm](http://en.wikipedia.org/wiki/Ramer-Douglas-Peucker_algorithm) and customizable simplify tolerance.

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Installation notes](#Installation_notes)
- [2 How does it work](#How_does_it_work)
- [3 Contacts](#Contacts)
- [4 Links](#Links)

### <a id="Installation_notes"></a>Installation notes

Plugin is available via [official repository](http://plugins.qgis.org/plugins/plugins.xml).

DPSimplify is designed for QGIS version 1.0.0 and higher. There are no dependencies, all necessary files are included in package.

You can obtain sources from our SVN:

```
svn co http://svn.gis-lab.info/dpsimplify dpsimplify
```

### <a id="How_does_it_work"></a>How does it work

After plugin installation and startup by clicking button

[![Dpsimplify.png](/images/wiki/_shared/Dpsimplify.png)](/images/wiki/_shared/Dpsimplify.png)

main window will appear:

[![Dpsimplify-02.png](/images/wiki/_shared/Dpsimplify-02.png)](/images/wiki/_shared/Dpsimplify-02.png)

Input layer with features to simplify can be selected from combobox (only polyline layers supported). It is possible to simplify only selected features or whole layer. If checkbox "Save to new file" is checked — new shapefile with simplification results will be created, otherwise existing layer will be changed. It is possible to undo layer modification, but note that this will revert all changes. Simplify tolerance must be in map units (meters or degrees).

When process finished a window with information about number of points in source layer before and after simplification will appear. If the results do not suit you can undo changes without closing plugin, set another tolerance value and run simplification again.

Here is example of DPSimplify usage (green line with red vertex — input layer, blue line — result, tolerance is 500 m)

[![Dpsimplify-03.gif](/images/wiki/_shared/Dpsimplify-03.gif)](/images/wiki/_shared/Dpsimplify-03.gif)

### <a id="Contacts"></a>Contacts

If you want report a bug or want make suggestion — use [bugtracker](http://hub.qgis.org/projects/dpsimplify).

### <a id="Links"></a>Links

- [Установка модулей расширения в QGIS](/qa/qgis-install-plugin/)
- [Документация по QGIS](/docs/qgis/)
