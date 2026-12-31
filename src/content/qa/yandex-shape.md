---
title: 'Конвертация пользовательской карты из сервиса Яндекс.Мои Карты в shape-формат'
ann: 'Как получить и сконвертировать данные из яндекс.мои карты'
created: 2010-11-20
authors:
  - name: 'Максим Дубинин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2'
forumThread: 6775
related:
  - title: 'API Яндекс.Карт Руководство по языку YMapsML'
    href: 'http://api.yandex.ru/maps/ymapsml/doc/guide/yandex-maps-ymapsml-guide.pdf'
---

Проекты Яндекса используют для обмена географическими данными формат YMapsML. YMapsML представляет собой открытый XML-формат, прикладная схема GML. Для редактирования данных в формате YMapsML можно использовать любой текстовый редактор.

Допустим есть карта с точечными объектами созданная в сервисе Яндекс.Мои Карты. У нас есть ссылка на веб-страницу, но мы хотим получить использованные в ней точки оффлайн в виде shape-файла или в любом другом формате.

Пример карты: <http://maps.yandex.ru/-/CVf-ixq>

![yandex-shape](/images/yandex-shape-02.jpg)

## 1\. Определяем уникальный идентификатор карты

Для этого, нажимаем на "Ссылка на эту карту". В появившемся окне копируем первую ссылку:

```
http://maps.yandex.ru/?um=KHThAyccokjTKiOCfmQLkGcj0s1FGXk3&l=map
```

Из нее нам нужно значение параметра um, между um= и следующим &1, в нашем случае KHThAyccokjTKiOCfmQLkGcj0s1FGXk3.

![yandex-shape](/images/yandex-shape-01.jpg)

## 2\. Получаем исходные данные в формате GML

Для получения данных в формате GML для этого карты, используем сервис экспорта Яндекс ([источник](http://api.yandex.ru/maps/ymapsml/doc/guide/yandex-maps-ymapsml-guide.pdf), глава "Использование YMapsML), для этого формируем строку, состоящую из "http://maps.yandex.ru/export/usermaps/" к которой добавляем полученный идентификатор:

```
http://maps.yandex.ru/export/usermaps/KHThAyccokjTKiOCfmQLkGcj0s1FGXk3/
```

[Открываем](http://maps.yandex.ru/export/usermaps/KHThAyccokjTKiOCfmQLkGcj0s1FGXk3/) получившийся адрес в браузере и сохраняем результат в файл с расширением GML (File\\Save page as...).

## 3\. Конвертируем в ESRI Shape

Данные формате YMapsML могут быть обработаны программными средствами, работающими с GML третьей версии. Здесь мы используем инструмент ogr2ogr входящий в пакет GDAL/OGR, установить этот пакет можно с [помощью OSGeo4W](/qa/qgis-osgeo4w/).

```
ogr2ogr views.shp views.gml
```

Полученный shape-файл готов к использованию в ГИС.

Обратите внимание, что кодировка атрибутивных данных - UTF8, система координат WGS84.

Следует помнить про ограничения формата DBF, в котором хранится атрибутика shape-файлов. Названия полей - не более 10 символов, содержание - не более 255. Таким образом имя поля description будет обрезано до descriptio.
