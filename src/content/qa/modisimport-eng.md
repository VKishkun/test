---
title: 'Import MODIS level 2G, 3, 4 products using MRT'
ann: 'Description of MODIS products import process using MODIS Reprojection Tool'
related:
  - title: 'Продукты MODIS - Land'
    href: '/qa/modislandprod/'
  - title: 'Импорт продуктов MODIS с помощью MODIS-Import-tool'
    href: '/qa/modisimport-tool/'
  - title: 'MODIS Reprojection Tool Overview'
    href: 'http://lpdaac.usgs.gov/landdaac/tools/modis/about.asp'
---

**Objective:** Convert MODIS level 2G, 3, 4 data in needed projection and GeoTIFF format with simultaneous mosaicing in case of multiple tiles.

<img src="/images/1.gif" width="33" height="41" align="left">**Transformation without mosaicing**

Originally, MODIS data products of levels 2G, 3, 4 are distributed in HDF format and specific sinusoidal projection ([more on MODIS products (rus)](/qa/modislandprod/)).

To reach our objective, we can use (convesion and reprojection) we can use software called [MRT](http://edcdaac.usgs.gov/landdaac/tools/modis/index.asp) (MODIS Reprojection Tool). Besides graphic user interface, this program can be operated via command line. To process MODIS data level 1, different software should be used - [MRT Swath](/qa/modis-l1-import/). Using command line data processing can be easily automated to work with multiple tiles.

Command line to run transformation process will look like this.

```
resample -p paramfile.prm -i inputfile.hdf -o outputfile.tif
```

where:

**-p paramfile.prm** - name of the parameters file, which contains all necessary information for transformation process, this is a required parameter (see below)

**-i inputfile.hdf** - input file name in hdf format (e.g. MOD09Q1.A2003001.h18v02.004.2003352020715.hdf)

**-o outputfile.tif** - output files name with tif extension

Addtitional parameters can be set via command line, by adding new parameters, or by entering them in parameters file, in our case paramfile.prm. This file is a regular text file, which looks like this:

For Albers Equal Area projection of the output:

```
INPUT_FILENAME = Z:\MOD09Q1.A2000057.h20v04.004.2002357141257.hdf

SPECTRAL_SUBSET = (1 0 0)

OUTPUT_FILENAME = Z:\MOD09Q1.A2000057.h20v04.004.2002357141257.tif

RESAMPLING_TYPE = NEAREST_NEIGHBOR

OUTPUT_PROJECTION_TYPE = AEA

OUTPUT_PROJECTION_PARAMETERS = (

0.0 0.0 52.0 64.0 45.0 0.0 8500000.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 )

DATUM = WGS84

OUTPUT_PIXEL_SIZE = 250
```

For geographic projections :

```
INPUT_FILENAME = Z:\MOD09Q1.A2000057.h20v04.004.2002357141257.hdf

SPECTRAL_SUBSET = (1 0 0)

OUTPUT_FILENAME = Z:\MOD09Q1.A2000057.h20v04.004.2002357141257.tif

RESAMPLING_TYPE = NEAREST_NEIGHBOR

OUTPUT_PROJECTION_TYPE = GEO

OUTPUT_PROJECTION_PARAMETERS = (

0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 )

DATUM = WGS84

OUTPUT_PIXEL_SIZE = 0.02
```

where:

**INPUT_FILENAME** - input hdf filename.

**SPECTRAL_SUBSET** - band to be imported. E.g., for MOD09Q1 product (reflectance, 250 м resolution) total number of bands is 3, to import first two and skip 3 this parameter should look like this SPECTRAL_SUBSET = (1 1 0).

**OUTPUT_FILENAME** - output tif filename.

**RESAMPLING_TYPE** - interpolation type (nearest neighbor, bilinear, cubic convolution).

**OUTPUT_PROJECTION_TYPE** - projection type of the output file, in our case AEA - Albers Equal Area, GEO is used often too.

**OUTPUT_PROJECTION_PARAMETERS** - list of output projection parameters, if output projection is GEO (OUTPUT_PROJECTION_TYPE = GEO), then all parameters are zeroes.

**DATUM** - datum, usually WGS84 (NAD83), other datums like Pulkovo 1942 are not supported.

**OUTPUT_PIXEL_SIZE** - output file resolution, if this parameter is omitted, then output resolution is calculated by MRT itself.

<img src="/images/2.gif" width="33" height="41" align="left">**Transformation with mosaicing**

Если территория исследования захватывает несколько фрагментов, то перед перепроектированием рекомендуется их объединить в мозаику, но не наоборот. Это следует делать исходя из следующих соображений:

1\. MRT не может сшивать в мозаику файлы в формате TIF\
2\. Если сначала сделать resample каждому фрагменту, а потом сшить их в мозаику в другом ПО, то есть большая вероятность получить "щели" шириной в 1 пиксел на стыках фрагментов.

![](/images/modisimport-01.gif)

Для получения более корректной мозаики, можно воспользоваться второй программой, входящей в пакет MRT - mrtmosaic.

```
mrtmosaic -i files.prm -s "1 0 0" -o A2000057_mos_b1.hdf
```

где:

**-i files.prm** - имя файла содержащего перечень (полный путь и название файла) фрагментов для создания мозаики

**-s "1 0 0"**  - конвертируемые каналы. Например для продукта MOD09Q1 (отражающая способность 250 м разрешения) общее количество каналов 3, соответственно, чтобы импортировать первый, второй, но не импортировать третий SPECTRAL_SUBSET = (1 1 0)

**-o outputfile.tif** - имя выходного файла в формате TIFF.

Таким образом, обычно, командный файл (bat-файл) имеет вид:

```
mrtmosaic -i files.prm -s "1 0 0" -o A2000057_mos_b1.hdf

resample -p mosaic_b1.prm -g Z:\resample.log
```

То есть сначала фрагменты мозаицируются, а затем трансформируются в необходимую проекцию и формат TIF.

Кроме командной строки MRT также имеет графический интерфейс.

Дополнительные настройки командной строки и дополнительные настройки файла параметров смотрите в документации к MRT.

Для большого количества файлов удобно воспользоваться [утилитой генератором пакетных файлов MODIS-Import-tool](/qa/modisimport-tool/), которая выполнит работу по созданию файлов параметров и т.д. автоматически.
