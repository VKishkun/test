---
title: 'Open location from Arcview GIS in Google Maps/Earth'
ann: 'How you can quickly open a point from Arcview GIS in Google Maps or Google Earth.'
created: 2007-04-15
authors:
  - name: 'Maxim Dubinin'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2'
forumThread: 1471
---

This is a description of a tool that allows to open Google Maps or run Google Earth focused on the point which is selected in Arcview GIS. To start working with it, you need to download an extension ([version 1](/programs/avenue/open-in-google-maps-earth.zip), [version 2](/programs/avenue/open-in-google-maps-earth-v2.7z), [version 3](/programs/avenue/open-in-google-maps-earth-v3.7z) - increased number of digits) and turn in on in ArcView (File\\Extensions...).

[![description](/images/wiki/_shared/Open-in-google-01.gif)](/images/wiki/_shared/Open-in-google-01.gif "description")

Two instruments will appear on the toolbar, which allow to click at a point and open a window centered on it in Google Maps (GM) or Google Earth (GE).

[![description](/images/wiki/_shared/Open-in-google-04.gif)](/images/wiki/_shared/Open-in-google-04.gif "description")

The tool works both with projected and unprojected view.

As the images in Google database are quite different (Landsat, Quickbird, aerial), the user can manualy select level of detail (LOD), or simply scale at which he would like to see an image. However, if very detailed scale is chose it is possible that there are no imagery for this level and Google Maps will show an error. Zoom out then.

[![description](/images/wiki/_shared/Open-in-google-02.gif)](/images/wiki/_shared/Open-in-google-02.gif "description")

[![description](/images/wiki/_shared/Open-in-google-03.gif)](/images/wiki/_shared/Open-in-google-03.gif "description")

If you work with GE, the zooming in happens automatically, so there is no need to select LOD. The tool fails with some versions of Google Earth/ If this happens, try going to googleearth.exe (Properties\\Compatibility\\Run this program in compatibility mode) and under parameters select Windows NT ([more](/qa/hotlink-anytype/)). If this didn't help as well, try opening Google Earth or browser before starting to use this tool.

## <a id="See_also"></a>See also

- [Opening location in Google Maps/Earth from QGIS](/qa/qgis2google/)
