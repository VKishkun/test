---
title: 'Google Maps. Случайные точки и ломаная'
related:
  - title: 'Загрузка точек из XML и построение линии'
    href: '/qa/google-add-line/'
---

Пример для старого API Google Maps размещал десять маркеров в видимой области карты. Затем он выбирал ещё пять случайных точек, сортировал их по долготе и соединял ломаной.

В архивной версии вместо интерактивной карты приведён код примера.

```js
function load() {
  if (GBrowserIsCompatible()) {

    var map = new GMap2(document.getElementById("map"));
    map.addControl(new GSmallMapControl());
    map.addControl(new GMapTypeControl());
    map.setCenter(new GLatLng(37.4419, -122.1419), 13);

    // Add 10 markers in random locations on the map
    var bounds = map.getBounds();
    var southWest = bounds.getSouthWest();
    var northEast = bounds.getNorthEast();
    var lngSpan = northEast.lng() - southWest.lng();
    var latSpan = northEast.lat() - southWest.lat();
    for (var i = 0; i < 10; i++) {
      var point = new GLatLng(southWest.lat() + latSpan * Math.random(),
                              southWest.lng() + lngSpan * Math.random());
      map.addOverlay(new GMarker(point));
    }

    // Add a polyline with five random points. Sort the points by
    // longitude so that the line does not intersect itself.
    var points = [];
    for (var i = 0; i < 5; i++) {
      points.push(new GLatLng(southWest.lat() + latSpan * Math.random(),
                              southWest.lng() + lngSpan * Math.random()));
    }
    points.sort(function(p1, p2) {
      return p1.lng() - p2.lng();
    });
    map.addOverlay(new GPolyline(points));
  }
}
```
