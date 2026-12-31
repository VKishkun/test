---
title: 'Displacement of points with same coordinates, ShiftPoints/OGR'
ann: 'Tools for perform displamecement of points with same coordinates.'
created: 2011-12-11
authors:
  - name: 'Александр Бруй'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=5325'
forumThread: 9343
---

One of the problems we encountered while working on the "[Elections map](http://www.forbes.ru/sobytiya/vlast/77338-izbiratelnaya-geografiya-moskvy)": several points — Election Commissions — may have the same address and as result the same coordinates. So these points become overlapped and only information for upper point is available.

The obvious solution of this issue — move overlapped points at small distance, that they all become visible. Moving all points by hands is not an option if you have many and it is difficult to keep the same distance between points.

"Point displacement" renderer in QGIS only works in render-time and doesn't update features itself.

After all we developed a small script to solve this problem, and later also QGIS plugin based on it.

<table bgcolor="Lightblue">
<tbody><tr>
<td>Made by
</td>
<td><a href="http://nextgis.ru" rel="nofollow"><img alt="Nextgis.png" src="/images/wiki/_shared/Nextgis.png" decoding="async" width="100" height="33"></a>
</td>
<td>Opensource GIS development and projects
</td></tr></tbody></table>

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Script for Python/OGR](#Script_for_Python/OGR)
  - [1.1 Preparation](#Preparation)
  - [1.2 Usage](#Usage)
- [2 QGIS plugin](#QGIS_plugin)
  - [2.1 Installation notes](#Installation_notes)
  - [2.2 How does it work](#How_does_it_work)
- [3 Contacts](#Contacts)
- [4 Links](#Links)

### <a id="Script_for_Python.2FOGR"></a><a id="Script_for_Python/OGR"></a>Script for Python/OGR

#### <a id="Preparation"></a>Preparation

To use this tool you need [our python script](/programs/python/point-displacement.7z), Python 2.5 or higher and GDAL library with Python bindings.

The simplest way to get all necessary components under OS Windows is to use OSGeo4W installer:

- [download](http://download.osgeo.org/osgeo4w/osgeo4w-setup.exe) OSGeo4W installer.
- run the installer
- select «Advanced install» and press «Next»
- select gdal and gdal-python packages (under Libs category), then press «Next»
- wait while requested packages and their dependencies are installed

If you run Linux, then install all necessary packages using your package manager. In Ubuntu/Debian you need to install python-gdal package.

Extract the [script](/programs/python/point-displacement.7z) from archieve and copy `displacement.py` into any directory in your PATH (for example, into `C:\Tools\GIS or ~/bin). To run the script under Windows, you need to open OSGeo4W shell and run the script from the shell.`

#### <a id="Usage"></a>Usage

There is no graphical interface for the script and it runs in console mode at the moment. It takes two arguments as input and output. Also there several options for tuning

```
displacement.py [OPTIONS] INPUT_FILE OUTPUT_FILE
```

- INPUT_FILE — input point shapefile
- OUTPUT_FILE — output file

Options:

- -d DISTANCE, --distance=DISTANCE — displacement distance. **IMPORTANT**! It is necessary to use for distance same units as input shapefile used. For example, if shapefile in decimal degrees than distance also should be in decimal degrees.
- -r, --rotate — flag option. If used then two overlapped points will be shifted in horizontal direscion, otherwise — in vertical direction. Default value is False, so points will be shifted points moved vertically.
- -l FILE, --log=FILE — file where ID's of overlapped points with field values will be written. Used together with option "-f"
- -f FIELD, --field=FIELD — name of the shapefile field, which value will be added to log file. Used only together with option "-l"

Script founds all points with same coordinates and then moves them in a circle with center in "original" position and using value of the "-d" option as radius. So script provides same result as "Point displacement" renderer in QGIS.

Here is result of the processing shapefile with this scrip (blue — original points, green — points after displacement, displacement distance ~10 m.).

[![Point-displacement-01.png](/images/wiki/_shared/Point-displacement-01.png)](/images/wiki/_shared/Point-displacement-01.png)

### <a id="QGIS_plugin"></a>QGIS plugin

#### <a id="Installation_notes"></a>Installation notes

Plugin is available via QGIS [official repository](http://plugins.qgis.org/plugins/plugins.xml). If you use QGIS 1.7.x, you should add it to the repositories list manually.

ShiftPoints is designed for QGIS 1.0.0 or higher and have no additional dependencies.

You can obtain sources with this command:

```
git clone https://github.com/alexbruy/shiftpoints.git
```

#### <a id="How_does_it_work"></a>How does it work

After plugin installation and startup by clicking

[![Shiftpoints.png](/images/wiki/_shared/Shiftpoints.png)](/images/wiki/_shared/Shiftpoints.png)

main window will appear:

[![Point-displacement-eng-03.png](/images/wiki/point-displacement-eng/Point-displacement-eng-03.png)](/images/wiki/point-displacement-eng/Point-displacement-eng-03.png)

Select input point layer with overlapped features from "Input vector layer" combobox. Set desired displacement distance using "Displacement distance" spinbox. **IMPORTANT**! displacement distance should be in same units as layer.

Enter output file name into "Output file" field. If checkbox "For two point case distribute horizontally (otherwise vertically)" is checked two overlapped points will be distributed horizontally, otherwise they will be distributed vertically. To load new shapefile as layer in project check "Add result to canvas".

Press "OK" button to start processing.

### <a id="Contacts"></a>Contacts

If you want report a bug or want make suggestion — use [bugtracker](http://hub.qgis.org/projects/shiftpoints). Also if you have a question about the script or plugin usage, you can [contact us](http://www.nextgis.ru/contact/) directly.

### <a id="Links"></a>Links

- [Работа с векторными данными при помощи OGR и Python](/qa/ogr-python/)
- [Установка модулей расширения в QGIS](/qa/qgis-install-plugin/)
- [Документация по QGIS](/docs/qgis/)
