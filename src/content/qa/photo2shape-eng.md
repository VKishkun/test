---
title: 'Create point shapefile from a set of geotagged photos with Photo2Shape for QGIS'
ann: 'Work with geotagged photos in QGIS.'
created: 2010-03-04
authors:
  - name: 'Александр Бруй'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=5325'
forumThread: 9792
---

Create shapefile from a set of photos with coordinates in EXIF tags.

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Installation notes](#Installation_notes)
  - [1.1 How does it work](#How_does_it_work)
- [2 Contacts](#Contacts)
- [3 Links](#Links)

### <a id="Installation_notes"></a>Installation notes

Plugin is available via [official repository](http://plugins.qgis.org/plugins/plugins.xml).

Photo2Shape is designed for QGIS version 1.0.0 and higher. There are no dependencies, all necessary files are included in package.

You can obtain sources from our SVN:

```
svn co http://svn.gis-lab.info/photo2shape photo2shape
```

#### <a id="How_does_it_work"></a>How does it work

After plugin installation and startup by clicking

[![Photo2shape-01.png](/images/wiki/_shared/Photo2shape-01.png)](/images/wiki/_shared/Photo2shape-01.png)

main window will appear

[![Photo2shape-02.png](/images/wiki/_shared/Photo2shape-02.png)](/images/wiki/_shared/Photo2shape-02.png)

Now specify all necessary information:

1. Enter path to the folder with photos
2. Enter output shapefile filename (also it is possible to change encoding of attributes)
3. To load new shapefile as layer in project check "Add result to canvas"

Shapefile creation will take some time (depends of number of photos). If there are photos without GPS tags they will be skipped and at end you will see list with skipped files and reason why it skipped.

In the attribute table following info will be recorded:

- full path to the file
- filename
- latitude
- longitude
- altitude

### <a id="Contacts"></a>Contacts

If you want report a bug or want make suggestion — use [bugtracker](http://hub.qgis.org/projects/photo2shape).

### <a id="Links"></a>Links

- [GeoTagging photos with FOSS](http://linfiniti.com/2010/01/geotagging-photos-with-foss/)
- [Установка модулей расширения в QGIS](/qa/qgis-install-plugin/)
- [Документация по QGIS](/docs/qgis/)
