---
title: 'VMap1 - кодификатор'
ann: 'Номенклатура, описание полей и значений, которые могут находится в этих полях для данных VMap1'
created: 2006-04-23
authors:
  - name: 'Максим Дубинин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2'
forumThread: 1009
related:
  - title: 'Vmap0 - описание данных'
    href: '/qa/vmap0-about/'
  - title: 'Vmap0 - получение данных'
    href: '/qa/vmap0/'
  - title: 'Vector Product Format (VPF) Overview'
    href: 'http://www.nga.mil/portal/site/nga01/index.jsp?epi-content=GENERIC&itemID=a2986591e1b3af00VgnVCMServer23727a95RCRD&beanID=1629630080&viewID=Article'
  - title: 'VMap0 Coverages'
    href: 'http://www.terragear.org/docs/vmap0/coverage.html'
---

В скобках жирным шрифтом указано название данного слоя, которое он будет иметь, если он скачан с GIS-Lab. Слои разделены по типам содержащихся в них объектов и имею суффикс <strong>-a</strong> для площадных объектов (area), <strong>-l</strong> для линейных объектов (line), <strong>-p</strong> для точечных объектов (point). Слои, для которых нет названия эквивалетного слоя, выделенного жирным шрифтом, в архиве, доступном для скачивания через GIS-Lab пока отсутствуют, их планируется добавить позже (например большинство текстовых слоев).

Для получения информации об интересующем слое, нужно найти его в списке и перейти по ссылке на таблицу, в которой будут указаны названия полей, их описание и возможные значения атрибутов. Кроме того, если точное название слоя неизвестно, можно использовать ссылку из соответствующей группы слоев.

У пяти слоёв в списке нет ссылок. В исходной статье для них отсутствуют таблицы полей.

