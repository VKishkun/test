---
title: 'OpenLayers. Совмещение двух слоёв WMS'
related:
  - title: 'OpenLayers: начало работы'
    href: '/qa/openlayers-begin/'
---

В архивной версии вместо интерактивной карты приведён код примера. В исходной странице библиотека OpenLayers загружалась отдельно, а для карты использовался элемент с идентификатором `map`.

```js
var map = new OpenLayers.Map('map');
var wms = new OpenLayers.Layer.WMS( "OpenLayers WMS", "http://labs.metacarta.com/wms/vmap0", {
  layers: 'basic'} );
var twms = new OpenLayers.Layer.WMS( "GIS-Lab Test WMS", "http://gis-lab.info/cgi-bin/wmsworld?", {
  transparent: 'true',
  layers: 'world',
  format: 'png'}
);
map.addLayers([twms,wms]);
map.zoomToMaxExtent();
```
