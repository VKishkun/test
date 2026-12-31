---
title: 'VMap0 - кодификатор'
ann: 'Номенклатура, описание полей и значений, которые могут находится в этих полях'
created: 2006-04-23
authors:
  - name: 'Максим Дубинин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2'
forumThread: 1009
---

В скобках жирным шрифтом указано название данного слоя, которое он будет иметь, если он скачан с GIS-Lab. Слои разделены по типам содержащихся в них объектов и имею суффикс <b>-a</b> для площадных объектов (area), <b>-l</b> для линейных объектов (line), <b>-p</b> для точечных объектов (point). Слои, для которых нет названия эквивалетного слоя, выделенного жирным шрифтом, в архиве, доступном для скачивания через GIS-Lab пока отсутствуют, их планируется добавить позже (например большинство текстовых слоев).

Для получения информации об интересующем слое, нужно найти его в списке и перейти по ссылке на таблицу, в которой будут указаны названия полей, их описание и возможные значения атрибутов. Кроме того, если точное название слоя неизвестно, можно использовать ссылку из соответствующей группы слоев.

1. Группа слоев: Library Reference ([libref](<#1._Группа_слоев:_Library_Reference_(libref)>))\
   Линейный объект: ([libref libref](<#Линейный_объект:_(libref_libref)>)) <b>libref-library-reference-l</b>\
   Текстовый объект: ([libref libreft](<#Текстовый_объект:_(libref_libreft)>))
2. Группа слоев: Tile Reference ([tileref](<#2._Группа_слоев:_Tile_Reference_(tileref)>))\
   Полигональный объект: ([tileref tileref](<#Полигональный_объект:_(tileref_tileref)>)) <b>tile-reference-a</b>\
   Текстовый объект: ([tileref tilereft](<#Текстовый_объект:_(tileref_tilereft)>))
3. Группа слоев: Boundaries ([bnd](<#3._Группа_слоев:_Boundaries_(bnd)>))\
   Точечный объект: Political Boundary Point Features ([bnd polbndp](<#Точечный_объект:_Political_Boundary_Point_Features_(bnd_polbndp)>)) <b>bnd-boundary-p</b>\
   Линейный объект: Coastlines ([bnd coastl](<#Линейный_объект:_Coastlines_(bnd_coastl)>)) <b>bnd-coast-l</b>\
   Линейный объект: Depth Contours ([bnd depthl](<#Линейный_объект:_Depth_Contours_(bnd_depthl)>))\
   Линейный объект: Political Boundaries ([bnd polbndl](<#Линейный_объект:_Political_Boundaries_(bnd_polbndl)>)) <b>bnd-political-boundary-l</b>\
   Полигональный объект: Oceans/Seas ([bnd oceansea](<#Полигональный_объект:_Oceans/Seas_(bnd_oceansea)>))\
   Полигональный объект: Administrative Areas ([bnd polbnda](<#Полигональный_объект:_Administrative_Areas_(bnd_polbnda)>)) <b>bnd-political-boundary-a</b>\
   Текстовый объект: Boundaries Coverage Text ([bnd bndtxt](<#Текстовый_объект:_Boundaries_Группа_слоев_Text_(bnd_bndtxt)>))
4. Группа слоев: Data Quality ([dq](<#4._Группа_слоев:_Data_Quality_(dq)>))\
   Линейный объект: ([dq dqline](<#Линейный_объект:_(dq_dqline)>)) <b>dq-data-quality-l</b>\
   Полигональный объект: ([dq dqarea](<#Полигональный_объект:_(dq_dqarea)>)) <b>dq-data-quality-a</b>\
   Текстовый объект: ([dq dqtxt](<#Текстовый_объект:_(dq_dqtxt)>))
5. Группа слоев: Elevation ([elev](<#5._Группа_слоев:_Elevation_(elev)>))\
   Точечный объект: Spot Elevations ([elevp](<#Точечный_объект:_Spot_Elevations_(elev_elevp)>)) <b>elev-elevation-p</b>\
   Линейный объект: Elevation Contours ([elev contourl](<#Линейный_объект:_Elevation_Contours_(elev_contourl)>)) <b>elev-contour-l</b>
6. Группа слоев: Hydrography ([hydro](<#6._Группа_слоев:_Hydrography_(hydro)>))\
   Точечный объект: Danger Point Features ([dangerp](<#Точечный_объект:_Danger_Point_Features_(hydro_dangerp)>)) <b>hydro-danger-p</b>\
   Точечный объект: Miscellaneous Point Features ([hydro miscp](<#Точечный_объект:_Miscellaneous_Point_Features_(hydro_miscp)>)) <b>hydro-miscellaneous-p</b>\
   Линейный объект: Aqueducts/Canals/Flumes/Penstocks ([hydro aquecanl](<#Линейный_объект:_Aqueducts/Canals/Flumes/Penstocks_(hydro_aquecanl)>)) <b>hydro-aqueduct-canal-l</b>\
   Линейный объект: Water Courses ([hydro watrcrsl](<#Линейный_объект:_Water_Courses_(hydro_watrcrsl)>)) <b>hydro-water-course-l</b>\
   Полигональный объект: Inland Water Areas ([hydro inwatera](<#Полигональный_объект:_Inland_Water_Areas_(hydro_inwatera)>)) <b>hydro-inland-water-a</b>\
   Текстовый объект: Hydrography Группа слоев Text ([hydro hydrotxt](<#Текстовый_объект:_Hydrography_Группа_слоев_Text_(hydro_hydrotxt)>))
7. Группа слоев: Industry ([ind](<#7._Группа_слоев:_Industry_(ind)>))\
   Точечный объект: Extraction Point Features ([ind extractp](<#Точечный_объект:_Extraction_Point_Features_(ind_extractp)>)) <b>ind-extraction-p</b>\
   Точечный объект: Miscellaneous Industry Point Features ([ind misindp](<#Точечный_объект:_Miscellaneous_Industry_Point_Features_(ind_misindp)>)) <b>ind-miscellaneous-p</b>\
   Точечный объект: Storage Point Features ([ind storagep](<#Точечный_объект:_Storage_Point_Features_(ind_storagep)>)) <b>ind-storage-p</b>\
   Полигональный объект: Extraction Areas ([ind extracta](<#Полигональный_объект:_Extraction_Areas_(ind_extracta)>)) <b>ind-extraction-a</b>\
   Текстовый объект: Industry Группа слоев Text ([ind indtxt](<#Текстовый_объект:_Industry_Группа_слоев_Text_(ind_indtxt)>))
8. Группа слоев: Physiography ([phys](<#8._Группа_слоев:_Physiography_(phys)>))\
   Полигональный объект: Ground Surface Areas ([phys grounda](<#Полигональный_объект:_Ground_Surface_Areas_(phys_grounda)>)) <b>phys-ground-a</b>\
   Полигональный объект: Snow/Ice Fields and Glaciers ([phys landicea](<#Полигональный_объект:_Snow/Ice_Fields_and_Glaciers_(phys_landicea)>)) <b>phys-land-ice-a</b>\
   Полигональный объект: Sea Ice Areas (\[\[#Полигональный объект: Sea Ice Areas (phys seaicea)|phys seaicea\]) <b>phys-sea-ice-a</b>\
   Текстовый объект: Physiography Группа слоев Text ([phys phystxt](<#Текстовый_объект:_Physiography_Группа_слоев_Text_(phys_phystxt)>))
9. Группа слоев: Population ([pop](<#9._Группа_слоев:_Population_(pop)>))\
   Точечный объект: Miscellaneous Population Points ([pop mispopp](<#Точечный_объект:_Miscellaneous_Population_Points_(pop_mispopp)>)) <b>pop-miscellaneous-population-p</b>\
   Полигональный объект: Built-Up Areas ([pop builtupa](<#Полигональный_объект:_Built-Up_Areas_(pop_builtupa)>)) <b>pop-built-up-a</b>\
   Полигональный объект: Miscellaneous Population Areas ([pop mispopa](<#Полигональный_объект:_Miscellaneous_Population_Areas_(pop_mispopa)>)) <b>pop-miscellaneous-a</b>\
   Текстовый объект: Population Группа слоев Text ([pop poptxt](<#Текстовый_объект:_Population_Группа_слоев_Text_(pop_poptxt)>))
10. Группа слоев: Transportation ([trans](<#10._Группа_слоев:_Transportation_(trans)>))\
    Точечный объект: Airport Facilities Points ([trans aerofacp](<#Точечный_объект:_Airport_Facilities_Points_(trans_aerofacp)>)) <b>trans-airport-p</b>\
    Точечный объект: Railroad Yard Points ([trans rryardp](<#Точечный_объект:_Railroad_Yard_Points_(trans_rryardp)>)) <b>trans-railroad-yard-p</b>\
    Точечный объект: Transportation Structures Points ([trans transtrc](<#Точечный_объект:_Transportation_Structures_Points_(trans_transtrc)>)) <b>trans-structure-p</b>\
    Линейный объект: Miscellaneous Transportation ([trans mistranl](<#Линейный_объект:_Miscellaneous_Transportation_Линейный_объект:s_(trans_mistranl)>)) <b>trans-miscellaneous-l</b>\
    Линейный объект: Railroads ([trans railrdl](<#Линейный_объект:_Railroads_(trans_railrdl)>)) <b>trans-railroad-l</b>\
    Линейный объект: Roads ([trans roadl](<#Линейный_объект:_Roads_(trans_roadl)>)) <b>trans-road-l</b>\
    Линейный объект: Trails and Tracks ([trans traill](<#Линейный_объект:_Trails_and_Tracks_(trans_traill)>)) <b>trans-trail-</b>l\
    Линейный объект: Transportation Structures Lines ([trans transtrl](<#Линейный_объект:_Transportation_Structures_Lines_(trans_transtrl)>)) <b>trans-structure-l</b>\
    Текстовый объект: Transportation Группа слоев Text ([transtxt](<#Текстовый_объект:_Transportation_Группа_слоев_Text_(trans_transtxt)>))
11. Группа слоев: Utilities ([util](<#11._Группа_слоев:_Utilities_(util)>))\
    Точечный объект: Utility Point Features ([util utilp](<#Точечный_объект:_Utility_Point_Features_(util_utilp)>)) <b>util-p</b>\
    Линейный объект: Pipelines ([util pipel](<#Линейный_объект:_Pipelines_(util_pipel)>)) <b>util-pipeline-l</b>\
    Линейный объект: Power Transmission/Telephone/Telegraph Lines ([util utill](<#Линейный_объект:_Power_Transmission/Telephone/Telegraph_Lines_(util_utill)>)) <b>util-l</b>\
    Линейный объект: Utilities Data Quality Линейный объект: Table ([util dqline](<#Линейный_объект:_Utilities_Data_Quality_Линейный_объект:_Table_(util_dqline)>))\
    Текстовый объект: Utilities Группа слоев Text ([util utiltxt](<#Текстовый_объект:_Utilities_Группа_слоев_Text_(util_utiltxt)>))
12. Группа слоев: Vegetation ([veg](<#12._Группа_слоев:_Vegetation_(veg)>))\
    Полигональный объект: Croplands ([veg cropa](<#Полигональный_объект:_Croplands_(veg_cropa)>)) <b>veg-cropland-a</b>\
    Полигональный объект: Grasslands ([veg grassa](<#Полигональный_объект:_Grasslands_(veg_grassa)>)) <b>veg-grassland-a</b>\
    Полигональный объект: Marshs/Swamps ([veg swampa](<#Полигональный_объект:_Marshs/Swamps_(veg_swampa)>)) <b>veg-swamp-a</b>\
    Полигональный объект: Trees ([veg treesa](<#Полигональный_объект:_Trees_(veg_treesa)>)) <b>veg-tree-a</b>\
    Полигональный объект: Tundra ([veg tundraa](<#Полигональный_объект:_Tundra_(veg_tundraa)>)) <b>veg-tundra-a</b>

## <a id="1._.D0.93.D1.80.D1.83.D0.BF.D0.BF.D0.B0_.D1.81.D0.BB.D0.BE.D0.B5.D0.B2:_Library_Reference_.28libref.29"></a><a id="1._Группа_слоев:_Library_Reference_(libref)"></a>1. Группа слоев: Library Reference (libref)

### <a id=".D0.9B.D0.B8.D0.BD.D0.B5.D0.B9.D0.BD.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_.28libref_libref.29"></a><a id="Линейный_объект:_(libref_libref)"></a>Линейный объект: (libref libref)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | BA010 Coastline/Shoreline<br> FA000 Administrative Boundary |

### <a id=".D0.A2.D0.B5.D0.BA.D1.81.D1.82.D0.BE.D0.B2.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_.28libref_libreft.29"></a><a id="Текстовый_объект:_(libref_libreft)"></a>Текстовый объект: (libref libreft)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | BA010 Named Location<br> FA000 Text Description |

## <a id="2._.D0.93.D1.80.D1.83.D0.BF.D0.BF.D0.B0_.D1.81.D0.BB.D0.BE.D0.B5.D0.B2:_Tile_Reference_.28tileref.29"></a><a id="2._Группа_слоев:_Tile_Reference_(tileref)"></a>2. Группа слоев: Tile Reference (tileref)

### <a id=".D0.9F.D0.BE.D0.BB.D0.B8.D0.B3.D0.BE.D0.BD.D0.B0.D0.BB.D1.8C.D0.BD.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_.28tileref_tileref.29"></a><a id="Полигональный_объект:_(tileref_tileref)"></a>Полигональный объект: (tileref tileref)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| tile_name | VMap Library Tile Path Name | text | No value restrictions. |

### <a id=".D0.A2.D0.B5.D0.BA.D1.81.D1.82.D0.BE.D0.B2.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_.28tileref_tilereft.29"></a><a id="Текстовый_объект:_(tileref_tilereft)"></a>Текстовый объект: (tileref tilereft)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| tile_name | Tile Name | text | No value restrictions. |

## <a id="3._.D0.93.D1.80.D1.83.D0.BF.D0.BF.D0.B0_.D1.81.D0.BB.D0.BE.D0.B5.D0.B2:_Boundaries_.28bnd.29"></a><a id="3._Группа_слоев:_Boundaries_(bnd)"></a>3. Группа слоев: Boundaries (bnd)

### <a id=".D0.A2.D0.BE.D1.87.D0.B5.D1.87.D0.BD.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_Political_Boundary_Point_Features_.28bnd_polbndp.29"></a><a id="Точечный_объект:_Political_Boundary_Point_Features_(bnd_polbndp)"></a>Точечный объект: Political Boundary Point Features (bnd polbndp)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | FA001 Administrative Area |
| nam | Name | text | UNK No entry present |
| na2 | Second Name | text | AC Antigua and Barbuda<br> AQ American Samoa<br> AV Anguilla<br> BD Bermuda<br> BF The Bahamas<br> BH Belize<br> CA Canada<br> CJ Cayman Islands<br> CO Colombia<br> CS Costa Rica<br> CU Cuba<br> CW Cook Islands<br> DO Dominica<br> DR Dominican Republic<br> EC Ecuador<br> ES El Salvador<br> FJ Fiji<br> FP French Polynesia<br> GL Greenland<br> GP Guadeloupe<br> HA Haiti<br> HO Honduras<br> IC Iceland<br> JM Jamaica<br> JQ Johnston Atoll<br> KQ Kingman Reef<br> KR Kiribati<br> LQ Palmyra Atoll<br> MH Montserrat<br> MQ Midway Islands<br> MX Mexico<br> NU Nicaragua<br> NZ New Zealand<br> PC Pitcairn Islands<br> RQ Puerto Rico<br> RS Russia<br> SC Saint Kitts and Nevis<br> TK Turks and Caicas Islands<br> TN Tonga<br> US United States<br> VI British Virgin Islands<br> VQ Virgin Islands<br> WF Wallis and Futuna<br> WQ Wake Island<br> WS Samoa<br>etc ... |
| na3 | Classification Name | text | A Asia<br> E Europe<br> N North America<br> S South America<br> U Australian Area |

### <a id=".D0.9B.D0.B8.D0.BD.D0.B5.D0.B9.D0.BD.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_Coastlines_.28bnd_coastl.29"></a><a id="Линейный_объект:_Coastlines_(bnd_coastl)"></a>Линейный объект: Coastlines (bnd coastl)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | FA001 Coastline/Shoreline |
| acc | Accuracy Category | integer | 0 Unknown<br> 1 Accurate<br> 2 Approximate |
| exs | Existence Category | integer | 0 Unknown<br> 1 Definite<br> 44 Approximate/About<br> 55 Unexamined/Unsurveyed |

### <a id=".D0.9B.D0.B8.D0.BD.D0.B5.D0.B9.D0.BD.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_Depth_Contours_.28bnd_depthl.29"></a><a id="Линейный_объект:_Depth_Contours_(bnd_depthl)"></a>Линейный объект: Depth Contours (bnd depthl)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | FA001 Depth Contour |
| crv | Depth Curve or Contour Value (meters) | integer | No value restrictions. |

### <a id=".D0.9B.D0.B8.D0.BD.D0.B5.D0.B9.D0.BD.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_Political_Boundaries_.28bnd_polbndl.29"></a><a id="Линейный_объект:_Political_Boundaries_(bnd_polbndl)"></a>Линейный объект: Political Boundaries (bnd polbndl)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | FA001 Administrative Boundary<br> BA010 Claim Line<br> BE015 Defacto Boundary<br> FA000 International Date Line |
| acc | Accuracy Category | integer | 0 Accurate<br> 1 Approximate |
| bst | Boundary Status Type | integer | 1 Definite<br> 3 In Dispute |
| use | Usage | integer | 23 International<br> 26 Primary/1st Order |

### <a id=".D0.9F.D0.BE.D0.BB.D0.B8.D0.B3.D0.BE.D0.BD.D0.B0.D0.BB.D1.8C.D0.BD.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_Oceans.2FSeas_.28bnd_oceansea.29"></a><a id="Полигональный_объект:_Oceans/Seas_(bnd_oceansea)"></a>Полигональный объект: Oceans/Seas (bnd oceansea)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | FA001 Water (except Inland) |
| nam | Name | text | No value restrictions. |

### <a id=".D0.9F.D0.BE.D0.BB.D0.B8.D0.B3.D0.BE.D0.BD.D0.B0.D0.BB.D1.8C.D0.BD.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_Administrative_Areas_.28bnd_polbnda.29"></a><a id="Полигональный_объект:_Administrative_Areas_(bnd_polbnda)"></a>Полигональный объект: Administrative Areas (bnd polbnda)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | FA001 Administrative Area |
| nam | Name | text | No value restrictions. |
| na2 | Second Name | text | AG Algeria<br> AJ Azerbaijan<br> AL Albania<br> AM Armenia<br> AN Andorra<br> AU Austria<br> BE Belgium<br> BK Bosnia and Herzegovina<br> BO Belarus<br> BU Bulgaria<br> CH China<br> CY Cyprus<br> DA Denmark<br> EG Egypt<br> EI Ireland<br> EN Estonia<br> EZ Czech Republic<br> FI Finland<br> FO Faroe Islands<br> FR France<br> GG Georgia<br> GI Gibraltar<br> GK Guernsey<br> GM Germany<br> GR Greece<br> HR Croatia<br> HU Hungary<br> IM Isle of Man<br> IT Italy<br> JE Jersey<br> KZ Kazakhstan<br> LG Latvia<br> LH Lithuania<br> LO Slovakia<br> LS Liechtenstein<br> LU Luxembourg<br> LY Libya<br> MD Moldova<br> MG Mongolia<br> MK The Former Yugoslav Republic of Macedonia<br> MN Monaco<br> MO Morocco<br> MT Malta<br> MW Montenegro<br> NL Netherlands<br> NO Norway<br> PL Poland<br> PO Portugal<br> RO Romania<br> RS Russia<br> SI Slovenia<br> SM San Marino<br> SP Spain<br> SR Serbia<br> SV Svalbard<br> SW Sweden<br> SZ Switzerland<br> TS Tunisia<br> TU Turkey<br> TX Turkmenistan<br> UK United Kingdom<br> UP Ukraine<br> US United States<br> UZ Uzbekistan<br> VT Vatican City<br>etc ... <br> |
| na3 | Classification Name | text | A Asia<br> E Europe<br> N North America<br> S South America<br> U Australian Area |

### <a id=".D0.A2.D0.B5.D0.BA.D1.81.D1.82.D0.BE.D0.B2.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_Boundaries_.D0.93.D1.80.D1.83.D0.BF.D0.BF.D0.B0_.D1.81.D0.BB.D0.BE.D0.B5.D0.B2_Text_.28bnd_bndtxt.29"></a><a id="Текстовый_объект:_Boundaries_Группа_слоев_Text_(bnd_bndtxt)"></a>Текстовый объект: Boundaries Группа слоев Text (bnd bndtxt)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | FA001 Named Location<br> BA010 Text Description |
| symbol_id | Symbol Identification | integer | No value restrictions. |

## <a id="4._.D0.93.D1.80.D1.83.D0.BF.D0.BF.D0.B0_.D1.81.D0.BB.D0.BE.D0.B5.D0.B2:_Data_Quality_.28dq.29"></a><a id="4._Группа_слоев:_Data_Quality_(dq)"></a>4. Группа слоев: Data Quality (dq)

### <a id=".D0.9B.D0.B8.D0.BD.D0.B5.D0.B9.D0.BD.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_.28dq_dqline.29"></a><a id="Линейный_объект:_(dq_dqline)"></a>Линейный объект: (dq dqline)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| dqline_id | Data Quality Линейный объект: Identifier | integer | No value restrictions. |
| source1 | First Source Sheet or Data ID | text | No value restrictions. |
| source2 | Second Source Sheet or Data ID | text | No value restrictions. |

### <a id=".D0.9F.D0.BE.D0.BB.D0.B8.D0.B3.D0.BE.D0.BD.D0.B0.D0.BB.D1.8C.D0.BD.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_.28dq_dqarea.29"></a><a id="Полигональный_объект:_(dq_dqarea)"></a>Полигональный объект: (dq dqarea)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| source_id | Source Identification Name or Number | text | No value restrictions. |
| comp_date | Map Compilation Date | date and time | No value restrictions. |
| rev_date | Map Revision Date | date and time | No value restrictions. |
| print_date | Map Print Date | date and time | No value restrictions. |
| source_info | General Sheet Information | text | No value restrictions. |
| abs_horiz_acc | Absolute Horizontal Accuracy (meters) | integer | No value restrictions. |
| abs_vert_acc | Absolute Vertical Accuracy (meters) | integer | No value restrictions. |

### <a id=".D0.A2.D0.B5.D0.BA.D1.81.D1.82.D0.BE.D0.B2.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_.28dq_dqtxt.29"></a><a id="Текстовый_объект:_(dq_dqtxt)"></a>Текстовый объект: (dq dqtxt)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | ZD045 Text Description |
| symbol_id | Symbol Identification | integer | No value restrictions. |

## <a id="5._.D0.93.D1.80.D1.83.D0.BF.D0.BF.D0.B0_.D1.81.D0.BB.D0.BE.D0.B5.D0.B2:_Elevation_.28elev.29"></a><a id="5._Группа_слоев:_Elevation_(elev)"></a>5. Группа слоев: Elevation (elev)

### <a id=".D0.A2.D0.BE.D1.87.D0.B5.D1.87.D0.BD.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_Spot_Elevations_.28elev_elevp.29"></a><a id="Точечный_объект:_Spot_Elevations_(elev_elevp)"></a>Точечный объект: Spot Elevations (elev elevp)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | CA030 Spot Elevation<br> CA035 Inland Water Elevation |
| acc | Accuracy Category | integer | 1 Accurate<br> 2 Approximate |
| ela | Elevation Accuracy | integer | 0 Unknown<br> 1 Accurate<br> 2 Approximate |
| zv2 | Highest Z-value (meters) | integer | No value restrictions. |

### <a id=".D0.9B.D0.B8.D0.BD.D0.B5.D0.B9.D0.BD.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_Elevation_Contours_.28elev_contourl.29"></a><a id="Линейный_объект:_Elevation_Contours_(elev_contourl)"></a>Линейный объект: Elevation Contours (elev contourl)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | CA030 Contour Line (Land) |
| hqc | Hypsography Portrayal Category | integer | 0 Unknown<br> 2 Intermediate<br> 6 Depression Intermediate<br> 12 Intermediate Approximate<br> 13 Supplementary Approximate<br> 19 Carrying Contour (coincident contours)<br> 21 Supplementary<br> 22 Supplemental Depression<br> 23 Supplemental Depression Approximate |
| zv2 | Highest Z-value (meters) | integer | No value restrictions. |

## <a id="6._.D0.93.D1.80.D1.83.D0.BF.D0.BF.D0.B0_.D1.81.D0.BB.D0.BE.D0.B5.D0.B2:_Hydrography_.28hydro.29"></a><a id="6._Группа_слоев:_Hydrography_(hydro)"></a>6. Группа слоев: Hydrography (hydro)

### <a id=".D0.A2.D0.BE.D1.87.D0.B5.D1.87.D0.BD.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_Danger_Point_Features_.28hydro_dangerp.29"></a><a id="Точечный_объект:_Danger_Point_Features_(hydro_dangerp)"></a>Точечный объект: Danger Point Features (hydro dangerp)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | BD130 Rock<br> BD180 Wreck |

### <a id=".D0.A2.D0.BE.D1.87.D0.B5.D1.87.D0.BD.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_Miscellaneous_Point_Features_.28hydro_miscp.29"></a><a id="Точечный_объект:_Miscellaneous_Point_Features_(hydro_miscp)"></a>Точечный объект: Miscellaneous Point Features (hydro miscp)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | BD130 Island<br> BD180 Rapids<br> BA030 Spring/Water-Hole<br> BH120 Waterfall<br> BH170 Dam/Weir<br> BH180 Lock<br> BI020 Sluice Gate |

### <a id=".D0.9B.D0.B8.D0.BD.D0.B5.D0.B9.D0.BD.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_Aqueducts.2FCanals.2FFlumes.2FPenstocks_.28hydro_aquecanl.29"></a><a id="Линейный_объект:_Aqueducts/Canals/Flumes/Penstocks_(hydro_aquecanl)"></a>Линейный объект: Aqueducts/Canals/Flumes/Penstocks (hydro aquecanl)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | BD130 Inland Water |
| exs | Existence Category | integer | 1 Definite<br> 5 Under Construction |
| loc | Location Category | integer | 0 Unknown<br> 4 Below Surface/Submerged/Underground<br> 8 On Ground Surface |
| nam | Name | text | UNK No entry present |

### <a id=".D0.9B.D0.B8.D0.BD.D0.B5.D0.B9.D0.BD.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_Water_Courses_.28hydro_watrcrsl.29"></a><a id="Линейный_объект:_Water_Courses_(hydro_watrcrsl)"></a>Линейный объект: Water Courses (hydro watrcrsl)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | BD130 River/Stream |
| hyc | Hydrological Category | integer | 6 Non-Perennial/Intermittent/Fluctuating<br> 8 Perennial/Permanent |
| nam | Name | text | UNK No entry present |

### <a id=".D0.9F.D0.BE.D0.BB.D0.B8.D0.B3.D0.BE.D0.BD.D0.B0.D0.BB.D1.8C.D0.BD.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_Inland_Water_Areas_.28hydro_inwatera.29"></a><a id="Полигональный_объект:_Inland_Water_Areas_(hydro_inwatera)"></a>Полигональный объект: Inland Water Areas (hydro inwatera)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | BH090 Land Subject to Inundation<br> BH000 Inland Water |
| hyc | Hydrological Category | integer | 6 Non-Perennial/Intermittent/Fluctuating<br> 8 Perennial/Permanent |
| nam | Name | text | UNK No entry present |

### <a id=".D0.A2.D0.B5.D0.BA.D1.81.D1.82.D0.BE.D0.B2.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_Hydrography_.D0.93.D1.80.D1.83.D0.BF.D0.BF.D0.B0_.D1.81.D0.BB.D0.BE.D0.B5.D0.B2_Text_.28hydro_hydrotxt.29"></a><a id="Текстовый_объект:_Hydrography_Группа_слоев_Text_(hydro_hydrotxt)"></a>Текстовый объект: Hydrography Группа слоев Text (hydro hydrotxt)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | BD130 Named Location<br> BD180 Text Description |
| symbol_id | Symbol Identification | integer | No value restrictions. |

## <a id="7._.D0.93.D1.80.D1.83.D0.BF.D0.BF.D0.B0_.D1.81.D0.BB.D0.BE.D0.B5.D0.B2:_Industry_.28ind.29"></a><a id="7._Группа_слоев:_Industry_(ind)"></a>7. Группа слоев: Industry (ind)

### <a id=".D0.A2.D0.BE.D1.87.D0.B5.D1.87.D0.BD.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_Extraction_Point_Features_.28ind_extractp.29"></a><a id="Точечный_объект:_Extraction_Point_Features_(ind_extractp)"></a>Точечный объект: Extraction Point Features (ind extractp)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | AA010 Mine/Quarry<br> AA050 Well<br> AA052 Oil/Gas Field |
| txt | Text Attribute | text | No value restrictions. |

### <a id=".D0.A2.D0.BE.D1.87.D0.B5.D1.87.D0.BD.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_Miscellaneous_Industry_Point_Features_.28ind_misindp.29"></a><a id="Точечный_объект:_Miscellaneous_Industry_Point_Features_(ind_misindp)"></a>Точечный объект: Miscellaneous Industry Point Features (ind misindp)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | AA010 Processing Plant/Treatment Plant<br> AA050 Oil/Gas Facilities |
| txt | Text Attribute | text | No value restrictions. |

### <a id=".D0.A2.D0.BE.D1.87.D0.B5.D1.87.D0.BD.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_Storage_Point_Features_.28ind_storagep.29"></a><a id="Точечный_объект:_Storage_Point_Features_(ind_storagep)"></a>Точечный объект: Storage Point Features (ind storagep)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | AA010 Depot (Storage)<br> AA050 Tank<br> AA052 Water Tower |
| txt | Text Attribute | text | No value restrictions. |

### <a id=".D0.9F.D0.BE.D0.BB.D0.B8.D0.B3.D0.BE.D0.BD.D0.B0.D0.BB.D1.8C.D0.BD.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_Extraction_Areas_.28ind_extracta.29"></a><a id="Полигональный_объект:_Extraction_Areas_(ind_extracta)"></a>Полигональный объект: Extraction Areas (ind extracta)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | AA010 Mine/Quarry<br> AA050 Oil/Gas Field<br> AA052 Salt Evaporator |
| min | Mining Category | integer | 0 Unknown<br> 999 Other |

### <a id=".D0.A2.D0.B5.D0.BA.D1.81.D1.82.D0.BE.D0.B2.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_Industry_.D0.93.D1.80.D1.83.D0.BF.D0.BF.D0.B0_.D1.81.D0.BB.D0.BE.D0.B5.D0.B2_Text_.28ind_indtxt.29"></a><a id="Текстовый_объект:_Industry_Группа_слоев_Text_(ind_indtxt)"></a>Текстовый объект: Industry Группа слоев Text (ind indtxt)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | AA010 Named Location<br> AA050 Text Description |
| symbol_id | Symbol Identification | integer | No value restrictions. |

## <a id="8._.D0.93.D1.80.D1.83.D0.BF.D0.BF.D0.B0_.D1.81.D0.BB.D0.BE.D0.B5.D0.B2:_Physiography_.28phys.29"></a><a id="8._Группа_слоев:_Physiography_(phys)"></a>8. Группа слоев: Physiography (phys)

### <a id=".D0.9F.D0.BE.D0.BB.D0.B8.D0.B3.D0.BE.D0.BD.D0.B0.D0.BB.D1.8C.D0.BD.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_Ground_Surface_Areas_.28phys_grounda.29"></a><a id="Полигональный_объект:_Ground_Surface_Areas_(phys_grounda)"></a>Полигональный объект: Ground Surface Areas (phys grounda)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | DA010 Ground Surface Element |
| smc | Surface Material Category | integer | 0 Unknown<br> 52 Lava<br> 88 Sand<br> 119 Distorted Surface |
| swc | Soil Wetness Condition | integer | 0 Unknown<br> 3 Wet |

### <a id=".D0.9F.D0.BE.D0.BB.D0.B8.D0.B3.D0.BE.D0.BD.D0.B0.D0.BB.D1.8C.D0.BD.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_Snow.2FIce_Fields_and_Glaciers_.28phys_landicea.29"></a><a id="Полигональный_объект:_Snow/Ice_Fields_and_Glaciers_(phys_landicea)"></a>Полигональный объект: Snow/Ice Fields and Glaciers (phys landicea)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | DA010 Snow Field/Ice Field |

### <a id=".D0.9F.D0.BE.D0.BB.D0.B8.D0.B3.D0.BE.D0.BD.D0.B0.D0.BB.D1.8C.D0.BD.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_Sea_Ice_Areas_.28phys_seaicea.29"></a><a id="Полигональный_объект:_Sea_Ice_Areas_(phys_seaicea)"></a>Полигональный объект: Sea Ice Areas (phys seaicea)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | BJ070 Pack Ice<br> BJ080 Polar Ice |
| nam | Name | text | UNK No entry present |

### <a id=".D0.A2.D0.B5.D0.BA.D1.81.D1.82.D0.BE.D0.B2.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_Physiography_.D0.93.D1.80.D1.83.D0.BF.D0.BF.D0.B0_.D1.81.D0.BB.D0.BE.D0.B5.D0.B2_Text_.28phys_phystxt.29"></a><a id="Текстовый_объект:_Physiography_Группа_слоев_Text_(phys_phystxt)"></a>Текстовый объект: Physiography Группа слоев Text (phys phystxt)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | DA010 Named Location<br> BJ100 Text Description |
| symbol_id | Symbol Identification | integer | No value restrictions. |

## <a id="9._.D0.93.D1.80.D1.83.D0.BF.D0.BF.D0.B0_.D1.81.D0.BB.D0.BE.D0.B5.D0.B2:_Population_.28pop.29"></a><a id="9._Группа_слоев:_Population_(pop)"></a>9. Группа слоев: Population (pop)

### <a id=".D0.A2.D0.BE.D1.87.D0.B5.D1.87.D0.BD.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_Miscellaneous_Population_Points_.28pop_mispopp.29"></a><a id="Точечный_объект:_Miscellaneous_Population_Points_(pop_mispopp)"></a>Точечный объект: Miscellaneous Population Points (pop mispopp)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | AI030 Camp<br> AK160 Stadium/Amphitheatre<br> AL015 Building<br> AL105 Settlement<br> AL130 Monument<br> AL135 Native Settlement<br> AL200 Ruins<br> BC050 Lighthouse<br> SU001 Military Base |
| nam | Name | text | No value restrictions. |
| txt | Text Attribute | text | UNK No entry present |

### <a id=".D0.9F.D0.BE.D0.BB.D0.B8.D0.B3.D0.BE.D0.BD.D0.B0.D0.BB.D1.8C.D0.BD.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_Built-Up_Areas_.28pop_builtupa.29"></a><a id="Полигональный_объект:_Built-Up_Areas_(pop_builtupa)"></a>Полигональный объект: Built-Up Areas (pop builtupa)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | AI030 Built-Up Area |
| nam | Name | text | UNK No entry present |

### <a id=".D0.9F.D0.BE.D0.BB.D0.B8.D0.B3.D0.BE.D0.BD.D0.B0.D0.BB.D1.8C.D0.BD.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_Miscellaneous_Population_Areas_.28pop_mispopa.29"></a><a id="Полигональный_объект:_Miscellaneous_Population_Areas_(pop_mispopa)"></a>Полигональный объект: Miscellaneous Population Areas (pop mispopa)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | AI030 Race Track |
| nam | Name | text | No value restrictions. |
| txt | Text Attribute | text | No value restrictions. |

### <a id=".D0.A2.D0.B5.D0.BA.D1.81.D1.82.D0.BE.D0.B2.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_Population_.D0.93.D1.80.D1.83.D0.BF.D0.BF.D0.B0_.D1.81.D0.BB.D0.BE.D0.B5.D0.B2_Text_.28pop_poptxt.29"></a><a id="Текстовый_объект:_Population_Группа_слоев_Text_(pop_poptxt)"></a>Текстовый объект: Population Группа слоев Text (pop poptxt)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | AI030 Named Location |
| symbol_id | Symbol Identification | integer | No value restrictions. |

## <a id="10._.D0.93.D1.80.D1.83.D0.BF.D0.BF.D0.B0_.D1.81.D0.BB.D0.BE.D0.B5.D0.B2:_Transportation_.28trans.29"></a><a id="10._Группа_слоев:_Transportation_(trans)"></a>10. Группа слоев: Transportation (trans)

### <a id=".D0.A2.D0.BE.D1.87.D0.B5.D1.87.D0.BD.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_Airport_Facilities_Points_.28trans_aerofacp.29"></a><a id="Точечный_объект:_Airport_Facilities_Points_(trans_aerofacp)"></a>Точечный объект: Airport Facilities Points (trans aerofacp)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | GB005 Airport/Airfield |
| iko | ICAO Designator | text | No value restrictions. |
| nam | Name | text | No value restrictions. |
| na3 | Name | text | No value restrictions. |
| use | Usage | integer | 8 Military<br> 22 Joint Military/Civilian<br> 49 Civilian/Public<br> 999 Other |
| zv3 | Airfield/Aerodrome Elevation (meters) | integer | No value restrictions. |

### <a id=".D0.A2.D0.BE.D1.87.D0.B5.D1.87.D0.BD.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_Railroad_Yard_Points_.28trans_rryardp.29"></a><a id="Точечный_объект:_Railroad_Yard_Points_(trans_rryardp)"></a>Точечный объект: Railroad Yard Points (trans rryardp)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | GB005 Railroad Yard/Marshalling Yard |

### <a id=".D0.A2.D0.BE.D1.87.D0.B5.D1.87.D0.BD.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_Transportation_Structures_Points_.28trans_transtrc.29"></a><a id="Точечный_объект:_Transportation_Structures_Points_(trans_transtrc)"></a>Точечный объект: Transportation Structures Points (trans transtrc)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | GB005 Bridge/Overpass/Viaduct |
| tuc | Transportation Use Category | integer | 4 Road |
| cnd_id | Connected Node Primitive ID | integer | No value restrictions. |

### <a id=".D0.9B.D0.B8.D0.BD.D0.B5.D0.B9.D0.BD.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_Miscellaneous_Transportation_.D0.9B.D0.B8.D0.BD.D0.B5.D0.B9.D0.BD.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:s_.28trans_mistranl.29"></a><a id="Линейный_объект:_Miscellaneous_Transportation_Линейный_объект:s_(trans_mistranl)"></a>Линейный объект: Miscellaneous Transportation Линейный объект:s (trans mistranl)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | GB005 Aerial Cableway Lines/Ski Lift Line<br> AN060 Pier/Wharf/Quay |

### <a id=".D0.9B.D0.B8.D0.BD.D0.B5.D0.B9.D0.BD.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_Railroads_.28trans_railrdl.29"></a><a id="Линейный_объект:_Railroads_(trans_railrdl)"></a>Линейный объект: Railroads (trans railrdl)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | GB005 Railroad |
| exs | Existence Category | integer | 5 Under Construction<br> 28 Operational<br> 55 Unexamined/Unsurveyed<br> 59 Not Usable |
| fco | Feature Configuration | integer | 0 Unknown<br> 2 Multiple<br> 3 Single |
| rrc | Railroad Categories | integer | 0 Unknown |

### <a id=".D0.9B.D0.B8.D0.BD.D0.B5.D0.B9.D0.BD.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_Roads_.28trans_roadl.29"></a><a id="Линейный_объект:_Roads_(trans_roadl)"></a>Линейный объект: Roads (trans roadl)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | GB005 Road |
| acc | Accuracy Category | integer | 1 Accurate<br> 2 Approximate |
| exs | Existence Category | integer | 5 Doubtful<br> 28 Under Construction<br> 55 Operational<br> 59 Unexamined/Unsurveyed |
| med | Median Category | integer | 0 Unknown<br> 1 With Median<br> 2 Without Median |
| rtt | Route Intended Use | integer | 0 Unknown<br> 14 Primary Route<br> 15 Secondary Route |

### <a id=".D0.9B.D0.B8.D0.BD.D0.B5.D0.B9.D0.BD.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_Trails_and_Tracks_.28trans_traill.29"></a><a id="Линейный_объект:_Trails_and_Tracks_(trans_traill)"></a>Линейный объект: Trails and Tracks (trans traill)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | GB005 Trail |
| exs | Existence Category | integer | 5 Doubtful<br> 28 Operational |

### <a id=".D0.9B.D0.B8.D0.BD.D0.B5.D0.B9.D0.BD.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_Transportation_Structures_Lines_.28trans_transtrl.29"></a><a id="Линейный_объект:_Transportation_Structures_Lines_(trans_transtrl)"></a>Линейный объект: Transportation Structures Lines (trans transtrl)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | GB005 Bridge/Overpass/Viaduct<br> AN060 Causeway<br> AQ040 Ferry Crossing<br> AQ010 Tunnel |
| tuc | Transportation Use Category | integer | 4 Railroad<br> 3 Road |

### <a id=".D0.A2.D0.B5.D0.BA.D1.81.D1.82.D0.BE.D0.B2.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_Transportation_.D0.93.D1.80.D1.83.D0.BF.D0.BF.D0.B0_.D1.81.D0.BB.D0.BE.D0.B5.D0.B2_Text_.28trans_transtxt.29"></a><a id="Текстовый_объект:_Transportation_Группа_слоев_Text_(trans_transtxt)"></a>Текстовый объект: Transportation Группа слоев Text (trans transtxt)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | GB005 Named Location<br> AN060 Text Description |
| symbol_id | Symbol Identification | integer | No value restrictions. |

## <a id="11._.D0.93.D1.80.D1.83.D0.BF.D0.BF.D0.B0_.D1.81.D0.BB.D0.BE.D0.B5.D0.B2:_Utilities_.28util.29"></a><a id="11._Группа_слоев:_Utilities_(util)"></a>11. Группа слоев: Utilities (util)

### <a id=".D0.A2.D0.BE.D1.87.D0.B5.D1.87.D0.BD.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_Utility_Point_Features_.28util_utilp.29"></a><a id="Точечный_объект:_Utility_Point_Features_(util_utilp)"></a>Точечный объект: Utility Point Features (util utilp)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | AD010 Power Plant<br> AD030 Substation/Transformer Yard<br> AQ116 Pumping Station<br> AT050 Communication Building |
| txt | Text Attribute | text | No value restrictions. |

### <a id=".D0.9B.D0.B8.D0.BD.D0.B5.D0.B9.D0.BD.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_Pipelines_.28util_pipel.29"></a><a id="Линейный_объект:_Pipelines_(util_pipel)"></a>Линейный объект: Pipelines (util pipel)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | AD010 Pipeline/Pipe |
| loc | Location Category | integer | 4 Below Surface/Submerged/Underground<br> 8 On Ground Surface |

### <a id=".D0.9B.D0.B8.D0.BD.D0.B5.D0.B9.D0.BD.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_Power_Transmission.2FTelephone.2FTelegraph_Lines_.28util_utill.29"></a><a id="Линейный_объект:_Power_Transmission/Telephone/Telegraph_Lines_(util_utill)"></a>Линейный объект: Power Transmission/Telephone/Telegraph Lines (util utill)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | AD010 Power Transmission Line<br> AD030 Telephone Line/Telegraph Line |

### <a id=".D0.9B.D0.B8.D0.BD.D0.B5.D0.B9.D0.BD.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_Utilities_Data_Quality_.D0.9B.D0.B8.D0.BD.D0.B5.D0.B9.D0.BD.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_Table_.28util_dqline.29"></a><a id="Линейный_объект:_Utilities_Data_Quality_Линейный_объект:_Table_(util_dqline)"></a>Линейный объект: Utilities Data Quality Линейный объект: Table (util dqline)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| dqdescr_id | dq Description Related Row Identifier | integer | No value restrictions. |
| feature_class | Feature Class | text | No value restrictions. |
| f_code | FACC Feature Code | text | AD010 Pipeline/Pipe<br> AD030 Power Transmission Line |

### <a id=".D0.A2.D0.B5.D0.BA.D1.81.D1.82.D0.BE.D0.B2.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_Utilities_.D0.93.D1.80.D1.83.D0.BF.D0.BF.D0.B0_.D1.81.D0.BB.D0.BE.D0.B5.D0.B2_Text_.28util_utiltxt.29"></a><a id="Текстовый_объект:_Utilities_Группа_слоев_Text_(util_utiltxt)"></a>Текстовый объект: Utilities Группа слоев Text (util utiltxt)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | AD010 Named Location<br> AD030 Text Description |
| symbol_id | Symbol Identification | integer | No value restrictions. |

## <a id="12._.D0.93.D1.80.D1.83.D0.BF.D0.BF.D0.B0_.D1.81.D0.BB.D0.BE.D0.B5.D0.B2:_Vegetation_.28veg.29"></a><a id="12._Группа_слоев:_Vegetation_(veg)"></a>12. Группа слоев: Vegetation (veg)

### <a id=".D0.9F.D0.BE.D0.BB.D0.B8.D0.B3.D0.BE.D0.BD.D0.B0.D0.BB.D1.8C.D0.BD.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_Croplands_.28veg_cropa.29"></a><a id="Полигональный_объект:_Croplands_(veg_cropa)"></a>Полигональный объект: Croplands (veg cropa)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | EA010 Cropland |
| ftc | Farming Type Category | integer | 0 Unknown |
| veg | Vegetation Characteristics | integer | 0 Unknown<br> 1 Dry Crops<br> 999 Other |

### <a id=".D0.9F.D0.BE.D0.BB.D0.B8.D0.B3.D0.BE.D0.BD.D0.B0.D0.BB.D1.8C.D0.BD.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_Grasslands_.28veg_grassa.29"></a><a id="Полигональный_объект:_Grasslands_(veg_grassa)"></a>Полигональный объект: Grasslands (veg grassa)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | EB010 Grassland<br> EB020 Scrub/Brush |
| dmb | Density Measure (Brush/Undergrowth) | integer | 0 Unknown |

### <a id=".D0.9F.D0.BE.D0.BB.D0.B8.D0.B3.D0.BE.D0.BD.D0.B0.D0.BB.D1.8C.D0.BD.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_Marshs.2FSwamps_.28veg_swampa.29"></a><a id="Полигональный_объект:_Marshs/Swamps_(veg_swampa)"></a>Полигональный объект: Marshs/Swamps (veg swampa)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | BH015 Bog<br> BH095 Marsh/Swamp |
| veg | Vegetation Characteristics | integer | 0 Unknown |

### <a id=".D0.9F.D0.BE.D0.BB.D0.B8.D0.B3.D0.BE.D0.BD.D0.B0.D0.BB.D1.8C.D0.BD.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_Trees_.28veg_treesa.29"></a><a id="Полигональный_объект:_Trees_(veg_treesa)"></a>Полигональный объект: Trees (veg treesa)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | EA010 Trees |
| dmt | Density Measure (% Tree/Canopy Cover) | integer | 0 Unknown |
| exs | Existence Category | integer | 0 Unknown |
| nam | Name | text | UNK No entry present |
| pht | Predominant Height (meters) | integer | 0 Unknown |
| veg | Vegetation Characteristics | integer | 24 Deciduous<br> 25 Evergreen<br> 50 Mixed Trees |

### <a id=".D0.9F.D0.BE.D0.BB.D0.B8.D0.B3.D0.BE.D0.BD.D0.B0.D0.BB.D1.8C.D0.BD.D1.8B.D0.B9_.D0.BE.D0.B1.D1.8A.D0.B5.D0.BA.D1.82:_Tundra_.28veg_tundraa.29"></a><a id="Полигональный_объект:_Tundra_(veg_tundraa)"></a>Полигональный объект: Tundra (veg tundraa)

| Имя поля | Описание | Тип | Возможные значения |
| --- | --- | --- | --- |
| f_code | FACC Feature Code | text | EA010 Tundra |
