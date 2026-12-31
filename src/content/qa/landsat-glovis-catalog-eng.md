---
title: 'Map of actual Landsat coverage (USGS)'
forumThread: 2681
related:
  - title: 'WRS-2/WRS-1 coverage for Landsat - path/row maps'
    href: '/qa/l7pathrowmape/'
  - title: 'Map of actual ASTER coverage (in Russian)'
    href: '/qa/aster-l1a-catalog/'
---

For those who are using or planning to use Landsat data in their everyday work it is important to know, what imagery exists for the territory of their interest. When the territory is quite small and doesn't exceed 2-3 images then it is convenient to use browsing software like USGS [GloVis](http://glovis.usgs.gov). However, for huge territories, listing through hundreds of images can be very ineffective.

For facilitating of image selection and ordering it is convenient to use actual Landsat map, which shows all the Landsats from GloVis (read USGS) archives. Using attributive data, like cloudiness, acquisition time or image quality, it is easy to make preliminary assumptions on availability of the data. These maps are available as GIS data, so it is really easy to integrate them with any other spatial data using Arcview or ArcGIS.

Index maps for data from following data is available:

- [TM](/projects/ss/sensor/tm/) (Landsat 4,5)
- [ETM+](/projects/ss/sensor/etmplus/) (Landsat 7 data before 2003)
- [ETM+](/projects/ss/sensor/etmplus/)-SLCOFF (Landsat 7 data after 2003)

Data source - GloVis catalog, with represents USGS Landsat archives, largest in the world. Note, that large portion of data from Landsat 4,5 satellites (TM sensor), was not received and stored in USGS thus is missing from GloVis and our coverages, this data should searched through IGS ([International Ground Stations](http://landsat.usgs.gov/project_facts/ground_assets/igs_network/) ), in the presented maps there is no data about IGS scenes.

Last update of the catalog in **January 2009**, it is important to know, that after this time, new data will appear in USGS archives, especially TM and ETM+-SLCOFF, which still on the orbit.

![Фрагмент каталога данных Landsat](/images/landsat-glovis-catalog-01.gif)

**Get data**

Following data is available in Arcview shape-file format.

| Sensor | Global (file size, number of scenes) | former USSR (file size, number of scenes) |
| --- | --- | --- |
| ETM+ | [36 Mb, 327173](/data/landsat/gis-lab-etm-glovis.rar) | [4 Mb, 45867](/data/landsat/gis-lab-etm-glovis-ussr.rar) |
| ETM+-SLCOFF | [33 Mb, 536631](/data/landsat/gis-lab-etm-slcoff-glovis.7z) | [4 Mb, 68490](/data/landsat/gis-lab-etm-slcoff-glovis-ussr.7z) |
| TM | [67 Mb, 774844](/data/landsat/gis-lab-tm-glovis.7z) | [5 Mb, 78806](/data/landsat/gis-lab-tm-glovis-ussr.7z) |

**180 meridian**

Scenes which are crossing International date line are cut in 2 parts with the same attributes.

**Relation of image frame to a real Landsat scene**

Polygon which represents the scene in the catalog fits it quite well (red line - image frame), while not perfect, real Landsat image is usually several percents bigger. Following image illustrates this fact.

![Полигон сцены Landsat](/images/landsat-glovis-catalog-02.gif)

**Attributes**

Attributive information is slightly different for different sensors. All information found in GloVis metadata is ingested in the coverage attribute table.

- Lines - number or lines
- Samples - number of columns
- Path - path index (WRS-2)
- Row - path index (WRS-2)
- Scenecc - cloud cover
- Sclat, Sclong - position of image center
- Ullat, Ullong, Urlat, Urlong, Lrlat, Lrlong, Lllat, Lllong - corner coordinates
- Sunazi - sun azimuth
- Sunelev - sun elevation
- Scenecentre - time of image center
- Localbrows - browse image name in GloVis archive
- Flightpath - ascending/descending path
- Daynight - day/night
- Browseavai - availability of browse image (yes/no)
- Acqdate - acquisition date
- Fullpartia - full or partial scene
- Recstation - receiving station
- Scenestart - scene start time
- Scenestop - scene end time
- Imageqlty1 - image quality 1
- Imageqlty2 - image quality 2
- B1gain, B2gain, B3gain, B4gain, B5gain, B6hgain, B6lgain, B7gain, B8gain, B1gainchg, B2gainchg, B2gainchg, B3gainchg, B4gainchg, B5gainchg, B6hgainchg, B6lgainchg, B7gainchg, B8gainchg - gain and gain changes parameters per band, number and name of the fields differs for different sensors
- Filename - name of metadata file
