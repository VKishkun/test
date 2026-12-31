---
title: 'SRTM data: details and import with Arcinfo Workstation'
ann: 'Some information about SRTM mission and data, its structure and import with Arcinfo Workstation'
created: 2004-01-23
authors:
  - name: 'Максим Дубинин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2'
forumThread: 809
related:
  - title: 'Process-srtm SRTM'
    href: '/qa/process-srtm/'
  - title: 'SRTM'
    href: '/docs/srtm-water.rar'
  - title: 'SRTM'
    href: 'http://www2.jpl.nasa.gov/srtm/'
---

- [SRTM](#mission)
- <a href="#maindata"> </a>
- <a href="#otherdata"> </a>
- [GRID](#mission)
- [Arcinfo Workstation](#import)

**<a id="mission"></a> SRTM**

**Shuttle radar topographic mission (SRTM)** - , (\>60), (\>54), , 11 2000 . SIR-C X-SAR, 12 ( ).

<img src="/images/srtm-01.jpg" width="540" height="275" alt="     SRTM">

<b> SRTM\
(Land 0-1-2-3-4, Water 0-1-2-3-4 - )</b>

(radar interferometry) , . .

<a id="maindata"></a>

: (unfinished, 1) (finished, 2). , , .

Version 2 - [ftp://e0srp01u.ecs.nasa.gov/srtm/version2/](ftp://e0srp01u.ecs.nasa.gov/srtm/version2/)\
Version 1 - [ftp://e0srp01u.ecs.nasa.gov/srtm/version1/](ftp://e0srp01u.ecs.nasa.gov/srtm/version1/)

Level-2 - 30 (1 ), , Level-1 90 (3 ) , , . ( 50.000 2) , .

, (raw data) Level-2 .

(Interferometric Terrain Height Data (ITHD)-2). , 3030, \<=20 .

11 , 3 12011201 (). .

16 ( ), , -32768, no data ( ). - - WGS84.

.

:\
**n45e136** /45 . .., 136 ..

<a id="otherdata"></a>

(SRTM Water Body Data), 3-D Shapefile (- - ).

, , National Geospatial-Intelligence Agency , SRTM (DTED® 2). , , , . ... . ... 0. Lake elevations were set to a constant value. ... , . 30-. WGS 84. - 20 (90%), - 16 (90%). :

- \- BA040
- \- BH080
- \- BH140

**<a id="prepare"></a> GRID**

1. , , 1 (. ).  [grid1dg](/other/grid1dg.rar), 1 , , **Tilename**
2. HGT BIL
3. , BIL, HDR ( ). , . : **n45e136.bil** **n45e136.hdr**
4. HDR :
   ```
   BYTEORDER M

   LAYOUT BIL

   NROWS 1201

   NCOLS 1201

   NBANDS 1

   NBITS 16

   BANDROWBYTES 2402

   TOTALROWBYTES 2402

   BANDGAPBYTES 0

   NODATA -32768

   ULXMAP 136

   ULYMAP 46

   XDIM 0.000833333333333

   YDIM 0.000833333333333
   ```

**HDR** , **ULXMAP** **ULYMAP** ( X Y ). , , , , . , **ULYMAP** (. **HDR** , **ULYMAP**).

SRTM <a href="ftp://e0srp01u.ecs.nasa.gov/srtm/version1/Documentation/SRTM_Topo.txt" target="_blank"> </a> , Arcview , , **ULXMAP** **ULYMAP** ( X Y) .

```
For example, the coordinates of the lower-left corner of tile N40W118 are 40 degrees north latitude and 118 degrees west longitude. To be more exact, these coordinates refer to the geometric center of the lower left pixel
```

Arcinfo Workstation,  [Arcview Spatial Analyst](/qa/srtm-sa/), ArcGIS ..

4\. GRID. IMAGEGRID.\
:

```
arc> imagegrid n45e136 n45e136
```

5\. . CON GRID.\
:

```
arc> grid

grid> n45e136 = con(n45e136 >= 32768, n45e136
- 65536, n45e136)
```

, (graduated color) Arcview, =\> 32768 , . IMAGEGRID , ( nodata) .

6\. NODATA. SETNULL GRID.\
:

```
grid> n45e136z = setnull (n45e136c <=
-32768, n45e136)
```

, Arcinfo Workstation, ,  **[sml-](/programs/vb/process-srtm.zip)**, , .

\*  [dll](/other/ccrpbd.zip), ( Win98 - c:\\windows\\system, W2K - c:\\winnt\\system32)

**<a id="import"></a> Arcinfo Workstation**

, ( , ) **HGT**. **!process-srtm.sml**, **HGT** .

Arcinfo Workstation, Arcinfo:

1\. , HGT ( c:\\work\\srtm)

```
&workspace __
```

2\. , HGT

```
&run !process-srtm.sml
```

GRID, .
