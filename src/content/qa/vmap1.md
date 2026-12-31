---
title: 'VMap1 - получение данных'
ann: 'Ссылки для скачивания данных VMap1 и описание'
created: 2009-01-11
authors:
  - name: 'Максим Дубинин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2'
forumThread: 2750
---

Данные VMap1 – родственник набора векторных данных [VMap0](/qa/vmap0-about/). VMap1 создается по топографическим картам Joint Operation Graphics (JOG) масштаба 1:250'000, что по уровню детализации примерно соответствует топографическим картам Генерального Штаба масштаба 1:500'000.

Исходные данные VMap1 в формате VPF, на часть территории земного шара, можно свободно получить на сайте [National Geospatial-Intelligence Agency](http://geoengine.nga.mil). Остальные фрагменты данных на момент написания статьи свободно не распространяются.

Эта статья предоставляет доступ к скачиванию импортированных данных в формате shape.

## <a id="Схема_доступных_фрагментов"></a>Схема доступных фрагментов

Данные распространяются фрагментами, схема которых представлена на иллюстрации ниже ([скачать схему границ фрагментов](/data/vmap1/vmap1-avail-bounds.zip), в shape формате):

[![Границы зон Vmap0](/images/wiki/vmap1/Vmap1-01.gif)](/images/wiki/vmap1/Vmap1-01.gif "Границы зон Vmap0")

## <a id="О_данных"></a>О данных

Данные полностью импортированы из формата VPF, каждый слой имеет легенду в формате avl. Отдельно можно загрузить [набор файлов описаний систем координат](/data/vmap1/prj.7z) (prj) для слоев. Данные по России представляют собой копию мировых блоков с измененной системой координат, данные переведены из WGS84 в Pulkovo 1942 с трех-параметрическим набором параметров трансформации \[datum-transform-sets.html NIMA\].

## <a id="Загрузка_данных"></a>Загрузка данных

| Мир | Мир | Мир | Россия |
| --- | --- | --- | --- |
| [v1001](/data/vmap1/v1001.7z) | [v1078](/data/vmap1/v1078.7z) | [v1132](/data/vmap1/v1132.7z) | v1001r |
| [v1007](/data/vmap1/v1007.7z) | [v1079](/data/vmap1/v1079.7z) | [v1138](/data/vmap1/v1138.7z) | [v1007r](/data/vmap1/v1007r.7z) |
| [v1009](/data/vmap1/v1009.7z) | [v1080](/data/vmap1/v1080.7z) | [v1145](/data/vmap1/v1145.7z) | [v1009r](/data/vmap1/v1009r.7z) |
| [v1012](/data/vmap1/v1012.7z) | [v1081](/data/vmap1/v1081.7z) | [v1151](/data/vmap1/v1151.7z) | [v1012r](/data/vmap1/v1012r.7z) |
| [v1013](/data/vmap1/v1013.7z) | [v1082](/data/vmap1/v1082.7z) | [v1155](/data/vmap1/v1155.7z) | v1013r |
| [v1029](/data/vmap1/v1029.7z) | [v1087](/data/vmap1/v1087.7z) | [v1156](/data/vmap1/v1156.7z) | [v1029r](/data/vmap1/v1029r.7z) |
| [v1030](/data/vmap1/v1030.7z) | [v1088](/data/vmap1/v1088.7z) | [v1159](/data/vmap1/v1159.7z) | [v1030r](/data/vmap1/v1030r.7z) |
| [v1031](/data/vmap1/v1031.7z) | [v1096](/data/vmap1/v1096.7z) | [v1165](/data/vmap1/v1165.7z) | [v1031r](/data/vmap1/v1031r.7z) |
| [v1032](/data/vmap1/v1032.7z) | [v1097](/data/vmap1/v1097.7z) | [v1174a](/data/vmap1/v1174a.7z) | [v1032r](/data/vmap1/v1032r.7z) |
| [v1033](/data/vmap1/v1033.7z) | [v1098](/data/vmap1/v1098.7z) | [v1174b](/data/vmap1/v1174b.7z) | [v1033r](/data/vmap1/v1033r.7z) |
| [v1035](/data/vmap1/v1035.7z) | [v1099](/data/vmap1/v1099.7z) | [v1175](/data/vmap1/v1175.7z) | [v1035r](/data/vmap1/v1035r.7z) |
| [v1053](/data/vmap1/v1053.7z) | [v1100](/data/vmap1/v1100.7z) | [v1178](/data/vmap1/v1178.7z) | [v1053r](/data/vmap1/v1053r.7z) |
| [v1054](/data/vmap1/v1054.7z) | [v1103](/data/vmap1/v1103.7z) | [v1179](/data/vmap1/v1179.7z) | [v1054r](/data/vmap1/v1054r.7z) |
| [v1057](/data/vmap1/v1057.7z) | [v1108](/data/vmap1/v1108.7z) | [v1180](/data/vmap1/v1180.7z) | [v1057r](/data/vmap1/v1057r.7z) |
| [v1062](/data/vmap1/v1062.7z) | [v1109](/data/vmap1/v1109.7z) | [v1194](/data/vmap1/v1194.7z) | [v1070r](/data/vmap1/v1070r.7z) |
| [v1063](/data/vmap1/v1063.7z) | [v1116](/data/vmap1/v1116.7z) | [v1195](/data/vmap1/v1195.7z) |  |
| [v1064](/data/vmap1/v1064.7z) | [v1124](/data/vmap1/v1124.7z) | [v1207](/data/vmap1/v1207.7z) |  |
| [v1070](/data/vmap1/v1070.7z) | [v1125](/data/vmap1/v1125.7z) | [v1208](/data/vmap1/v1208.7z) |  |
| [v1077](/data/vmap1/v1077.7z) | [v1131](/data/vmap1/v1131.7z) |  |  |

**Ссылки по теме**

- [Vmap0 - описание данных](/qa/vmap0-about/)
- [Vmap0 - кодификатор](/qa/vmap0-code/)
- [Vector Product Format (VPF) Overview](http://www.nga.mil/portal/site/nga01/index.jsp?epi-content=GENERIC&amp;itemID=a2986591e1b3af00VgnVCMServer23727a95RCRD&amp;beanID=1629630080&amp;viewID=Article)
