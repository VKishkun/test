---
duplicateOf: '/qa/l7pathrowmap-eng/'
title: 'WRS-2/WRS-1 coverage for Landsat - path/row maps'
ann: 'Reference scheme description and download.'
created: 2002-07-28
authors:
  - name: 'Максим Дубинин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2'
forumThread: 4088
related:
  - title: 'Map of actual Landsat coverage (USGS)'
    href: '/qa/landsat-glovis-catalog-eng/'
  - title: 'Map of actual ASTER coverage (in Russian)'
    href: '/qa/aster-l1a-catalog/'
---

There is a typical task to find out what Landsat images are needed for the particular area. To narrow the search options and hurry it up this Landsat path/row map can be used. Original database was cleaned from redundant fields, if you'd like to get original untouched database, contact me. Some description to fields: **dayclass** = day in the orbit cycle (1-16)\
**sequence** = "chronological" number assigned to each path/row (starting with the 1st p/r acquired on day 1 of the orbit cycle)\
**mode** = D for descending node (day scene) or A for ascending node (night\
scene)\
**path** = path (column)\
**row** = row\
**wr** = combined path-row (numeric) usable for link to other catalogs with path\\row information

![](/images/l7pathrow.gif)

Take into account that outlines of Landsats on this map are not represent exact position and area covered by specific Landsat scene. The next examlpe shows how different usually is the actual coverage and calculated footprint from the shapefile.

![](/images/l7pathrow02.jpg)

**Full map**:

| Whole world (WRS-1) | Whole world (WRS-2) |
| --- | --- |
| [1.2 Mb](/data/wrs/wrs1.7z) | [9.1 Mb](/data/wrs/l7pathrow.7z) |

**By region:**

| North America | South America | Eurasia | Australia | Africa | Antarctica |
| --- | --- | --- | --- | --- | --- |
| [2.1 Mb](/data/wrs/wrs2-nam.7z) | [1.2 Mb](/data/wrs/wrs2-sam.7z) | [2.3 Mb](/data/wrs/wrs2-eurasia.7z) | [0.6 Mb](/data/wrs/wrs2-aus.7z) | [1.4 Mb](/data/wrs/wrs2-afr.7z) | [1.7 Mb](/data/wrs/wrs2-ant.7z) |
