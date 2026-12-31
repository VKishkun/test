---
title: 'Deleting and copying vector and raster themes both from Arcview TOC and physically'
ann: 'Small Arcview GIS extension which can help more easily operate themes in TOC'
created: 2002-12-08
authors:
  - name: 'Максим Дубинин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2'
forumThread: 1033
---

\*TOC - table of contents. Portion of the View window were all operations on themes are being carried out.

[This extension](/programs/avenue/copyfiles.zip) can be useful if you're working with large amounts of raster and vector themes loaded into TOC. Sometimes, you need not only to remove selected themes from TOC, but also to get rid of them physically on disk. This is a common task for remote sensing data selection process. Equally, this extension can be used also for physically copying selected themes and associated files into different folder.

![](/images/copy-delete-01.gif)

This extension is different from standard Arcview function Manage Data Sources, this extension is working with TOC directly, on practice this means, that, after selection of the theme in TOC, you **DON'T** have to locate this theme in the file list of Manage Data Sources dialog. So all you need is only select your theme or themes and choose operation (copy or delete).

This extension allows:

1\. Copy into different folder raster/vector files including Image Analysis themes, together with \*.avl, aux, rrd, sbn, sbx, tfw files ![](/images/copy-delete-02.gif).

2\. Remove from TOC and physically (from the hard drive) selected raster/vector themes, excluding Image Analysis themes![](/images/copy-delete-03.gif).
