---
title: 'Ортокоррекция космических снимков с использованием RPC'
ann: 'Теоретические основы процесса ортокоррекции данных дистанционного зондирования'
created: 2012-01-29
authors:
  - name: 'Дмитрий Барышников'
    url: 'http://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=8649'
forumThread: 9910
---

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Введение](#Введение)
  - [1.1 Определение](#Определение)
- [2 Необходимые данные](#Необходимые_данные)
  - [2.1 Космические снимки](#Космические_снимки)
    - [2.1.1 GeoEye](#GeoEye)
    - [2.1.2 DigitalGlobe](#DigitalGlobe)
  - [2.2 Данные RPC](#Данные_RPC)
  - [2.3 Информация о рельефе](#Информация_о_рельефе)
- [3 Литература](#Литература)
- [4 Ссылки](#Ссылки)

## <a id="Введение"></a>Введение

Эта статья излагает основы теории ортокоррекции космических снимков видимого диапазона электромагнитных волн полученных с космических аппаратов (КА) высокого (2 - 1 м) и сверхвысокого (лучше 1 м) разрешения на местности. Наиболее известными представителями этого класса КА являются: Ikonos, QuickBird, GeoEye-1, WorldView-1, WorldView-2.

### <a id="Определение"></a>Определение

Начнем с определения, что же такое ортокоррекция.\
**Ортотрансформирование (ортокоррекция)** изображения (снимка) – математически строгое преобразование исходного изображения (снимка) в ортогональную проекцию и устранение искажений, вызванных рельефом, условиями съемки и типом камеры.<sup id="cite_ref-ортокоррекция_1-0" class="reference"><a href="#cite_note-ортокоррекция-1">&#91;1&#93;</a></sup>

Иногда употребляют термин **орторектификация**, который по сути является англоизмом термина **orthorectification**.\
На самом деле **orthorectification** — ОИ ортотрансформирование, ортоисправление ортокоррекция (orthocorrection) с трансформированием изображения в заданную проекцию<sup id="cite_ref-orthorectification_2-0" class="reference"><a href="#cite_note-orthorectification-2">&#91;2&#93;</a></sup>

Существует еще и такое определение. **Ортотрансформирование, орторектификация** (orthorectification, ortho-transformation, orthofototransformation) — устранение на изображении геометрических искажений, вызванных рельефом, для создания ортофото-снимков, ортофотокарт, ортофотопланов и др. ортотрансформированных (орторектифицированных) изображений и продуктов<sup id="cite_ref-орторектификация_3-0" class="reference"><a href="#cite_note-орторектификация-3">&#91;3&#93;</a></sup>.

Что такое ортотрансформация? Это процесс геометрической коррекции изображений, при котором устраняются перспективные искажения, развороты, искажения вызванные дисторсией объектива и другие. Изображение при этом приводится к плановой проекции, то есть такой, при которой каждая точка местности наблюдается строго вертикально, в надир. Чтобы выполнить такое преобразование необходимо устранить искажения, вызванные рельефом. Следовательно, для трансформации нужна модель рельефа, нужно знать высоту местности для каждой точки снимка.<sup id="cite_ref-Ортотрансформирование_4-0" class="reference"><a href="#cite_note-Ортотрансформирование-4">&#91;4&#93;</a></sup>

<div class="thumb tright"><div class="thumbinner" style="width:202px;"><a href="/images/wiki/ortho-rpc/Pixel_redistribution_ortho.png" class="image"><img alt="" src="/images/wiki/ortho-rpc/Pixel_redistribution_ortho.png" decoding="async" width="200" height="216" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/ortho-rpc/Pixel_redistribution_ortho.png" class="internal" title="Увеличить"></a></div>Перераспределение пикселов на изображении в результате ортокоррекции</div></div></div>

Почему нужно выполнять ортокоррекцию космических снимков, ведь КА осуществляют съемку с очень большой высоты (сотни километров) и искажения минимальны? Дело в том, что КА не может все время снимать в надир, иначе пришлось бы ждать очень большое время когда он пройдет над заданной точкой, ведь захват аппаратуры наблюдения не превышает 20 км, а продолжительность полного покрытия межвиткового интервала полосами захвата более 100 дней. Для устранения этого недостатка КА "доворачивают" и большинство кадров получаются перспективными. Следует заметить, что углы съемки могут достигать 45 градусов, и при такой высоте это приводит к значительным искажениям.

Зачем проводить ортокоррекцию космических снимков, если все и так на изображении можно различить, а в результате дополнительных операций качество ухудшится? Если целью стоит только выявление фактов по изображению и никаких требований к точности позиционирования, измерению длин и площадей не предъявляется, то проводить ортокоррекцию вовсе не обязательно. Но если нужны измерительные и позиционные свойства изображения, а также если необходимо точное совмещение разновременных изображений (или даже стыковка перекрывающихся включений), то ортокоррекция крайне рекомендуется.

## <a id="Необходимые_данные"></a>Необходимые данные

Для проведения ортокоррекции космического снимка необходимо:

- Космический снимок в одном из форматов поставки (обычно GeoTIFF)
- Данные RPC к снимку
- Информация о рельефе в виде DEM (Digital Elevation Model)

### <a id="Космические_снимки"></a>Космические снимки

Рассмотрим подробнее комплекты поставки основных компаний рынка детальной космической съемки: GeoEye и DigitalGlobe (образы продукции собраны на отдельной странице).

#### <a id="GeoEye"></a>GeoEye

Продуктовая линейка GeoEye включает в себя<sup id="cite_ref-GeoEye_products_5-0" class="reference"><a href="#cite_note-GeoEye_products-5">&#91;5&#93;</a></sup>:

- Geo
- GeoProfessional
- GeoStereo

Подробнее о продуктах компании можно почитать скачав брошюру [Product Guide](http://geoeye.com/CorpSite/products-and-services/imagery-collection/satellite-imagery-products/Product_Guide.aspx) (требует регистрацию, но потом дает прямую ссылку).

Нас в первую очередь интересует продукт **Geo** - который представляет набор данных подготовленный к ортокоррекции (он же самый дешевый).

Комплект поставки продукции GeoEye включает в себя (на примере [Transportation GeoEye-1 Sample](http://geoeyemediaportal.s3.amazonaws.com/assets/images/ChannelPartnerPortal/Samples/GE-1_Transportation.zip)):

```
GeoEye_logo.tif
po_344780_aoi.dbf
po_344780_aoi.prj
po_344780_aoi.shp
po_344780_aoi.shx
po_344780_component.dbf
po_344780_component.prj
po_344780_component.shp
po_344780_component.shx
po_344780_image.dbf
po_344780_image.prj
po_344780_image.shp
po_344780_image.shx
po_344780_metadata.txt
po_344780_rgb_0000000.hdr
po_344780_rgb_0000000.tfw
po_344780_rgb_0000000.tif
po_344780_rgb_0000000_ovr.jgw
po_344780_rgb_0000000_ovr.jpg
po_344780_rgb_0000000_rpc.txt
SingleOrganization_license.txt
```

Как можно заметить все файлы начинаются на **po_344780** - это номер заказа по которому подготовлен это рабочий набор.

В комплекте поставки имеются три shape-файла (район заказа, проекции изображений), текстовый файл метаданных, собственно изображение в формате GeoTIFF, уменьшенное изображение в формате JPEG с привязкой и файл с RPC данными. Следует отметить, что программное обеспечение воспринимает изображение не как один файл в формате GeoTIFF, а как набор из файлов, в который входят, для нашего случая, еще и файлы с расширением hdr, tfw, \_rpc.txt.

Аналогичный состав имеет комплект поставки материалов съемки с КА Ikonos.

А вот комплект поставки с третьего КА компании - OrbView-3, который стал свободно доступен (подробнее можно почитать на странице [описания каталога данных OrbView-3](/qa/orbview3/ "Каталог данных OrbView-3")), имеет ряд нюансов.

Комплект поставки продукции GeoEye с КА OrbView-3 включает в себя (на примере [территории в Белоруссии](/data/orbview-3/samples/rb/3v050909p0000897861a520004700712m_001631680.zip)):

```
3v050909p0000897861a520004700712m_001631680.att
3v050909p0000897861a520004700712m_001631680.dbf
3v050909p0000897861a520004700712m_001631680.eph
3v050909p0000897861a520004700712m_001631680.jgw
3v050909p0000897861a520004700712m_001631680.jpg
3v050909p0000897861a520004700712m_001631680.prj
3v050909p0000897861a520004700712m_001631680.pvl
3v050909p0000897861a520004700712m_001631680.shp
3v050909p0000897861a520004700712m_001631680.shx
3v050909p0000897861a520004700712m_001631680.tif
3v050909p0000897861a520004700712m_001631680_aoi.dbf
3v050909p0000897861a520004700712m_001631680_aoi.prj
3v050909p0000897861a520004700712m_001631680_aoi.shp
3v050909p0000897861a520004700712m_001631680_aoi.shx
3v050909p0000897861a520004700712m_001631680_rpc.txt
3v050909p0000897861a520004700712m_001631680_src.dbf
3v050909p0000897861a520004700712m_001631680_src.prj
3v050909p0000897861a520004700712m_001631680_src.shp
3v050909p0000897861a520004700712m_001631680_src.shx
unrestricted_license.txt
```

Как видим названия файлов также имеют общую часть **3v050909p0000897861a520004700712m_001631680** - здесь мы видим дату съемки 050909 (2005-09-09T09:32:38.745600Z), номер в каталоге и уровень обработки 897861a (89786 и 1А), номер заказа 001631680 (OPS001631680). А вот состав файлов отличается. Но главное отличие, что поставляемые TIFF файлы не имеют географической привязки и описания СК, внедренные в файл.

Для ортокоррекции таких файлов необходима предварительная подготовка (см. например, [Ортокоррекция космических снимков в wxGIS](/qa/ortho-wxgis/ "Ортокоррекция космических снимков в wxGIS") и [Ортокоррекция данных OrbView-3 с помощью GDAL](/qa/orbview3-ortho-gdal/ "Ортокоррекция данных OrbView-3 с помощью GDAL"))

#### <a id="DigitalGlobe"></a>DigitalGlobe

Продуктовая линейка DigitalGlobe включает в себя<sup id="cite_ref-DigitalGlobe_products_6-0" class="reference"><a href="#cite_note-DigitalGlobe_products-6">&#91;6&#93;</a></sup>:

- [Basic Imagery](http://www.digitalglobe.com/downloads/BasicImagery-DS-BASIC-Web.pdf)
- [Standard Imagery](http://www.digitalglobe.com/downloads/StandardImagery-DS-STAND-Web.pdf)
- [Stereo Imagery](http://www.digitalglobe.com/downloads/Stereo-DS-STER-Web.pdf)
- [Advanced Ortho Series](http://www.digitalglobe.com/downloads/AdvancedOrtho-DS-AOS-Web.pdf)

В продуктовой линейке нас интересует продукты Basic Imagery и Standard Imagery. Рассмотрим продукт Standard Imagery. Комплект поставки продукции DigitalGlobe включает в себя (на примере [QuickBird: Ortho ready standard Bundle 16bit](http://www.digitalglobe.com/downloads/product_samples/ortho/Ortho_Ready_Stnd_Bundle_16bit.zip)):

```
|-005554608030_01
| |-005554608030_01_P001_MUL
| | |-05JUL04180116-M2AS-005554608030_01_P001-BROWSE.JPG
| | |-05JUL04180116-M2AS-005554608030_01_P001.IMD
| | |-05JUL04180116-M2AS-005554608030_01_P001.RPB
| | |-05JUL04180116-M2AS-005554608030_01_P001.TIF
| | |-05JUL04180116-M2AS-005554608030_01_P001.TIL
| | |-05JUL04180116-M2AS-005554608030_01_P001.XML
| | |-05JUL04180116-M2AS-005554608030_01_P001_README.TXT
| | |-DEMONSTRATION.TXT
| |-005554608030_01_P001_PAN
| | |-05JUL04180116-P2AS-005554608030_01_P001-BROWSE.JPG
| | |-05JUL04180116-P2AS-005554608030_01_P001.IMD
| | |-05JUL04180116-P2AS-005554608030_01_P001.RPB
| | |-05JUL04180116-P2AS-005554608030_01_P001.TIF
| | |-05JUL04180116-P2AS-005554608030_01_P001.TIL
| | |-05JUL04180116-P2AS-005554608030_01_P001.XML
| | |-05JUL04180116-P2AS-005554608030_01_P001_README.TXT
| | |-DEMONSTRATION.TXT
| |-GIS_FILES
| | |-005554608030_01_ORDER_SHAPE.dbf
| | |-005554608030_01_ORDER_SHAPE.shp
| | |-005554608030_01_ORDER_SHAPE.shx
| | |-005554608030_01_PRODUCT_SHAPE.dbf
| | |-005554608030_01_PRODUCT_SHAPE.shp
| | |-005554608030_01_PRODUCT_SHAPE.shx
| | |-005554608030_01_STRIP_SHAPE.dbf
| | |-005554608030_01_STRIP_SHAPE.shp
| | |-005554608030_01_STRIP_SHAPE.shx
| | |-005554608030_01_TILE_SHAPE.dbf
| | |-005554608030_01_TILE_SHAPE.shp
| | |-005554608030_01_TILE_SHAPE.shx
| |-005554608030_01_LAYOUT.JPG
| |-005554608030_01_README.TXT
| |-005554608030_01_README.XML
|-005554608030_01.MAN
|-005554608030_01_EOT.TXT
```

Как можно видеть структура папок и файлов в поставке с КА QuickBird отличаются от продуктов компании GeoEye.

В данном продукте имеются как панхроматический, так и мультиспектральный снимок. Панхроматический имеет размер пиксела 0,6 метра, а мультиспектральный - 2,4 метра. Каждый из снимков лежит в соответствующей папке 005554608030_01_P001_PAN и 005554608030_01_P001_MUL.

Посмотрим, какие данные составляют снимок:

- файл, который оканчивается на -BROWSE.JPG, представляет собой уменьшенную копию изображения
- файлы с расширениями IMD (image metadata), XML, \_README.TXT содержат метаданные изображения
- файл с расширением RPB содержит RPC данные
- файл с расширением TIF - это само изображение
- файл с расширением TIL содержит в себе схему нарезки на тайлы.

Следует обратить внимание, что если изображение разделено на тайлы, то файл RPC данных будет один для всех растровых файлов. Например, рассмотрим такой набор данных.

```
08JUL17070604-M2AS_R1C1-052053322020_01_P001.TIF
08JUL17070604-M2AS_R1C2-052053322020_01_P001.TIF
08JUL17070604-M2AS_R2C1-052053322020_01_P001.TIF
08JUL17070604-M2AS-052053322020_01_P001.IMD
08JUL17070604-M2AS-052053322020_01_P001.RPB
08JUL17070604-M2AS-052053322020_01_P001.TIL
08JUL17070604-M2AS-052053322020_01_P001.XML
08JUL17070604-M2AS-052053322020_01_P001_README.TXT
08JUL17070604-M2AS-052053322020_01_P001-BROWSE.JPG
BASE.TXT
```

Здесь мы видим три растра и один TIL и RPB файл. Рассмотрим, что из себя представляет TIL файл.

```
bandId = "Multi";
numTiles = 3;
tileSizeX = 4096;
tileSizeY = 4096;
tileUnits = "Pixels";
tileOverlap = 0;
BEGIN_GROUP = TILE_1
	filename = "08JUL17070604-M2AS_R1C1-052053322020_01_P001.TIF";
	ULColOffset = 0;
	ULRowOffset = 0;
	URColOffset = 4095;
	URRowOffset = 0;
	LRColOffset = 4095;
	LRRowOffset = 4095;
	LLColOffset = 0;
	LLRowOffset = 4095;
	ULLon =     63.71122049;
	ULLat =     56.27582320;
	URLon =     63.86991680;
	URLat =     56.27480990;
	LRLon =     63.86791836;
	LRLat =     56.18651934;
	LLLon =     63.70958654;
	LLLat =     56.18752929;
	ULX = 544040.40000002;
	ULY = 6237005.99999958;
	URX = 553868.40000006;
	URY = 6237005.99999954;
	LRX = 553868.40000006;
	LRY = 6227177.99999955;
	LLX = 544040.40000002;
	LLY = 6227177.99999959;
END_GROUP = TILE_1
BEGIN_GROUP = TILE_2
	filename = "08JUL17070604-M2AS_R1C2-052053322020_01_P001.TIF";
	ULColOffset = 4096;
	ULRowOffset = 0;
	URColOffset = 6907;
	URRowOffset = 0;
	LRColOffset = 6907;
	LRRowOffset = 4095;
	LLColOffset = 4096;
	LLRowOffset = 4095;
	ULLon =     63.86995555;
	ULLat =     56.27480962;
	URLon =     63.97888572;
	URLat =     56.27399629;
	LRLon =     63.97663705;
	LRLat =     56.18570843;
	LLLon =     63.86795703;
	LLLat =     56.18651907;
	ULX = 553870.80000006;
	ULY = 6237005.99999954;
	URX = 560617.20000015;
	URY = 6237005.99999951;
	LRX = 560617.20000014;
	LRY = 6227177.99999952;
	LLX = 553870.80000006;
	LLY = 6227177.99999955;
END_GROUP = TILE_2
BEGIN_GROUP = TILE_3
	filename = "08JUL17070604-M2AS_R2C1-052053322020_01_P001.TIF";
	ULColOffset = 0;
	ULRowOffset = 4096;
	URColOffset = 4095;
	URRowOffset = 4096;
	LRColOffset = 4095;
	LRRowOffset = 5325;
	LLColOffset = 0;
	LLRowOffset = 5325;
	ULLon =     63.70958614;
	ULLat =     56.18750773;
	URLon =     63.86791788;
	URLat =     56.18649778;
	LRLon =     63.86732029;
	LRLat =     56.15999958;
	LLLon =     63.70909755;
	LLLat =     56.16100852;
	ULX = 544040.40000002;
	ULY = 6227175.59999959;
	URX = 553868.40000006;
	URY = 6227175.59999955;
	LRX = 553868.40000006;
	LRY = 6224225.99999956;
	LLX = 544040.40000002;
	LLY = 6224225.99999959;
END_GROUP = TILE_3
END;
```

Как можно заметить, TIL файл содержит в себе перечень названий растров и их углы в географической, проекционной и пиксельной СК (некоторый аналог VRT формата из библиотеки GDAL). Программное обеспечение работает с таким файлом, как с целым изображением.

Большинство программного обеспечения при работе с TIL выставляет СК WGS84 и использует градусные координаты, что приводит к тому, что растр "сплющивается" с потерей разрешения на местности, а значит и качества. В таком случае, чтобы корректно выполнить ортокоррекцию такого набора, необходимо выполнить мозаику тайлов в единое изображение с тем же именем, как и RPB файл.

### <a id="Данные_RPC"></a>Данные RPC

Самый правильный способ обработки данных для ортокоррекции требует реконструкции геометрии датчика в момент регистрации для каждой строки изображения. Классический фотограмметрический способ основан на извлечении цифровой модели местности (ЦМР) с помощью обработки стереопары снимков и сопровождается ортотрансформированием одного из двух изображений; также возможно использовать существующие ранее ЦМР, качество которых соответствует масштабу конечного продукта, и использовать наземные точки привязки - (Ground Control Points – GCP). Это последнее звено обработки обычно следует за обработкой спутниковых данных, т.к. не все спутниковые датчики способны получать стерео пары, и в большинстве случаев требуется обработка единичных сцен.

Наиболее часто применяемые методы для трансформирования основаны на использовании модели датчика, которая может иметь два типа: физический или типовой. Главное их различие состоит в том, что физические модели являются строгими и требуют знания параметров определенного датчика, для которого они были разработаны; каждый используемый параметр имеет физическое значение. Типовые модели датчика, со своей стороны, независимы от датчика, они являются общей информацией о датчике и не требуют точных физических значений параметров процесса получения изображения.

Строгая модель позволяет получить точное трехмерное описание и ортотрансформирование изображений. Типовая модель датчика обеспечивает только отношения, существующие между трехмерными координатами объекта и соответствующими координатами изображения в типовой математической форме.

Модель камеры спутника в виде **обобщенных аппроксимирующих функций (рациональных полиномов)** можно считать одной из обобщающих моделей, используемых вместо строгих моделей уже более десяти лет (Greve и др. 1992 г .). Она выражает отношения между объектом и координатами изображения с помощью коэффициентов многочленов. Эти коэффициенты называются коэффициентами рационального многочлена (**RPC – Rational Polynomial Coefficients**).

Надо полагать, что для получения неизвестных коэффициентов модели лучше ввести в вычисление строгие параметры датчика, даже в том случае, если обобщенная модель позволяет применять фотограмметрические процедуры без знания строгой физической модели датчика, типа датчика и процедуры получения изображения. Точность этих параметров влияет на точность конечных продуктов, даже если коэффициенты также могут быть вычислены, только начинаясь с соответствующего количества GCP, опознанных на изображении и измеренных по картам ( Tao и др. 2001 г .).<sup id="cite_ref-rpc_7-0" class="reference"><a href="#cite_note-rpc-7">&#91;7&#93;</a></sup>

Метод, основанный на RPC, был принят для обработки спутниковых данных в компаниях DigitalGlobe и GeoEye. Некоторые поставщики спутниковых данных, предоставляя коэффициенты рациональной функции, одновременно с этим частично скрывают информацию о датчике ради сохранения технологического «ноу-хау» . Для конечного же пользователя доступность RPC и программного обеспечения, основанного на них, облегчает точную геометрическую обработку изображений и позволяет обрабатывать данные, полученные от разнообразных датчиков, без необходимости добавлять новые модули к своему программному обеспечению.

Для проведения ортокоррекции материалов космической съемки необходимы файлы с данными RPC, вычисленными с применением строгой модели сенсора. При использовании файла RPC можно вычислить нормализованную колонку и строку в изображении, как коэффициенты многочленов нормализованной геодезической широты, долготы и высоты.<sup id="cite_ref-rpc_7-1" class="reference"><a href="#cite_note-rpc-7">&#91;7&#93;</a></sup>:

Перечень данных RPC приведен в таблице<sup id="cite_ref-rpc_7-2" class="reference"><a href="#cite_note-rpc-7">&#91;7&#93;</a></sup>.

| Наименование параметра | Описание |
| --- | --- |
| HEIGHT_OFF | сдвиг высоты в метрах |
| HEIGHT_SCALE | нормализующий коэффициент для высоты |
| LAT_OFF | сдвиг широты в градусах в десятичном формате |
| LAT_SCALE | нормализующий коэффициент для широты |
| LINE_DEN_COEFF | список 20 коэффициентов для многочлена знаменателя строки |
| LINE_NUM_COEFF | список 20 коэффициентов для многочлена числителя строки |
| LINE_OFF | сдвиг строки в пикселах |
| LINE_SCALE | нормализующий коэффициент для строки |
| LONG_OFF | сдвиг долготы в градусах в десятичном формате |
| LONG_SCALE | нормализующий коэффициент для долготы |
| LONG_OFF | сдвиг долготы в градусах в десятичном формате |
| LONG_SCALE | нормализующий коэффициент для долготы |
| SAMP_DEN_COEFF | список 20 коэффициентов для многочлена знаменателя колонки |
| SAMP_NUM_COEFF | список 20 коэффициентов для многочлена числителя колонки |
| SAMP_OFF | сдвиг колонки в пикселах |
| SAMP_SCALE | нормализующий коэффициент для колонки |

Каждый многочлен используется до третьего порядка по P, L, H. Поэтому для каждой комбинации широты, долготы и высоты можно вычислить, какой пиксел (выборку, строку) следует рассматривать.

Для того чтобы использовать модель камеры спутника в виде обобщенных аппроксимирующих функций (рациональных полиномов), обязательно надо иметь DEM, иначе обработка должна выполняться с постоянным значением превышения, например для полностью плоских областей. Результаты могут быть улучшены, если использовать одну или более наземных точек привязки - GCP ( Ground Control Points )<sup id="cite_ref-rpc_7-3" class="reference"><a href="#cite_note-rpc-7">&#91;7&#93;</a></sup>.

При использовании файла RPC можно вычислить нормализованную колонку и строку в изображении как коэффициенты многочленов нормализованной геодезической широты, долготы и высоты, Для этих вычислений применяются следующие выражения:

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle ~r_{n}={\frac {\sum _{i=1}^{20}LineNumCoef_{i}*\rho _{i}(P,L,H)}{\sum _{i=1}^{20}LineDenCoef_{i}*p_{i}(P,L,H)}}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mtext> </mtext><msub><mi>r</mi><mrow class="MJX-TeXAtom-ORD"><mi>n</mi></mrow></msub><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><munderover><mo>∑</mo><mrow class="MJX-TeXAtom-ORD"><mi>i</mi><mo>=</mo><mn>1</mn></mrow><mrow class="MJX-TeXAtom-ORD"><mn>20</mn></mrow></munderover><mi>L</mi><mi>i</mi><mi>n</mi><mi>e</mi><mi>N</mi><mi>u</mi><mi>m</mi><mi>C</mi><mi>o</mi><mi>e</mi><msub><mi>f</mi><mrow class="MJX-TeXAtom-ORD"><mi>i</mi></mrow></msub><mo>∗</mo><msub><mi>ρ</mi><mrow class="MJX-TeXAtom-ORD"><mi>i</mi></mrow></msub><mo stretchy="false">(</mo><mi>P</mi><mo>,</mo><mi>L</mi><mo>,</mo><mi>H</mi><mo stretchy="false">)</mo></mrow><mrow><munderover><mo>∑</mo><mrow class="MJX-TeXAtom-ORD"><mi>i</mi><mo>=</mo><mn>1</mn></mrow><mrow class="MJX-TeXAtom-ORD"><mn>20</mn></mrow></munderover><mi>L</mi><mi>i</mi><mi>n</mi><mi>e</mi><mi>D</mi><mi>e</mi><mi>n</mi><mi>C</mi><mi>o</mi><mi>e</mi><msub><mi>f</mi><mrow class="MJX-TeXAtom-ORD"><mi>i</mi></mrow></msub><mo>∗</mo><msub><mi>p</mi><mrow class="MJX-TeXAtom-ORD"><mi>i</mi></mrow></msub><mo stretchy="false">(</mo><mi>P</mi><mo>,</mo><mi>L</mi><mo>,</mo><mi>H</mi><mo stretchy="false">)</mo></mrow></mfrac></mrow></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle ~r&#95;{n}={&#92;frac {&#92;sum &#95;{i=1}^{20}LineNumCoef&#95;{i}&#42;&#92;rho &#95;{i}(P,L,H)}{&#92;sum &#95;{i=1}^{20}LineDenCoef&#95;{i}&#42;p&#95;{i}(P,L,H)}}}</annotation></semantics></math></span><img src="/images/wiki/_math/89f808257c8590b5d53624716f8ced49ceae5845.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -3.171ex; width:42.202ex; height:7.509ex;" alt="{\displaystyle ~r_{n}={\frac {\sum _{i=1}^{20}LineNumCoef_{i}*\rho _{i}(P,L,H)}{\sum _{i=1}^{20}LineDenCoef_{i}*p_{i}(P,L,H)}}}"></span>\
<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle ~c_{n}={\frac {\sum _{i=1}^{20}SamNumCoef_{i}*\rho _{i}(P,L,H)}{\sum _{i=1}^{20}SamDenCoef_{i}*p_{i}(P,L,H)}}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mtext> </mtext><msub><mi>c</mi><mrow class="MJX-TeXAtom-ORD"><mi>n</mi></mrow></msub><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><munderover><mo>∑</mo><mrow class="MJX-TeXAtom-ORD"><mi>i</mi><mo>=</mo><mn>1</mn></mrow><mrow class="MJX-TeXAtom-ORD"><mn>20</mn></mrow></munderover><mi>S</mi><mi>a</mi><mi>m</mi><mi>N</mi><mi>u</mi><mi>m</mi><mi>C</mi><mi>o</mi><mi>e</mi><msub><mi>f</mi><mrow class="MJX-TeXAtom-ORD"><mi>i</mi></mrow></msub><mo>∗</mo><msub><mi>ρ</mi><mrow class="MJX-TeXAtom-ORD"><mi>i</mi></mrow></msub><mo stretchy="false">(</mo><mi>P</mi><mo>,</mo><mi>L</mi><mo>,</mo><mi>H</mi><mo stretchy="false">)</mo></mrow><mrow><munderover><mo>∑</mo><mrow class="MJX-TeXAtom-ORD"><mi>i</mi><mo>=</mo><mn>1</mn></mrow><mrow class="MJX-TeXAtom-ORD"><mn>20</mn></mrow></munderover><mi>S</mi><mi>a</mi><mi>m</mi><mi>D</mi><mi>e</mi><mi>n</mi><mi>C</mi><mi>o</mi><mi>e</mi><msub><mi>f</mi><mrow class="MJX-TeXAtom-ORD"><mi>i</mi></mrow></msub><mo>∗</mo><msub><mi>p</mi><mrow class="MJX-TeXAtom-ORD"><mi>i</mi></mrow></msub><mo stretchy="false">(</mo><mi>P</mi><mo>,</mo><mi>L</mi><mo>,</mo><mi>H</mi><mo stretchy="false">)</mo></mrow></mfrac></mrow></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle ~c&#95;{n}={&#92;frac {&#92;sum &#95;{i=1}^{20}SamNumCoef&#95;{i}&#42;&#92;rho &#95;{i}(P,L,H)}{&#92;sum &#95;{i=1}^{20}SamDenCoef&#95;{i}&#42;p&#95;{i}(P,L,H)}}}</annotation></semantics></math></span><img src="/images/wiki/_math/40c7edd8022f23dffdaba9cdeed00e58d2b3ee18.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -3.171ex; width:42.067ex; height:7.509ex;" alt="{\displaystyle ~c_{n}={\frac {\sum _{i=1}^{20}SamNumCoef_{i}*\rho _{i}(P,L,H)}{\sum _{i=1}^{20}SamDenCoef_{i}*p_{i}(P,L,H)}}}"></span>

где <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle ~r_{n},c_{n},P,L,H}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mtext> </mtext><msub><mi>r</mi><mrow class="MJX-TeXAtom-ORD"><mi>n</mi></mrow></msub><mo>,</mo><msub><mi>c</mi><mrow class="MJX-TeXAtom-ORD"><mi>n</mi></mrow></msub><mo>,</mo><mi>P</mi><mo>,</mo><mi>L</mi><mo>,</mo><mi>H</mi></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle ~r&#95;{n},c&#95;{n},P,L,H}</annotation></semantics></math></span><img src="/images/wiki/_math/def226a8e19165666398154d8872ea44e72a6d5b.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:14.601ex; height:2.509ex;" alt="{\displaystyle ~r_{n},c_{n},P,L,H}"></span> - нормализованные значения, выраженные как :

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle ~P={\frac {(Latitude-LatOff)}{LatScale}}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mtext> </mtext><mi>P</mi><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><mo stretchy="false">(</mo><mi>L</mi><mi>a</mi><mi>t</mi><mi>i</mi><mi>t</mi><mi>u</mi><mi>d</mi><mi>e</mi><mo>−</mo><mi>L</mi><mi>a</mi><mi>t</mi><mi>O</mi><mi>f</mi><mi>f</mi><mo stretchy="false">)</mo></mrow><mrow><mi>L</mi><mi>a</mi><mi>t</mi><mi>S</mi><mi>c</mi><mi>a</mi><mi>l</mi><mi>e</mi></mrow></mfrac></mrow></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle ~P={&#92;frac {(Latitude-LatOff)}{LatScale}}}</annotation></semantics></math></span><img src="/images/wiki/_math/6d138501809732444c27f5adac520667649fc106.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.005ex; width:27.816ex; height:5.843ex;" alt="{\displaystyle ~P={\frac {(Latitude-LatOff)}{LatScale}}}"></span>

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle ~L={\frac {(Longitude-LonOff)}{LonScale}}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mtext> </mtext><mi>L</mi><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><mo stretchy="false">(</mo><mi>L</mi><mi>o</mi><mi>n</mi><mi>g</mi><mi>i</mi><mi>t</mi><mi>u</mi><mi>d</mi><mi>e</mi><mo>−</mo><mi>L</mi><mi>o</mi><mi>n</mi><mi>O</mi><mi>f</mi><mi>f</mi><mo stretchy="false">)</mo></mrow><mrow><mi>L</mi><mi>o</mi><mi>n</mi><mi>S</mi><mi>c</mi><mi>a</mi><mi>l</mi><mi>e</mi></mrow></mfrac></mrow></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle ~L={&#92;frac {(Longitude-LonOff)}{LonScale}}}</annotation></semantics></math></span><img src="/images/wiki/_math/1ddfb2b069ca9e3b166451b96f19772959664d29.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.005ex; width:29.676ex; height:5.843ex;" alt="{\displaystyle ~L={\frac {(Longitude-LonOff)}{LonScale}}}"></span>

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle ~H={\frac {(Height-HgtOff)}{HgtScale}}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mtext> </mtext><mi>H</mi><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><mo stretchy="false">(</mo><mi>H</mi><mi>e</mi><mi>i</mi><mi>g</mi><mi>h</mi><mi>t</mi><mo>−</mo><mi>H</mi><mi>g</mi><mi>t</mi><mi>O</mi><mi>f</mi><mi>f</mi><mo stretchy="false">)</mo></mrow><mrow><mi>H</mi><mi>g</mi><mi>t</mi><mi>S</mi><mi>c</mi><mi>a</mi><mi>l</mi><mi>e</mi></mrow></mfrac></mrow></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle ~H={&#92;frac {(Height-HgtOff)}{HgtScale}}}</annotation></semantics></math></span><img src="/images/wiki/_math/b2e13f798bb8567fc4ec7aa7eeec332860dde92e.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.338ex; width:26.822ex; height:6.176ex;" alt="{\displaystyle ~H={\frac {(Height-HgtOff)}{HgtScale}}}"></span>

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle ~r_{n}={\frac {(Row-LinOff)}{LinScale}}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mtext> </mtext><msub><mi>r</mi><mrow class="MJX-TeXAtom-ORD"><mi>n</mi></mrow></msub><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><mo stretchy="false">(</mo><mi>R</mi><mi>o</mi><mi>w</mi><mo>−</mo><mi>L</mi><mi>i</mi><mi>n</mi><mi>O</mi><mi>f</mi><mi>f</mi><mo stretchy="false">)</mo></mrow><mrow><mi>L</mi><mi>i</mi><mi>n</mi><mi>S</mi><mi>c</mi><mi>a</mi><mi>l</mi><mi>e</mi></mrow></mfrac></mrow></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle ~r&#95;{n}={&#92;frac {(Row-LinOff)}{LinScale}}}</annotation></semantics></math></span><img src="/images/wiki/_math/0233065fa7814a7a881a55153ff78a602495e544.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.005ex; width:24.098ex; height:5.843ex;" alt="{\displaystyle ~r_{n}={\frac {(Row-LinOff)}{LinScale}}}"></span>

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle ~c_{n}={\frac {(Column-SamOff)}{SamScale}}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mtext> </mtext><msub><mi>c</mi><mrow class="MJX-TeXAtom-ORD"><mi>n</mi></mrow></msub><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><mo stretchy="false">(</mo><mi>C</mi><mi>o</mi><mi>l</mi><mi>u</mi><mi>m</mi><mi>n</mi><mo>−</mo><mi>S</mi><mi>a</mi><mi>m</mi><mi>O</mi><mi>f</mi><mi>f</mi><mo stretchy="false">)</mo></mrow><mrow><mi>S</mi><mi>a</mi><mi>m</mi><mi>S</mi><mi>c</mi><mi>a</mi><mi>l</mi><mi>e</mi></mrow></mfrac></mrow></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle ~c&#95;{n}={&#92;frac {(Column-SamOff)}{SamScale}}}</annotation></semantics></math></span><img src="/images/wiki/_math/b51cc6770d94079fcff8df118ba21dca109f11b5.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.005ex; width:28.842ex; height:5.843ex;" alt="{\displaystyle ~c_{n}={\frac {(Column-SamOff)}{SamScale}}}"></span>

и:

*LineNumCoef* - список 20 коэффициентов для многочлена числителя строки;

*LineDenCoef* - список 20 коэффициентов для многочлена знаменателя строки;

*SamNumCoef* - список 20 коэффициентов для многочлена числителя колонки;

*SamDenCoef* - список 20 коэффициентов для многочлена знаменателя колонки;

*LatOff* - сдвиг широты в градусах в десятичном формате;

*LonOff* - сдвиг долготы в градусах в десятичном формате;

*LinOff* - сдвиг строки в пикселах;

*SamOff* - сдвиг колонки в пикселах;

*HgtOff* - сдвиг высоты в метрах;

*LinScale* - нормализующий коэффициент для строки;

*SamScale* - нормализующий коэффициент для колонки;

*LatScale* - нормализующий коэффициент для широты;

*LonScale* - нормализующий коэффициент для долготы;

*HgtScale* - нормализующий коэффициент для высоты.

Числитель и знаменатель рациональной функции полиномиального уравнения представляет собой сумму 20-ти кубических полиномиальных функций и могут быть представлены в следующем виде: <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle ~\sum _{i=1}^{20}C_{i}*\rho _{i}(P,L,H)=C_{1}+C_{6}*L*H+C_{11}*P*L*H+C_{16}*P^{3}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mtext> </mtext><munderover><mo>∑</mo><mrow class="MJX-TeXAtom-ORD"><mi>i</mi><mo>=</mo><mn>1</mn></mrow><mrow class="MJX-TeXAtom-ORD"><mn>20</mn></mrow></munderover><msub><mi>C</mi><mrow class="MJX-TeXAtom-ORD"><mi>i</mi></mrow></msub><mo>∗</mo><msub><mi>ρ</mi><mrow class="MJX-TeXAtom-ORD"><mi>i</mi></mrow></msub><mo stretchy="false">(</mo><mi>P</mi><mo>,</mo><mi>L</mi><mo>,</mo><mi>H</mi><mo stretchy="false">)</mo><mo>=</mo><msub><mi>C</mi><mrow class="MJX-TeXAtom-ORD"><mn>1</mn></mrow></msub><mo>+</mo><msub><mi>C</mi><mrow class="MJX-TeXAtom-ORD"><mn>6</mn></mrow></msub><mo>∗</mo><mi>L</mi><mo>∗</mo><mi>H</mi><mo>+</mo><msub><mi>C</mi><mrow class="MJX-TeXAtom-ORD"><mn>11</mn></mrow></msub><mo>∗</mo><mi>P</mi><mo>∗</mo><mi>L</mi><mo>∗</mo><mi>H</mi><mo>+</mo><msub><mi>C</mi><mrow class="MJX-TeXAtom-ORD"><mn>16</mn></mrow></msub><mo>∗</mo><msup><mi>P</mi><mrow class="MJX-TeXAtom-ORD"><mn>3</mn></mrow></msup></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle ~&#92;sum &#95;{i=1}^{20}C&#95;{i}&#42;&#92;rho &#95;{i}(P,L,H)=C&#95;{1}+C&#95;{6}&#42;L&#42;H+C&#95;{11}&#42;P&#42;L&#42;H+C&#95;{16}&#42;P^{3}}</annotation></semantics></math></span><img src="/images/wiki/_math/2f1a368f7491a4b211c2ecfe3f362928c6302b65.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -3.005ex; width:69.847ex; height:7.343ex;" alt="{\displaystyle ~\sum _{i=1}^{20}C_{i}*\rho _{i}(P,L,H)=C_{1}+C_{6}*L*H+C_{11}*P*L*H+C_{16}*P^{3}}"></span>

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle ~+C_{2}*L+C_{7}*P*H+C_{12}*L^{3}+C_{17}*P*H^{2}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mtext> </mtext><mo>+</mo><msub><mi>C</mi><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msub><mo>∗</mo><mi>L</mi><mo>+</mo><msub><mi>C</mi><mrow class="MJX-TeXAtom-ORD"><mn>7</mn></mrow></msub><mo>∗</mo><mi>P</mi><mo>∗</mo><mi>H</mi><mo>+</mo><msub><mi>C</mi><mrow class="MJX-TeXAtom-ORD"><mn>12</mn></mrow></msub><mo>∗</mo><msup><mi>L</mi><mrow class="MJX-TeXAtom-ORD"><mn>3</mn></mrow></msup><mo>+</mo><msub><mi>C</mi><mrow class="MJX-TeXAtom-ORD"><mn>17</mn></mrow></msub><mo>∗</mo><mi>P</mi><mo>∗</mo><msup><mi>H</mi><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msup></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle ~+C&#95;{2}&#42;L+C&#95;{7}&#42;P&#42;H+C&#95;{12}&#42;L^{3}+C&#95;{17}&#42;P&#42;H^{2}}</annotation></semantics></math></span><img src="/images/wiki/_math/e2325b711f00926c1a5d462b34774fca31d1aec2.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:50.551ex; height:3.009ex;" alt="{\displaystyle ~+C_{2}*L+C_{7}*P*H+C_{12}*L^{3}+C_{17}*P*H^{2}}"></span>

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle ~+C_{3}*P+C_{8}*L^{2}+C_{13}*L*P^{2}+C_{18}*L^{2}*H}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mtext> </mtext><mo>+</mo><msub><mi>C</mi><mrow class="MJX-TeXAtom-ORD"><mn>3</mn></mrow></msub><mo>∗</mo><mi>P</mi><mo>+</mo><msub><mi>C</mi><mrow class="MJX-TeXAtom-ORD"><mn>8</mn></mrow></msub><mo>∗</mo><msup><mi>L</mi><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msup><mo>+</mo><msub><mi>C</mi><mrow class="MJX-TeXAtom-ORD"><mn>13</mn></mrow></msub><mo>∗</mo><mi>L</mi><mo>∗</mo><msup><mi>P</mi><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msup><mo>+</mo><msub><mi>C</mi><mrow class="MJX-TeXAtom-ORD"><mn>18</mn></mrow></msub><mo>∗</mo><msup><mi>L</mi><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msup><mo>∗</mo><mi>H</mi></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle ~+C&#95;{3}&#42;P+C&#95;{8}&#42;L^{2}+C&#95;{13}&#42;L&#42;P^{2}+C&#95;{18}&#42;L^{2}&#42;H}</annotation></semantics></math></span><img src="/images/wiki/_math/ce2bccbbade671e2ee699fb1534878c4dd988d45.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:51.16ex; height:3.009ex;" alt="{\displaystyle ~+C_{3}*P+C_{8}*L^{2}+C_{13}*L*P^{2}+C_{18}*L^{2}*H}"></span>

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle ~+C_{4}*H+C_{9}*P^{2}+C_{14}*L*H^{2}+C_{19}*P^{2}*H}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mtext> </mtext><mo>+</mo><msub><mi>C</mi><mrow class="MJX-TeXAtom-ORD"><mn>4</mn></mrow></msub><mo>∗</mo><mi>H</mi><mo>+</mo><msub><mi>C</mi><mrow class="MJX-TeXAtom-ORD"><mn>9</mn></mrow></msub><mo>∗</mo><msup><mi>P</mi><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msup><mo>+</mo><msub><mi>C</mi><mrow class="MJX-TeXAtom-ORD"><mn>14</mn></mrow></msub><mo>∗</mo><mi>L</mi><mo>∗</mo><msup><mi>H</mi><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msup><mo>+</mo><msub><mi>C</mi><mrow class="MJX-TeXAtom-ORD"><mn>19</mn></mrow></msub><mo>∗</mo><msup><mi>P</mi><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msup><mo>∗</mo><mi>H</mi></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle ~+C&#95;{4}&#42;H+C&#95;{9}&#42;P^{2}+C&#95;{14}&#42;L&#42;H^{2}+C&#95;{19}&#42;P^{2}&#42;H}</annotation></semantics></math></span><img src="/images/wiki/_math/c66ca3b197d215ef4b0ddf64504fc5ff566fce61.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:52.238ex; height:3.009ex;" alt="{\displaystyle ~+C_{4}*H+C_{9}*P^{2}+C_{14}*L*H^{2}+C_{19}*P^{2}*H}"></span>

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle ~+C_{5}*L*P+C_{10}*H^{2}*C_{15}*L^{2}*P+C_{20}*H^{3}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mtext> </mtext><mo>+</mo><msub><mi>C</mi><mrow class="MJX-TeXAtom-ORD"><mn>5</mn></mrow></msub><mo>∗</mo><mi>L</mi><mo>∗</mo><mi>P</mi><mo>+</mo><msub><mi>C</mi><mrow class="MJX-TeXAtom-ORD"><mn>10</mn></mrow></msub><mo>∗</mo><msup><mi>H</mi><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msup><mo>∗</mo><msub><mi>C</mi><mrow class="MJX-TeXAtom-ORD"><mn>15</mn></mrow></msub><mo>∗</mo><msup><mi>L</mi><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msup><mo>∗</mo><mi>P</mi><mo>+</mo><msub><mi>C</mi><mrow class="MJX-TeXAtom-ORD"><mn>20</mn></mrow></msub><mo>∗</mo><msup><mi>H</mi><mrow class="MJX-TeXAtom-ORD"><mn>3</mn></mrow></msup></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle ~+C&#95;{5}&#42;L&#42;P+C&#95;{10}&#42;H^{2}&#42;C&#95;{15}&#42;L^{2}&#42;P+C&#95;{20}&#42;H^{3}}</annotation></semantics></math></span><img src="/images/wiki/_math/1221ee1a04bb560db5a79a37d3aa4322d46473dd.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:51.821ex; height:3.009ex;" alt="{\displaystyle ~+C_{5}*L*P+C_{10}*H^{2}*C_{15}*L^{2}*P+C_{20}*H^{3}}"></span><sup id="cite_ref-rpc_formula_8-0" class="reference"><a href="#cite_note-rpc_formula-8">&#91;8&#93;</a></sup>

Каждый многочлен используется до третьего порядка по P, L, H. Поэтому для каждой комбинации широты, долготы и высоты можно вычислить, какой пиксел (выборку, строку) следует рассматривать.<sup id="cite_ref-rpc_7-4" class="reference"><a href="#cite_note-rpc-7">&#91;7&#93;</a></sup>

### <a id="Информация_о_рельефе"></a>Информация о рельефе

Для выполнения ортокоррекции необходим файл рельефа в растровом виде (DEM, Digital elevation model). Высотные данные могут быть получены в результате наземных измерений, при помощи горизонталей с топографической карты, с помощью стереосъемки, по радарным данным или из общедоступных грубых ЦМР: [SRTM](/qa/srtm/) (разрешение 30-90 м) и [ASTER GDEM](/qa/aster-gdem/) (разрешение (15-90 м).

Наиболее удобным представляется использование данных ASTER GDEM, которые можно получить с [этого ресурса](http://www.gdem.aster.ersdac.or.jp/index.jsp) (требуется предварительная регистрация). Для поиска необходимых участков ЦМР, очень удобно подставлять в качестве условий поиска шейп-файлы из поставки снимков.

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/ortho-rpc/Aster_gdem_search_interface.png" class="image"><img alt="" src="/images/wiki/ortho-rpc/Aster_gdem_search_interface.png" decoding="async" width="600" height="637" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/ortho-rpc/Aster_gdem_search_interface.png" class="internal" title="Увеличить"></a></div>Интерфейс поиска каталога ASTER GDEM</div></div></div>

## <a id="Литература"></a>Литература

<div class="mw-references-wrap"><ol class="references">
<li id="cite_note-ортокоррекция-1"><span class="mw-cite-backlink"><a href="#cite_ref-ортокоррекция_1-0">↑</a></span> <span class="reference-text"><a rel="nofollow" class="external text" href="http://geomatica.ru/pdf/2009_02/2009_02_022.pdf">Словарь терминов</a>. Журнал Геоматика, 2009, №2. С. 119</span>
</li>
<li id="cite_note-orthorectification-2"><span class="mw-cite-backlink"><a href="#cite_ref-orthorectification_2-0">↑</a></span> <span class="reference-text"><a rel="nofollow" class="external text" href="http://www.dataplus.ru/dict/show.asp?ID=1566">Англо-русский толковый словарь по геоинформатике</a>. Андрианов В. Ю. - М.: ДАТА+, 2001. - 122 с. </span>
</li>
<li id="cite_note-орторектификация-3"><span class="mw-cite-backlink"><a href="#cite_ref-орторектификация_3-0">↑</a></span> <span class="reference-text"><a rel="nofollow" class="external text" href="http://edu-knigi.ru/tikunov/geoinformatika.php?id=140">Словарь терминов по геоинформатике</a>. Геоинформатика. Тикунов В. С. - М.: Академия, 2005. — 480 с</span>
</li>
<li id="cite_note-Ортотрансформирование-4"><span class="mw-cite-backlink"><a href="#cite_ref-Ортотрансформирование_4-0">↑</a></span> <span class="reference-text"><a rel="nofollow" class="external text" href="http://www.vinmap.net/?act=google_maps">Google maps и другие. Использование картографических веб-сервисов в Digitals</a>. Бондарец А., НПП "Геосистема", Винница</span>
</li>
<li id="cite_note-GeoEye_products-5"><span class="mw-cite-backlink"><a href="#cite_ref-GeoEye_products_5-0">↑</a></span> <span class="reference-text"><a rel="nofollow" class="external text" href="http://geoeye.com/CorpSite/products-and-services/imagery-collection/satellite-imagery-products/Default.aspx">Satellite Imagery Products</a>, Copyright © 2012 GeoEye, Inc.</span>
</li>
<li id="cite_note-DigitalGlobe_products-6"><span class="mw-cite-backlink"><a href="#cite_ref-DigitalGlobe_products_6-0">↑</a></span> <span class="reference-text"><a rel="nofollow" class="external text" href="http://digitalglobe.com/products#imagery">Products</a>, © 2012 DIGITALGLOBE, INC.</span>
</li>
<li id="cite_note-rpc-7"><span class="mw-cite-backlink">↑ <sup><a href="#cite_ref-rpc_7-0">7,0</a></sup> <sup><a href="#cite_ref-rpc_7-1">7,1</a></sup> <sup><a href="#cite_ref-rpc_7-2">7,2</a></sup> <sup><a href="#cite_ref-rpc_7-3">7,3</a></sup> <sup><a href="#cite_ref-rpc_7-4">7,4</a></sup></span> <span class="reference-text"><a rel="nofollow" class="external text" href="http://www.sovzond.net/articles/article_geomobr.html">Геометрическая обработка данных со спутника QuickBird</a></span>
</li>
<li id="cite_note-rpc_formula-8"><span class="mw-cite-backlink"><a href="#cite_ref-rpc_formula_8-0">↑</a></span> <span class="reference-text"><a rel="nofollow" class="external text" href="http://geotiff.maptools.org/rpc_prop.html">RPCs in GeoTIFF</a>. Mathematical Model</span>
</li>
</ol></div>

## <a id="Ссылки"></a>Ссылки

1. [Как провести ортотрансформирование изображений IKONOS Ortho-Kit в программном комплексе ENVI](http://www.sovzond.net/articles/article_ortosoft.html)
2. [Ортотрансформирование снимков, полученных со спутника EROS-A](http://www.sovzond.net/articles/article_eros.html)
3. [Ортотрансформирование данных со спутника OrbView-3 в программной среде PCI Geomatica](http://www.sovzond.net/articles/article_geom.html)
4. [Использование программного комплекса ENVI для ортотрансформирования аэрофотоснимков и изображений со спутника SPOT](http://www.sovzond.net/articles/article_ortospot.html)
5. [Использование коэффициентов рационального многочлена (RPCs) для ортотрансформирования спутниковых изображений IKONOS/QuickBird](http://www.sovzond.net/articles/article_mnogoch.html)
6. [Возможности данных Ikonos и QuickBird для точного трехмерного позиционирования, получения ортоисправленных изображений и создания цифровых моделей поверхности (DSM)](http://www.sovzond.net/articles/article_posib.html)
7. [Продукты с КА IKONOS](http://www.sovzond.net/products/ikonos.html)
8. [Оценка геометрической точности данных дистанционного зондирования, полученных со спутника IKONOS](http://www.sovzond.net/articles/article_estim.html)
9. [Точность стереосъемки со спутника IKONOS без наземной привязки](http://www.sovzond.net/articles/article_stereot.html)
10. [Определение точностных характеристик снимков QuickBird](http://www.racurs.ru/?page=300)
