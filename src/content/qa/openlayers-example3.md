---
title: 'OpenLayers. Слои Countries и World Map'
related:
  - title: 'OpenLayers: начало работы'
    href: '/qa/openlayers-begin/'
  - title: 'OpenLayers. Совмещение двух слоёв WMS'
    href: '/qa/openlayers-example2/'
---

В исходной демонстрации два сервиса WMS отдавали слои `Countries 1` и `factbook`. Код добавлял оба слоя на одну карту и устанавливал максимальный охват.

В архивной версии карта отключена. Пример использовал библиотеку OpenLayers и контейнер с идентификатором `map`. Адреса сервисов оставлены в коде в исходном виде.

```js
var map = new OpenLayers.Map('map');
var wms = new OpenLayers.Layer.WMS("http://gis-lab.info/cgi-bin/wmstest", {layers: 'Countries 1'} );
var twms = new OpenLayers.Layer.WMS( "World Map",
"http://world.freemap.in/cgi-bin/mapserv?",
{ map: '/www/freemap.in/world/map/factbooktrans.map',
  transparent: 'true', layers: 'factbook',
  format: 'png'} );
map.addLayers([twms,wms]);
map.zoomToMaxExtent();
```