1. Группа слоев: Library Reference ([libref](#libref))\
   Линейный объект: ([libref libref](#libref.libref)) <strong>libref-library-reference-l</strong>\
   Текстовый объект: ([libref libreft](#libref.libreft))
2. Группа слоев: Tile Reference ([tileref](#tileref))\
   Полигональный объект: ([tileref tileref](#tileref.tileref)) <strong>tile-reference-a</strong>\
   Текстовый объект: ([tileref tilereft](#tileref.tilereft))
3. Группа слоев: Boundaries ([bnd](#bnd))\
   Точечный объект: Political Boundary Point Features ([bnd polbndp](#bnd.polbndp)) <strong>bnd-boundary-p</strong>\
   Линейный объект: Barrier line (bnd barrierl)\
   Линейный объект: Coastlines ([bnd coastl](#bnd.coastl)) <strong>bnd-coast-l</strong>\
   Линейный объект: Political Boundaries ([bnd polbndl](#bnd.polbndl)) <strong>bnd-political-boundary-l</strong>\
   Полигональный объект: Magnetic disturbance area (bnd mgareaa)\
   Линейный объект: Depth Contours ([bnd depthl](#bnd.depthl))\
   Полигональный объект: Oceans/Seas ([bnd oceansea](#bnd.oceansea))\
   Полигональный объект: Administrative Areas ([bnd polbnda](#bnd.polbnda)) <strong>bnd-political-boundary-a</strong>\
   Текстовый объект: Boundaries Coverage Text ([bnd bndtxt](#bnd.bndtxt))
4. Группа слоев: Data Quality ([dq](#dq))\
   Линейный объект: ([dq dqline](#dq.dqline)) <strong>dq-data-quality-l</strong>\
   Полигональный объект: ([dq dqarea](#dq.dqarea)) <strong>dq-data-quality-a</strong>\
   Текстовый объект: ([dq dqtxt](#dq.dqtxt))
5. Группа слоев: Elevation ([elev](#elev))\
   Точечный объект: Spot Elevations ([elev elevp](#elev.elevp)) <strong>elev-elevation-p</strong>\
   Линейный объект: Elevation Contours ([elev contourl](#elev.contourl)) <strong>elev-contour-l</strong>\
   Линейный объект: Depth contour line (elev depthl)\
   Текстовый объект: Elevation text (elev elevtxt)
6. Группа слоев: Hydrography ([hydro](#hydro))\
   Точечный объект: Danger Point Features ([hydro dangerp](#hydro.dangerp)) <strong>hydro-danger-p</strong>\
   Точечный объект: Miscellaneous Point Features ([hydro miscp](#hydro.miscp)) <strong>hydro-miscellaneous-p</strong>\
   Точечный объект: Well spring point (hydro wellsprp)\
   Линейный объект: Aqueducts/Canals/Flumes/Penstocks ([hydro aquecanl](#hydro.aquecanl)) <strong>hydro-aqueduct-canal-l</strong>\
   Линейный объект: Water Courses ([hydro watrcrsl](#hydro.watrcrsl)) <strong>hydro-water-course-l</strong>\
   Полигональный объект: Inland Water Areas ([hydro inwatera](#hydro.inwatera)) <strong>hydro-inland-water-a</strong>\
   Текстовый объект: Hydrography Группа слоев Text ([hydro hydrotxt](#hydro.hydrotxt))
7. Группа слоев: Industry ([ind](#ind))\
   Точечный объект: Extraction Point Features ([ind extractp](#ind.extractp)) <strong>ind-extraction-p</strong>\
   Точечный объект: Miscellaneous Industry Point Features ([ind misindp](#ind.misindp)) <strong>ind-miscellaneous-p</strong>\
   Точечный объект: Storage Point Features ([ind storagep](#ind.storagep)) <strong>ind-storage-p</strong>\
   Полигональный объект: Extraction Areas ([ind extracta](#ind.extracta)) <strong>ind-extraction-a</strong>\
   Текстовый объект: Industry Группа слоев Text ([ind indtxt](#ind.indtxt))
8. Группа слоев: Physiography ([phys](#phys))\
   Полигональный объект: Ground Surface Areas ([phys grounda](#phys.grounda)) <strong>phys-ground-a</strong>\
   Полигональный объект: Snow/Ice Fields and Glaciers ([phys landicea](#phys.landicea)) <strong>phys-land-ice-a</strong>\
   Полигональный объект: Sea Ice Areas ([phys seaicea](#phys.seaicea)) <strong>phys-sea-ice-a</strong>\
   Текстовый объект: Physiography Группа слоев Text ([phys phystxt](#phys.phystxt))
9. Группа слоев: Population ([pop](#pop))\
   Точечный объект: Miscellaneous Population Points ([pop mispopp](#pop.mispopp)) <strong>pop-miscellaneous-population-p</strong>\
   Полигональный объект: Built-Up Areas ([pop builtupa](#pop.builtupa)) <strong>pop-built-up-a</strong>\
   Полигональный объект: Miscellaneous Population Areas ([pop mispopa](#pop.mispopa)) <strong>pop-miscellaneous-a</strong>\
   Текстовый объект: Population Группа слоев Text ([pop poptxt](#pop.poptxt))
10. Группа слоев: Transportation ([trans](#trans))\
    Точечный объект: Airport Facilities Points ([trans aerofacp](#trans.aerofacp)) <strong>trans-airport-p</strong>\
    Точечный объект: Railroad Yard Points ([trans rryardp](#trans.rryardp)) <strong>trans-railroad-yard-p</strong>\
    Точечный объект: Transportation Structures Points ([trans transtrc](#trans.transtrc)) <strong>trans-structure-p</strong>\
    Линейный объект: Miscellaneous Transportation ([trans mistranl](#trans.mistranl)) <strong>trans-miscellaneous-l</strong>\
    Линейный объект: Railroads ([trans railrdl](#trans.railrdl)) <strong>trans-railroad-l</strong>\
    Линейный объект: Roads ([trans roadl](#trans.roadl)) <strong>trans-road-l</strong>\
    Линейный объект: Trails and Tracks ([trans traill](#trans.traill)) <strong>trans-trail-</strong>l\
    Линейный объект: Transportation Structures Lines ([trans transtrl](#trans.transtrl)) <strong>trans-structure-l</strong>\
    Текстовый объект: Transportation Группа слоев Text ([trans transtxt](#trans.transtxt))
11. Группа слоев: Utilities ([util](#util))\
    Точечный объект: Utility Point Features ([util utilp](#util.utilp)) <strong>util-p</strong>\
    Линейный объект: Pipelines ([util pipel](#util.pipel)) <strong>util-pipeline-l</strong>\
    Линейный объект: Power Transmission/Telephone/Telegraph Lines ([util utill](#util.utill)) <strong>util-l</strong>\
    Линейный объект: Utilities Data Quality Линейный объект: Table ([util dqline](#util.dqline))\
    Текстовый объект: Utilities Группа слоев Text ([util utiltxt](#util.utiltxt))
12. Группа слоев: Vegetation ([veg](#veg))\
    Полигональный объект: Croplands ([veg cropa](#veg.cropa)) <strong>veg-cropland-a</strong>\
    Полигональный объект: Grasslands ([veg grassa](#veg.grassa)) <strong>veg-grassland-a</strong>\
    Полигональный объект: Marshs/Swamps ([veg swampa](#veg.swampa)) <strong>veg-swamp-a</strong>\
    Полигональный объект: Trees ([veg treesa](#veg.treesa)) <strong>veg-tree-a</strong>\
    Полигональный объект: Tundra ([veg tundraa](#veg.tundraa)) <strong>veg-tundra-a</strong>

<a id="libref"></a>1. Группа слоев: Library Reference (libref)

<a id="libref.libref"></a>Линейный объект: (libref libref)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | BA010 Coastline/Shoreline<br> FA000 Administrative Boundary |

<a id="libref.libreft"></a>Текстовый объект: (libref libreft)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | BA010 Named Location<br> FA000 Text Description |

<a id="tileref"></a>2. Группа слоев: Tile Reference (tileref)

<a id="tileref.tileref"></a>Полигональный объект: (tileref tileref)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| tile_name | VMap Library Tile Path Name | text | No value restrictions. |

<a id="tileref.tilereft"></a>Текстовый объект: (tileref tilereft)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| tile_name | Tile Name | text | No value restrictions. |

<a id="bnd"></a>3. Группа слоев: Boundaries (bnd)

<a id="bnd.polbndp"></a>Точечный объект: Political Boundary Point Features (bnd polbndp)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | FA001 Administrative Area |
| nam | Name | text | UNK No entry present |
| na2 | Second Name | text | AC Antigua and Barbuda<br> AQ American Samoa<br> AV Anguilla<br> BD Bermuda<br> BF The Bahamas<br> BH Belize<br> CA Canada<br> CJ Cayman Islands<br> CO Colombia<br> CS Costa Rica<br> CU Cuba<br> CW Cook Islands<br> DO Dominica<br> DR Dominican Republic<br> EC Ecuador<br> ES El Salvador<br> FJ Fiji<br> FP French Polynesia<br> GL Greenland<br> GP Guadeloupe<br> HA Haiti<br> HO Honduras<br> IC Iceland<br> JM Jamaica<br> JQ Johnston Atoll<br> KQ Kingman Reef<br> KR Kiribati<br> LQ Palmyra Atoll<br> MH Montserrat<br> MQ Midway Islands<br> MX Mexico<br> NU Nicaragua<br> NZ New Zealand<br> PC Pitcairn Islands<br> RQ Puerto Rico<br> RS Russia<br> SC Saint Kitts and Nevis<br> TK Turks and Caicas Islands<br> TN Tonga<br> US United States<br> VI British Virgin Islands<br> VQ Virgin Islands<br> WF Wallis and Futuna<br> WQ Wake Island<br> WS Samoa<br>etc ... |
| na3 | Classification Name | text | A Asia<br> E Europe<br> N North America<br> S South America<br> U Australian Area |

<a id="bnd.coastl"></a>Линейный объект: Coastlines (bnd coastl)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | FA001 Coastline/Shoreline |
| acc | Accuracy Category | integer | 0 Unknown<br> 1 Accurate<br> 2 Approximate |
| exs | Existence Category | integer | 0 Unknown<br> 1 Definite<br> 44 Approximate/About<br> 55 Unexamined/Unsurveyed |

<a id="bnd.depthl"></a>Линейный объект: Depth Contours (bnd depthl)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | FA001 Depth Contour |
| crv | Depth Curve or Contour Value (meters) | integer | No value restrictions. |

<a id="bnd.polbndl"></a>Линейный объект: Political Boundaries (bnd polbndl)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | FA001 Administrative Boundary<br> BA010 Claim Line<br> BE015 Defacto Boundary<br> FA000 International Date Line |
| acc | Accuracy Category | integer | 0 Accurate<br> 1 Approximate |
| bst | Boundary Status Type | integer | 1 Definite<br> 3 In Dispute |
| use | Usage | integer | 23 International<br> 26 Primary/1st Order |

<a id="bnd.oceansea"></a>Полигональный объект: Oceans/Seas (bnd oceansea)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | FA001 Water (except Inland) |
| nam | Name | text | No value restrictions. |

<a id="bnd.polbnda"></a>Полигональный объект: Administrative Areas (bnd polbnda)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | FA001 Administrative Area |
| nam | Name | text | No value restrictions. |
| na2 | Second Name | text | AG Algeria<br> AJ Azerbaijan<br> AL Albania<br> AM Armenia<br> AN Andorra<br> AU Austria<br> BE Belgium<br> BK Bosnia and Herzegovina<br> BO Belarus<br> BU Bulgaria<br> CH China<br> CY Cyprus<br> DA Denmark<br> EG Egypt<br> EI Ireland<br> EN Estonia<br> EZ Czech Republic<br> FI Finland<br> FO Faroe Islands<br> FR France<br> GG Georgia<br> GI Gibraltar<br> GK Guernsey<br> GM Germany<br> GR Greece<br> HR Croatia<br> HU Hungary<br> IM Isle of Man<br> IT Italy<br> JE Jersey<br> KZ Kazakhstan<br> LG Latvia<br> LH Lithuania<br> LO Slovakia<br> LS Liechtenstein<br> LU Luxembourg<br> LY Libya<br> MD Moldova<br> MG Mongolia<br> MK The Former Yugoslav Republic of Macedonia<br> MN Monaco<br> MO Morocco<br> MT Malta<br> MW Montenegro<br> NL Netherlands<br> NO Norway<br> PL Poland<br> PO Portugal<br> RO Romania<br> RS Russia<br> SI Slovenia<br> SM San Marino<br> SP Spain<br> SR Serbia<br> SV Svalbard<br> SW Sweden<br> SZ Switzerland<br> TS Tunisia<br> TU Turkey<br> TX Turkmenistan<br> UK United Kingdom<br> UP Ukraine<br> US United States<br> UZ Uzbekistan<br> VT Vatican City<br>etc ... <br> |
| na3 | Classification Name | text | A Asia<br> E Europe<br> N North America<br> S South America<br> U Australian Area |

<a id="bnd.bndtxt"></a>Текстовый объект: Boundaries Группа слоев Text (bnd bndtxt)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | FA001 Named Location<br> BA010 Text Description |
| symbol_id | Symbol Identification | integer | No value restrictions. |

<a id="dq"></a>4. Группа слоев: Data Quality (dq)

<a id="dq.dqline"></a>Линейный объект: (dq dqline)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| dqline_id | Data Quality Линейный объект: Identifier | integer | No value restrictions. |
| source1 | First Source Sheet or Data ID | text | No value restrictions. |
| source2 | Second Source Sheet or Data ID | text | No value restrictions. |

<a id="dq.dqarea"></a>Полигональный объект: (dq dqarea)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| source_id | Source Identification Name or Number | text | No value restrictions. |
| comp_date | Map Compilation Date | date and time | No value restrictions. |
| rev_date | Map Revision Date | date and time | No value restrictions. |
| print_date | Map Print Date | date and time | No value restrictions. |
| source_info | General Sheet Information | text | No value restrictions. |
| abs_horiz_acc | Absolute Horizontal Accuracy (meters) | integer | No value restrictions. |
| abs_vert_acc | Absolute Vertical Accuracy (meters) | integer | No value restrictions. |

<a id="dq.dqtxt"></a>Текстовый объект: (dq dqtxt)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | ZD045 Text Description |
| symbol_id | Symbol Identification | integer | No value restrictions. |

<a id="elev"></a>5. Группа слоев: Elevation (elev)

<a id="elev.elevp"></a>Точечный объект: Spot Elevations (elev elevp)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | CA030 Spot Elevation<br> CA035 Inland Water Elevation |
| acc | Accuracy Category | integer | 1 Accurate<br> 2 Approximate |
| ela | Elevation Accuracy | integer | 0 Unknown<br> 1 Accurate<br> 2 Approximate |
| zv2 | Highest Z-value (meters) | integer | No value restrictions. |

<a id="elev.contourl"></a>Линейный объект: Elevation Contours (elev contourl)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | CA030 Contour Line (Land) |
| hqc | Hypsography Portrayal Category | integer | 0 Unknown<br> 2 Intermediate<br> 6 Depression Intermediate<br> 12 Intermediate Approximate<br> 13 Supplementary Approximate<br> 19 Carrying Contour (coincident contours)<br> 21 Supplementary<br> 22 Supplemental Depression<br> 23 Supplemental Depression Approximate |
| zv2 | Highest Z-value (meters) | integer | No value restrictions. |

<a id="hydro"></a>6. Группа слоев: Hydrography (hydro)

<a id="hydro.dangerp"></a>Точечный объект: Danger Point Features (hydro dangerp)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | BD130 Rock<br> BD180 Wreck |

<a id="hydro.miscp"></a>Точечный объект: Miscellaneous Point Features (hydro miscp)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | BD130 Island<br> BD180 Rapids<br> BA030 Spring/Water-Hole<br> BH120 Waterfall<br> BH170 Dam/Weir<br> BH180 Lock<br> BI020 Sluice Gate |

<a id="hydro.aquecanl"></a>Линейный объект: Aqueducts/Canals/Flumes/Penstocks (hydro aquecanl)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | BD130 Inland Water |
| exs | Existence Category | integer | 1 Definite<br> 5 Under Construction |
| loc | Location Category | integer | 0 Unknown<br> 4 Below Surface/Submerged/Underground<br> 8 On Ground Surface |
| nam | Name | text | UNK No entry present |

<a id="hydro.watrcrsl"></a>Линейный объект: Water Courses (hydro watrcrsl)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | BD130 River/Stream |
| hyc | Hydrological Category | integer | 6 Non-Perennial/Intermittent/Fluctuating<br> 8 Perennial/Permanent |
| nam | Name | text | UNK No entry present |

<a id="hydro.inwatera"></a>Полигональный объект: Inland Water Areas (hydro inwatera)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | BH090 Land Subject to Inundation<br> BH000 Inland Water |
| hyc | Hydrological Category | integer | 6 Non-Perennial/Intermittent/Fluctuating<br> 8 Perennial/Permanent |
| nam | Name | text | UNK No entry present |

<a id="hydro.hydrotxt"></a>Текстовый объект: Hydrography Группа слоев Text (hydro hydrotxt)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | BD130 Named Location<br> BD180 Text Description |
| symbol_id | Symbol Identification | integer | No value restrictions. |

<a id="ind"></a>7. Группа слоев: Industry (ind)

<a id="ind.extractp"></a>Точечный объект: Extraction Point Features (ind extractp)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | AA010 Mine/Quarry<br> AA050 Well<br> AA052 Oil/Gas Field |
| txt | Text Attribute | text | No value restrictions. |

<a id="ind.misindp"></a>Точечный объект: Miscellaneous Industry Point Features (ind misindp)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | AA010 Processing Plant/Treatment Plant<br> AA050 Oil/Gas Facilities |
| txt | Text Attribute | text | No value restrictions. |

<a id="ind.storagep"></a>Точечный объект: Storage Point Features (ind storagep)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | AA010 Depot (Storage)<br> AA050 Tank<br> AA052 Water Tower |
| txt | Text Attribute | text | No value restrictions. |

<a id="ind.extracta"></a>Полигональный объект: Extraction Areas (ind extracta)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | AA010 Mine/Quarry<br> AA050 Oil/Gas Field<br> AA052 Salt Evaporator |
| min | Mining Category | integer | 0 Unknown<br> 999 Other |

<a id="ind.indtxt"></a>

Текстовый объект: Industry Группа слоев Text (ind indtxt)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | AA010 Named Location<br> AA050 Text Description |
| symbol_id | Symbol Identification | integer | No value restrictions. |

<a id="phys"></a>8. Группа слоев: Physiography (phys)

<a id="phys.grounda"></a>Полигональный объект: Ground Surface Areas (phys grounda)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | DA010 Ground Surface Element |
| smc | Surface Material Category | integer | 0 Unknown<br> 52 Lava<br> 88 Sand<br> 119 Distorted Surface |
| swc | Soil Wetness Condition | integer | 0 Unknown<br> 3 Wet |

<a id="phys.landicea"></a>Полигональный объект: Snow/Ice Fields and Glaciers (phys landicea)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | DA010 Snow Field/Ice Field |

<a id="phys.seaicea"></a>Полигональный объект: Sea Ice Areas (phys seaicea)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | BJ070 Pack Ice<br> BJ080 Polar Ice |
| nam | Name | text | UNK No entry present |

<a id="phys.phystxt"></a>Текстовый объект: Physiography Группа слоев Text (phys phystxt)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | DA010 Named Location<br> BJ100 Text Description |
| symbol_id | Symbol Identification | integer | No value restrictions. |

<a id="pop"></a>9. Группа слоев: Population (pop)

<a id="pop.mispopp"></a>Точечный объект: Miscellaneous Population Points (pop mispopp)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | AI030 Camp<br> AK160 Stadium/Amphitheatre<br> AL015 Building<br> AL105 Settlement<br> AL130 Monument<br> AL135 Native Settlement<br> AL200 Ruins<br> BC050 Lighthouse<br> SU001 Military Base |
| nam | Name | text | No value restrictions. |
| txt | Text Attribute | text | UNK No entry present |

<a id="pop.builtupa"></a>Полигональный объект: Built-Up Areas (pop builtupa)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | AI030 Built-Up Area |
| nam | Name | text | UNK No entry present |

<a id="pop.mispopa"></a>Полигональный объект: Miscellaneous Population Areas (pop mispopa)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | AI030 Race Track |
| nam | Name | text | No value restrictions. |
| txt | Text Attribute | text | No value restrictions. |

<a id="pop.poptxt"></a>Текстовый объект: Population Группа слоев Text (pop poptxt)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | AI030 Named Location |
| symbol_id | Symbol Identification | integer | No value restrictions. |

<a id="trans"></a>10. Группа слоев: Transportation (trans)

<a id="trans.aerofacp"></a>Точечный объект: Airport Facilities Points (trans aerofacp)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | GB005 Airport/Airfield |
| iko | ICAO Designator | text | No value restrictions. |
| nam | Name | text | No value restrictions. |
| na3 | Name | text | No value restrictions. |
| use | Usage | integer | 8 Military<br> 22 Joint Military/Civilian<br> 49 Civilian/Public<br> 999 Other |
| zv3 | Airfield/Aerodrome Elevation (meters) | integer | No value restrictions. |

<a id="trans.rryardp"></a>Точечный объект: Railroad Yard Points (trans rryardp)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | GB005 Railroad Yard/Marshalling Yard |

<a id="trans.transtrc"></a>Точечный объект: Transportation Structures Points (trans transtrc)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | GB005 Bridge/Overpass/Viaduct |
| tuc | Transportation Use Category | integer | 4 Road |
| cnd_id | Connected Node Primitive ID | integer | No value restrictions. |

<a id="trans.mistranl"></a>Линейный объект: Miscellaneous Transportation Линейный объект:s (trans mistranl)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | GB005 Aerial Cableway Lines/Ski Lift Line<br> AN060 Pier/Wharf/Quay |

<a id="trans.railrdl"></a>Линейный объект: Railroads (trans railrdl)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | GB005 Railroad |
| exs | Existence Category | integer | 5 Under Construction<br> 28 Operational<br> 55 Unexamined/Unsurveyed<br> 59 Not Usable |
| fco | Feature Configuration | integer | 0 Unknown<br> 2 Multiple<br> 3 Single |
| rrc | Railroad Categories | integer | 0 Unknown |

<a id="trans.roadl"></a>Линейный объект: Roads (trans roadl)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | GB005 Road |
| acc | Accuracy Category | integer | 1 Accurate<br> 2 Approximate |
| exs | Existence Category | integer | 5 Doubtful<br> 28 Under Construction<br> 55 Operational<br> 59 Unexamined/Unsurveyed |
| med | Median Category | integer | 0 Unknown<br> 1 With Median<br> 2 Without Median |
| rtt | Route Intended Use | integer | 0 Unknown<br> 14 Primary Route<br> 15 Secondary Route |

<a id="trans.traill"></a>Линейный объект: Trails and Tracks (trans traill)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | GB005 Trail |
| exs | Existence Category | integer | 5 Doubtful<br> 28 Operational |

<a id="trans.transtrl"></a>Линейный объект: Transportation Structures Lines (trans transtrl)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | GB005 Bridge/Overpass/Viaduct<br> AN060 Causeway<br> AQ040 Ferry Crossing<br> AQ010 Tunnel |
| tuc | Transportation Use Category | integer | 4 Railroad<br> 3 Road |

<a id="trans.transtxt"></a>Текстовый объект: Transportation Группа слоев Text (trans transtxt)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | GB005 Named Location<br> AN060 Text Description |
| symbol_id | Symbol Identification | integer | No value restrictions. |

<a id="util"></a>11. Группа слоев: Utilities (util)

<a id="util.utilp"></a>Точечный объект: Utility Point Features (util utilp)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | AD010 Power Plant<br> AD030 Substation/Transformer Yard<br> AQ116 Pumping Station<br> AT050 Communication Building |
| txt | Text Attribute | text | No value restrictions. |

<a id="util.pipel"></a>Линейный объект: Pipelines (util pipel)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | AD010 Pipeline/Pipe |
| loc | Location Category | integer | 4 Below Surface/Submerged/Underground<br> 8 On Ground Surface |

<a id="util.utill"></a>Линейный объект: Power Transmission/Telephone/Telegraph Lines (util utill)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | AD010 Power Transmission Line<br> AD030 Telephone Line/Telegraph Line |

<a id="util.dqline"></a>Линейный объект: Utilities Data Quality Линейный объект: Table (util dqline)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| dqdescr_id | dq Description Related Row Identifier | integer | No value restrictions. |
| feature_class | Feature Class | text | No value restrictions. |
| f_code | FACC Feature Code | text | AD010 Pipeline/Pipe<br> AD030 Power Transmission Line |

<a id="util.utiltxt"></a>Текстовый объект: Utilities Группа слоев Text (util utiltxt)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | AD010 Named Location<br> AD030 Text Description |
| symbol_id | Symbol Identification | integer | No value restrictions. |

<a id="veg"></a>12. Группа слоев: Vegetation (veg)

<a id="veg.cropa"></a>Полигональный объект: Croplands (veg cropa)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | EA010 Cropland |
| ftc | Farming Type Category | integer | 0 Unknown |
| veg | Vegetation Characteristics | integer | 0 Unknown<br> 1 Dry Crops<br> 999 Other |

<a id="veg.grassa"></a>Полигональный объект: Grasslands (veg grassa)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | EB010 Grassland<br> EB020 Scrub/Brush |
| dmb | Density Measure (Brush/Undergrowth) | integer | 0 Unknown |

<a id="veg.swampa"></a>Полигональный объект: Marshs/Swamps (veg swampa)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | BH015 Bog<br> BH095 Marsh/Swamp |
| veg | Vegetation Characteristics | integer | 0 Unknown |

<a id="veg.treesa"></a>Полигональный объект: Trees (veg treesa)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | EA010 Trees |
| dmt | Density Measure (% Tree/Canopy Cover) | integer | 0 Unknown |
| exs | Existence Category | integer | 0 Unknown |
| nam | Name | text | UNK No entry present |
| pht | Predominant Height (meters) | integer | 0 Unknown |
| veg | Vegetation Characteristics | integer | 24 Deciduous<br> 25 Evergreen<br> 50 Mixed Trees |

<a id="veg.tundraa"></a>Полигональный объект: Tundra (veg tundraa)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | EA010 Tundra |
