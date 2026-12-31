---
title: 'Синхронизация Google Maps и OpenStreetMaps'
ann: 'proof-of-concept'
related:
  - title: 'Способы отображения данных с помощью OpenLayers'
    href: '/qa/ol-load/'
---

**Архивный пример.** Две интерактивные карты отключены. Ниже сохранены описание и код синхронизации через библиотеку Mapstraction.

Этот пример показывает возможность синхронизации визуализации данных из двух различных источников. Одна из целей данного инструмента - проверка полноты OpenStreetMaps и лучшее планирование работ по его обновлению - добавлениям. Дополнительных инструментов (шкалы масштаба и т.д.) пока нет, будет добавляться по необходимости/заявкам. Для работы с примером надо использовать панорамирование, зумирование карты Google Maps (слева), карта OpenStreetMap должна соотвествующим образом панорамироваться, масштабироваться автоматически.

Работоспособность проверена в браузере Mozilla Firefox 2.0.14. Детали по реализации в отдельной статье.

## Код синхронизации

```js
var gmapstraction = new Mapstraction('gmap','google');

var osmapstraction = new Mapstraction('osmap','openstreetmap');
var myPoint = new LatLonPoint(55.756486,37.617188);
gmapstraction.setCenterAndZoom(myPoint, 12);
osmapstraction.setCenterAndZoom(myPoint,12);

// synchronise center of gmap and mmap with ymap
var ycsync = function() {
  var center = gmapstraction.getCenter();
  osmapstraction.setCenter(center);
  center = undefined;
};
// synchronise zoom of gmap and mmap with ymap
var yzsync = function() {
  var zoom = gmapstraction.getZoom();
  osmapstraction.setZoom(zoom);
  zoom = undefined;
};

var gmap = gmapstraction.getMap();
gmap.addControl(new GSmallZoomControl());
GEvent.addListener(gmap, "dragend", ycsync);
GEvent.addListener(gmap, "moveend", ycsync);
GEvent.addListener(gmap, "endAutoPan", ycsync);
GEvent.addListener(gmap, "zoomend", yzsync);
```
