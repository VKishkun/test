---
title: 'Creating simple reports using Reporter for QGIS'
ann: 'QGIS plugin for simple reports generation'
created: 2012-06-11
authors:
  - name: 'Александр Бруй'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=5325'
forumThread: 10944
---

Reporter is a QGIS plugin, that allows to generate simple reports for spatial features located within certain area of interest. To use this plugin you will need a project with vector layers and area of interest (another layer) — polygon feature used to generate reports.

Typical usage scenario for Reporter is to check if any valuable features are located in some area and to assess the area and number of these objects.

This plugin was developed by [NextGIS](http://nextgis.ru) for the UNDP/GEF project "Conservation and sustainable use of biological diversity in Russia’s Taymir Peninsula".

<table bgcolor="Lightblue">
<tbody><tr>
<td>Создано в
</td>
<td><a href="http://nextgis.ru" rel="nofollow"><img alt="Nextgis.png" src="/images/wiki/_shared/Nextgis.png" decoding="async" width="100" height="33"></a>
</td>
<td>Веб ГИС для вашей организации по доступной цене
</td></tr></tbody></table>

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Installation notes](#Installation_notes)
- [2 Creating area of interests](#Creating_area_of_interests)
  - [2.1 Load AOI from existing file](#Load_AOI_from_existing_file)
  - [2.2 Creating polygon by entering vertex coordinates](#Creating_polygon_by_entering_vertex_coordinates)
  - [2.3 Create polygon from point and bufer distance](#Create_polygon_from_point_and_bufer_distance)
  - [2.4 Digitizing AOI manually](#Digitizing_AOI_manually)
- [3 How does it work](#How_does_it_work)
  - [3.1 Running](#Running)
  - [3.2 Reports types](#Reports_types)
  - [3.3 Other settings](#Other_settings)
  - [3.4 Maps creation](#Maps_creation)
- [4 Contacts](#Contacts)
- [5 Links](#Links)

### <a id="Installation_notes"></a>Installation notes

Plugin is available via [official repository](http://plugins.qgis.org/plugins/plugins.xml).

Reporter is designed for QGIS version 1.8.0 and higher. There are no dependencies, all necessary files are included in package.

You can also obtain sources from our SVN:

```
svn co http://svn.gis-lab.info/reporter reporter
```

### <a id="Creating_area_of_interests"></a>Creating area of interests

Area of interest (AOI) is a polygonal feature used to generate report. There are several ways to create such feature.

#### <a id="Load_AOI_from_existing_file"></a>Load AOI from existing file

QGIS supports many different vector data formats such as ESRI Shapefiel, KML, DXF, MapInfo (mid/mif, tab), GML and others.

To add existing vector file to project press "Add Vector Layer" button

[!["Add Vector Layer" button](/images/wiki/_shared/Reporter-01.png)](/images/wiki/_shared/Reporter-01.png "\"Add Vector Layer\" button")

or select "Add Vector Layer" from "Layer" menu:

[!["Layer"menu](/images/wiki/reporter-eng/Reporter-02-eng.png)](/images/wiki/reporter-eng/Reporter-02-eng.png "\"Layer\"menu")

Dialog will appear:

[!["Add Vector Layer" dialog](/images/wiki/reporter-eng/Reporter-03-eng.png)](/images/wiki/reporter-eng/Reporter-03-eng.png "\"Add Vector Layer\" dialog")

Select "File" in "Source type" group, then press "Browse". Standard open file dialog will open, where you should select file. After pressing "Open" this file will be loaded in QGIS as a layer.

More detailed description can be found in Chapter 4 of QGIS User Guide, for example adding layers is described in sections 4.1.1 - 4.1.4.

#### <a id="Creating_polygon_by_entering_vertex_coordinates"></a>Creating polygon by entering vertex coordinates

Before creating new polygon by entering vertex coordinates it is necessary to open existing or create new layer. This process is described in section 4.5.5 of QGIS User Guide. Note: you need to open or create **polygonal** layer.

When layer is opened/created start editing by pressing "Toggle editing" button. Several buttons will become available, among them there will be button «Numerical Digitize» (if you don't have it, install a plugin with the same name).

[!["Numerical Digitize button](/images/wiki/_shared/Reporter-04.png)](/images/wiki/_shared/Reporter-04.png "\"Numerical Digitize button")

After pressing this button a dialog will appear:

[!["Numerical Digitize" dialog](/images/wiki/_shared/Reporter-05.png)](/images/wiki/_shared/Reporter-05.png "\"Numerical Digitize\" dialog")

Using this dialog you will add coordinates of polygon vertices in project CRS ("in the CRS of the Project"), of in layer CRS ("in the CRS of the Layer"). If coordinates are geographical, choose the second option. When all coordinates are added press "OK" button. New polygon will be added.

#### <a id="Create_polygon_from_point_and_bufer_distance"></a>Create polygon from point and bufer distance

As in the previous case, first open existing or create new **point** layer where buffer center will be added. Then start editing and create point in the center of future AOI using "Add Feature" tool. When point added stop editing.

Now go to "Vector → Geoprocessing Tools → Buffer(s)». A dialog will appear

[!["Buffer(s)" dialog](/images/wiki/reporter-eng/Reporter-06-eng.png)](/images/wiki/reporter-eng/Reporter-06-eng.png "\"Buffer(s)\" dialog")

Select point layer from "Input vector layer" dropdown. If needed activate "Use only selected features" checkbox. Enter buffer radius in layer units to "Buffer distance" field. Using field "Segments to approximate" you can control "smoothness" of the result.

Enter output filename in "Output shapefile" field and press "OK". In few seconds new layer will be created and added to the map.

#### <a id="Digitizing_AOI_manually"></a>Digitizing AOI manually

This can be done in existing or new layer.

Create new or open an existing layer and start editing. Digitize new polygons using tools "Add Feature", "Add part", "Delete part", "Split features" etc. When finished, save edits and stop editing.

Detailed description is available in section 4.5 of QGIS User Guide.

### <a id="How_does_it_work"></a>How does it work

#### <a id="Running"></a>Running

After plugin installation startup the plugin by clicking button:

[![Plugin button](/images/wiki/_shared/Reporter-07.png)](/images/wiki/_shared/Reporter-07.png "Plugin button")

main plugin window will appear:

[![Plugin window, "Layers" tab](/images/wiki/reporter-eng/Reporter-08-eng.png)](/images/wiki/reporter-eng/Reporter-08-eng.png "Plugin window, \"Layers\" tab") [![Pugin window, "Settings" tab](/images/wiki/reporter-eng/Reporter-09-eng.png)](/images/wiki/reporter-eng/Reporter-09-eng.png "Pugin window, \"Settings\" tab")

In the "Layers" tab all major controls are located. Combobox "Area of interest" is used to select polygon layer with AOI boundaries. **Important**! By default, if there are several features in AOI layer, the plugin will use the last feature. If you want to use another feature — select it with "Select single feature" tool.

[![Selection tool](/images/wiki/_shared/Reporter-10.png)](/images/wiki/_shared/Reporter-10.png "Selection tool")

If several features are selected — the last from selected feature will be used. Some methods to create areas of interest are described in section [Creating area of interests](#Creating_area_of_interests).

There is also project layers list. On first run this list is disabled, to activate it press "New" button. This will create a new profile (a set of layers settings).

From the list you can select layers that will be processed and results will be added to the report. **Important**! Only layers with «Unique values» style (new or old symbology) can be used. If layer with different style is selected, it will be ommited during processing.

#### <a id="Reports_types"></a>Reports types

When layer is selected an additional dialog will appear, where you can set some settings related to the type of the report needed:

[![Layer settings](/images/wiki/reporter-eng/Reporter-11-eng.png)](/images/wiki/reporter-eng/Reporter-11-eng.png "Layer settings")

This dialog allows to choose report types. Currently two reports types are available:

- Distribution of the AOI over areas occupied by features with some characteristics (i. e. partitioning by classes), as well as percentage of each class inside total area. Check "Create table with areas" to activate

[![Areas table example](/images/wiki/reporter-eng/Reporter-12-eng.png)](/images/wiki/reporter-eng/Reporter-12-eng.png "Areas table example")

- List of objects that fall into AOI (and their frequency) with loading labels from selected attribute field. Check "Extract layer objects" to activate:

[![Objects table example](/images/wiki/reporter-eng/Reporter-13-eng.png)](/images/wiki/reporter-eng/Reporter-13-eng.png "Objects table example")

#### <a id="Other_settings"></a>Other settings

Here you can select another field to label features in tables. By default classification field used to show the layer on the map is used. This can be useful if you want to have in table values from the field which is different from the classification field.

In the "Comment" field you can specify optional text which will be added to description from global settings. This text will be added before every report. This can be used for example to add links to the extended legend description.

After closing this dialog you can open it again be doubleclicking on the layer name in the list.

Layers setup and their settings can be saved for futher usage as an XML parameters file by pressing "Save" button. It is also possible to load existing profile.

In "Report" field you will need to specify path and name of the final report file. Report will be created in Microsoft Office 2003 XML format.

To start report generation press "OK" button, the progress will be displayed by layers processsed.

#### <a id="Maps_creation"></a>Maps creation

The plugin can also create simple maps with AOI and analyzed layer. These maps can be saved on disk or embedded in the report. If "Create thematic maps" checkbox is checked then for every layer simple map in PNG format will be generated. These maps are saved in the same folder with the report and have same names as source layer name.

If "Also embed maps in report" is checked, then thematic maps will be also added to the report itself after tables.

[<img alt="Thematic map example" src="/images/wiki/_shared/Reporter-14.png" decoding="async" width="700" height="495">](/images/wiki/_shared/Reporter-14.png "Thematic map example")

If "Load last configuration" if checked and profile was saved, then on next startup the plugin will load this configuration. It is useful if you need ofter generate same reports with same settings

Group "Area dimensionality" is used to control calculated areas dimensionality. Here you can specify coefficient used in calculations:

- 10^0 — square meters
- 10^4 — hectares
- 10^6 — square kilometers

In the last field you can specify text which will be added before each report.

### <a id="Contacts"></a>Contacts

If you want to report a bug or want to make a suggestion — use [bugtracker](http://hub.qgis.org/projects/reporter). If you have any other inquiry, you can [contact us](http://www.nextgis.ru/contact/) directly.

### <a id="Links"></a>Links

- [Установка модулей расширения в QGIS](/qa/qgis-install-plugin/)
- [Документация по QGIS](/docs/qgis/)
