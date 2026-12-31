---
title: 'VMap0 data in ESRI shape format'
ann: 'Downloadable VMap0 data. Description and field notations can be found in linked articles.'
created: 2006-04-23
authors:
  - name: 'Максим Дубинин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2'
forumThread: 1011
related:
  - title: 'Vmap0 - data description (rus)'
    href: '/qa/vmap0-about/'
  - title: 'Vmap0 - fields description'
    href: '/qa/vmap0-code/'
  - title: 'Vector Product Format (VPF) Overview'
    href: 'http://www.nga.mil/portal/site/nga01/index.jsp?epi-content=GENERIC&itemID=a2986591e1b3af00VgnVCMServer23727a95RCRD&beanID=1629630080&viewID=Article'
  - title: 'Get VMap1 data (rus)'
    href: '/qa/vmap1/'
---

VMap0 data are relatively new vector dataset which represents a next version of widely used Digital Chart of the World (DCW) dataset ([more about VMap0 - rus](/qa/vmap0-about/)).

Global VMap0 dataset is distributed in original VPF format and available through [National Geospatial-Intelligence Agency](http://geoengine.nga.mil) website. This page allows to download exact replica of VMap0 in ESRI shape format. The dataset is in public domain with the exception of Boundaries Coverage and the Reference Library layers that are copyrighted by ESRI (allowed use limitations are unknown, so the layers are still published here as in source VPFs).

Data are packed with free [7z compressor](http://7-zip.org).

All the data are in Latitude/Longitude, WGS84 coordinate system.

You can also get PRJ files [here](/data/vmap0/prj.7z).

**Global data**

Global data are separated into 4 parts and available to download from this website in ESRI Shapefile format (see figure, zones boundaries, [shapefile](/data/vmap0/vmap0-continental-tiling.7z)):

- [Eur Zone, 104 Mb](/data/vmap0/eur.7z)
- [Noa Zone, 110 Mb](/data/vmap0/noa.7z)
- [Soa Zone, 90 Mb](/data/vmap0/soa.7z)
- [Sas Zone, 115 Mb](/data/vmap0/sas.7z)

Data in SQL format ready for uploading into PostGIS/PostgreSQL

- [Eur Zone, 130 Mb](/data/vmap0/eur-sql.7z)

Data is converted using the following routine :

```
for f in *shp
do
  #remove extension and substitute "-" for "_"
  name=$(basename $f .shp| tr "-" "_")
  #convert file $f from shp to sql commands
  shp2pgsql -d -I -s 4326 $f $name > ./sql/$name".sql"
done
```

![Границы зон Vmap0](/images/vmap0-02.gif)

**Data for the territory of Russia**

Data for the territory of Russia in ESRI Shapefile format is available here.

Data are imported from VPF, clipped with Russia's boundart from the same dataset and merged together from the Eur, Noa and Sas parts, each layer has accompanying legend as an avl-file.

[**Download database for the whole country, 113 Mb**](/data/vmap0/vmap0.7z)

Download by subject (each archive can contain several layers):

### Boundaries

[Boundaries](/data/vmap0/bounds.7z) (2Mb)\
[Boundaries, delimiters removed and with attributes added](/data/vmap0/bounds-correct.7z)  (2Mb)\
[Countries boundaries only](/data/vmap0/world-bounds.7z) (8Mb)\
[Countries boundaries divided by zones](/data/vmap0/political-boundaries.7z) (8Mb)

### Other

[Auxillary layers (data quality, grids etc.)](/data/vmap0/data-quality.7z) (2Mb)\
[Elevation](/data/vmap0/elevation.7z) (37Mb)\
[Hydro - points](/data/vmap0/hydro-points.7z) (\<1Mb)\
[Hydro - lines](/data/vmap0/hydro-lines.7z) (9Mb)\
[Hydro - areas](/data/vmap0/hydro-area.7z) (6Mb)\
[Industry](/data/vmap0/industry.7z) (\<1Mb)\
[Physical geography](/data/vmap0/physical.7z) (\<1Mb)\
[Populated places](/data/vmap0/population.7z) (\<1Mb)\
![new](/images/new.gif)Populated place with Russian names and additional attributes ([details in Russian](/qa/vmap0-settl-rus/) )\
[Transport](/data/vmap0/transport.7z) (4Mb)\
[Infrustructure](/data/vmap0/utility.7z) (1Mb)\
[Vegetation](/data/vmap0/vegetation.7z) (16Mb)

Example build from VMap0 dataset (click on the figure to see bigger one with the legend).

[<img src="/images/vmap0-01.gif" width="579" height="496" border="0">](/images/vmap0-01b.jpg)
