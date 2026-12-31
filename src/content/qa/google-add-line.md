---
title: 'Размещение Google Maps на своей интернет странице - пример'
related:
  - title: 'Google Maps и загрузка данных из точечного XML файла'
    href: '/qa/google-add-line0/'
---

Функция `load` читала координаты маркеров из файла `/other/data.xml`, добавляла их на карту и соединяла точки линией в порядке записи в файле. Центр карты и масштаб задавались вручную.

В архивной версии сохранён код для старого API Google Maps. Интерактивная карта отключена.

```js
function load() {
  if (GBrowserIsCompatible()) {
    var map = new GMap2(document.getElementById("maptest"));
    map.addControl(new GSmallMapControl());
    map.addControl(new GMapTypeControl());

    GDownloadUrl("/other/data.xml", function(data) {
      var xml = GXml.parse(data);
      var markers = xml.documentElement.getElementsByTagName("marker");
      var points = [];
      for (var i = 0; i < markers.length; i++) {
        var point = new GLatLng(parseFloat(markers[i].getAttribute("lat")),
                                parseFloat(markers[i].getAttribute("lng")));
        map.addOverlay(new GMarker(point));
        points.push(point);
      }
      map.addOverlay(new GPolyline(points));
    });
    map.setCenter(new GLatLng(37.4419, -122.1419), 13);
  }
}
```
