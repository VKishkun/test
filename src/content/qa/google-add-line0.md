---
title: 'Google Maps и загрузка данных из точечного XML файла'
ann: 'Пример с загрузкой данных из XML файла, с автоматическим центрированием и зумированием, добавлением всех точек и соединения их в линию'
---

<a id="map"></a>

В архивной версии сохранён исходный пример для Google Maps. Функция загружала координаты из XML, подбирала охват и соединяла точки линией. Интерактивная карта отключена.

```js
function load() {
      if (GBrowserIsCompatible()) {
        var map = new GMap2(document.getElementById("map"));
        map.addControl(new GLargeMapControl());
        map.addControl(new GMapTypeControl());

		var icon = new GIcon();
		icon.image = "http://labs.google.com/ridefinder/images/mm_20_red.png";
		icon.shadow = "http://labs.google.com/ridefinder/images/mm_20_shadow.png";
		icon.iconSize = new GSize(12, 20);
		icon.shadowSize = new GSize(22, 20);
		icon.iconAnchor = new GPoint(6, 20);
		icon.infoWindowAnchor = new GPoint(5, 1);

        GDownloadUrl("/other/data1.xml", function(data) {
		  var xml = GXml.parse(data);
          var markers = xml.documentElement.getElementsByTagName("marker");
		  var numpoints = markers.length - 1;
          var points = [];
		  for (var i = 0; i < markers.length; i++) {
            var point = new GLatLng(parseFloat(markers[i].getAttribute("lat")),
                                    parseFloat(markers[i].getAttribute("lng")));
			points.push(point);
          }
		  var points2 = points.slice();
		  points2.sort(function(p1, p2) {
          return p1.lng() - p2.lng();
		  });
		  var west = points2[0].x;
		  var east = points2[numpoints].x;
		  points2.sort(function(p1, p2) {
          return p1.lat() - p2.lat();
		  });
		  var north = points2[numpoints].y;
		  var south = points2[0].y;
		  var sw = new GLatLng(south,west);
		  var ne = new GLatLng(north,east);
		  var bounds = new GLatLngBounds(sw, ne);
		  var centerpoint = new GLatLng((north + south)/2, (east + west)/2);
		  var zoomlevel = map.getBoundsZoomLevel(bounds);
		  map.setCenter(centerpoint, zoomlevel, G_SATELLITE_MAP);
		  for (var i = 0; i < (numpoints + 1); i++) {
            map.addOverlay(new GMarker(points[i], icon));
		  }
		  map.addOverlay(new GPolyline(points));
        });
      }
    }
```
