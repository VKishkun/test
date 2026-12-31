---
title: 'Searching in catalogs with QGIS and CSWClient'
ann: 'Working with metadata catalogs in QGIS.'
created: 2010-10-14
authors:
  - name: 'Александр Бруй'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=5325'
forumThread: 6854
---

CSW (Catalogue Service for Web) is an OGC (Open Geospatial Consortium) specification, that defines common interfaces to discover, browse, and query metadata about data, services, and other potential resources.

CSWClient plugin for QGIS provides userfriendly interface for this services.

We want to thanks Linfiniti Consulting for sponsoring development.

<table bgcolor="Lightblue">
<tbody><tr>
<td>Made by
</td>
<td><a href="http://nextgis.ru" rel="nofollow"><img alt="Nextgis.png" src="/images/wiki/_shared/Nextgis.png" decoding="async" width="100" height="33"></a>
</td>
<td>Opensource GIS development and projects
</td></tr></tbody></table>

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Installation notes](#Installation_notes)
- [2 How does it work](#How_does_it_work)
- [3 Contacts](#Contacts)
- [4 Links](#Links)

### <a id="Installation_notes"></a>Installation notes

Plugin is available in [official repository](http://plugins.qgis.org/plugins/plugins.xml).

CSWClient is designed for QGIS version 1.5.0 and higher. There are no dependencies, all necessary files are included in package.

You can obtain sources from our Github:

```
git clone git@github.com:nextgis/CSWClient.git
```

### <a id="How_does_it_work"></a>How does it work

After plugin installation and startup by clicking button

[![Cswclient-01.png](/images/wiki/_shared/Cswclient-01.png)](/images/wiki/_shared/Cswclient-01.png)

main window with two tabs will appear

[![Cswclient-02.png](/images/wiki/_shared/Cswclient-02.png)](/images/wiki/_shared/Cswclient-02.png)

[![Cswclient-03.png](/images/wiki/_shared/Cswclient-03.png)](/images/wiki/_shared/Cswclient-03.png)

The "Servers" tab is used for managing the list of available servers. Plugin shipped with small list of servers, you can add them by pressing "Add default servers" button. Also you can add new server, edit or delete existing with "New", "Edit" and "Delete" buttons respectively.

Besides this it is possible to save server list in file with "Save" button and load them from file with "Load" button. Before saving or loading you can select only necessary servers. This is useful when you need to share settings between several computers.

"Server info" will display available information about server in the text area. Button «Metadata» has same purpose, but displayed information in separate window as XML document.

In the "Search" tab you can set up search parameters and view results.

First of all it is necessary to enter search keyword (or comma separated list of keywords) and boundaries to search within. By defaults used canvas bounding box, if necessary you can enter values in fields. "From map canvas" and "Set global" buttons allow to set up canvas bbox and global bbox in one click.

Results are displayed in list. It is possible to sort them by clicking on column title. When record is selected "Abstract" field is filled, and if available displayed URL. Also "Metadata" button becomes active. Pressing on this button will display record metadata. When "Show XML" is clicked appears a window with server response in XML format.

You can navigate through search results with "First", "Last", "Next" and "Prev" buttons.

If record has type "downloadableData" and there is a link in their metadata, button "Open URL" will be enabled. Pressing this button will cause opening link in the default browser.

If record has type "liveData" and there is a link in their metadata, "Add to WMS list" button will be enabled. When this button is pressed plugin tried to verify is this is a valid WMS server or not. On success you will be asked for name for this server and it will be added to the QGIS WMS servers list. Later you can connect for this server as usual.

Note. Now very simple test used for check WMS URL's validity. So in some cases this test will return wrong results and server will not be added to the QGIS WMS list. In this case you can copy URL and add it manually.

### <a id="Contacts"></a>Contacts

If you want report a bug or want make suggestion — use [bugtracker](http://hub.qgis.org/projects/cswclient). Also if you have a question about plugin usage, you can [contact us](http://www.nextgis.ru/contact/) directly.

<table>
<tbody><tr>
<td><a href="http://nextgis.ru" rel="nofollow"><img alt="Nextgis.png" src="/images/wiki/_shared/Nextgis.png" decoding="async" width="100" height="33"></a>
</td>
<td>Open source geospatial solutions
</td></tr></tbody></table>

### <a id="Links"></a>Links

- [OGC Catalogue Service specification](http://www.opengeospatial.org/standards/cat)
- [Установка модулей расширения в QGIS](/qa/qgis-install-plugin/)
- [Документация по QGIS](/docs/qgis/)
