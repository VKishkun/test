---
title: 'Описание проекций используемых GIS-Lab'
ann: 'Настройки и описание проекций используемых для некоторых данных распространяемых через GIS-Lab.'
created: 2003-12-09
authors:
  - name: 'Максим Дубинин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2'
---

Для использования как строки Proj или Mapinfo, используйте соответствующую строку описания.

<table width="95%" border="0" align="center">
<tbody><tr>
<th>Проекция</th>
<th>Пример</th>
</tr>
<tr>
<td><p><strong>Albers-Europe</strong><br>
Projection: Albers Equal-Area Conic<br>
Units: Meters<br>
Spheroid: Krasovsky<br>
Central meridian: 45<br>
Standart Parallel 1: 52<br>
Standart Parallel 2: 64<br>
Reference Latitude: 0<br>
False Easting: 8500000<br>
False Northing: 0</p>
<p>PROJ.4: +proj=aea +lat_1=52 +lat_2=64 +lat_0=0 +lon_0=45 +x_0=8500000 +y_0=0 +ellps=krass  +units=m +towgs84=28,-130,-95,0,0,0,0 +no_defs</p>
<p>MapInfo: "Albers-Europe",  9, 1001, 7,  45, 0, 64, 52,  8500000, 0</p></td>
<td> </td>
</tr>
<tr>
<td colspan="2" class="tr1"><p>Проекция используется для отображения Европейской части России.</p></td>
</tr>
<tr>
<td><p><strong>Albers-Siberia</strong><br>
Projection: Albers Equal-Area Conic<br>
Units: Meters<br>
Spheroid: Krasovsky<br>
Central meridian: 105<br>
Standart Parallel 1: 52<br>
Standart Parallel 2: 64<br>
Reference Latitude: 0<br>
False Easting: 18500000<br>
False Northing: 0</p>
<p>PROJ.4: +proj=aea +lat_1=52 +lat_2=64 +lat_0=0 +lon_0=105 +x_0=18500000 +y_0=0 +ellps=krass  +units=m +towgs84=28,-130,-95,0,0,0,0 +no_defs</p>
<p>MapInfo: "Albers-Siberia", 9, 1001, 7, 105, 0, 64, 52, 18500000, 0</p></td>
<td><div style="text-align: center"><img src="/images/oopt_v14-s.jpg" width="200" height="141"></div></td>
</tr>
<tr>
<td colspan="2" class="tr1"><p>Проекция используется для отображения Сибирской части России и для  отображения  России целиком.</p></td>
</tr>
<tr>
<td><p><strong>Albers-FarEast</strong><br>
Projection: Albers Equal-Area Conic<br>
Units: Meters<br>
Spheroid: Krasovsky<br>
Central meridian: 135<br>
Standart Parallel 1: 52<br>
Standart Parallel 2: 64<br>
Reference Latitude: 0<br>
False Easting: 23500000<br>
False Northing: 0</p>
<p>PROJ.4: +proj=aea +lat_1=52 +lat_2=64 +lat_0=0 +lon_0=135 +x_0=23500000 +y_0=0 +ellps=krass  +units=m +towgs84=28,-130,-95,0,0,0,0 +no_defs</p>
<p>MapInfo: "Albers-FarEast", 9, 1001, 7, 135, 0, 64, 52, 23500000, 0</p></td>
<td><img src="/images/gis-lab-projections-fareast.gif" width="290" height="422"></td>
</tr>
<tr>
<td colspan="2" class="tr1"><p>Проекция используется для отображения Дальневосточной части России.</p></td>
</tr>
</tbody></table>
