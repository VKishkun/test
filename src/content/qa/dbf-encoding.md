---
browserTitle: 'Изменение кодировки DBF с помощью dbf-encode.py'
title: 'Изменение кодировки DBF файла'
ann: 'Описание использования библиотеки dbfpy для изменения кодировки данных и скрипт'
forumThread: 5425
related:
  - title: 'Конвертация DBF в CSV'
    href: '/qa/dbf2csv/'
---

Неотъемлимой частью данных в формате shape является атрибутивная таблица в формате DBF. Атрибутивные данные могут храниться в разных кодировках, часто встречаются такие кодировки как Windows-1251 (CP1251) и UTF8, KOI8-R. Некоторое, особенно относительно давно появившиеся ГИС, такие как Arcview GIS 3.x, некоторые версии Mapinfo, не умеют работать с более новой кодировкой UTF8. Соответственно, часто встречается задача перевода DBF из одной кодировки в другую.

Для преобразования dbf из одной кодировки в другую можно использовать скрипт на языке Python ([скачать](/programs/python/dbf-encode.zip) скрипт). Эта статья описывает подготовку к работе, идею скрипта и как с ним работать.

## Подготовка к работе

Для работы скрипта необходимо иметь Python 2.5/2.6 и один раз скачать и установить библиотеку [dbf2py](http://dbfpy.sourceforge.net/). После загрузки библиотеки нужно выполнить:

```
python setup.py install
```

Правильность установки библиотеки можно проверить запустив Python и выполнив:

```
from dbfpy import dbf
```

Если все установлено нормально, ошибок эта команда выдать не должна.

## Идея скрипта

В процессе работы, скрипт должен построчно проверять тип поля в исходном файле DBF и, если он строковый, т.е. есть вероятность того, что данные не в той кодировке, осуществлять преобразование. Упрощенная версия скрипта на языке Python для перевода данных из кодировки в кодироввку выглядит следующим образом:

```
#!/usr/bin/python
#--*-- encoding: utf-8 --*--

import sys
from dbfpy import dbf
from types import *

db = dbf.Dbf(sys.argv[1])
newDB=dbf.Dbf(sys.argv[2], new=True)

for f in db.header.fields:
   newDB.addField(f)

for rec in db:
   r=newDB.newRecord()
   newData=[]
   for f in rec.fieldData:
      if type(f)==StringType:
         f=unicode(f,'utf-8')
         f=f.encode('windows-1251')
      newData.append(f)
   r.fieldData=newData
   r.store()

db.close()
newDB.close()
```

## Использование

Утилита вызывается из командной строки и принимает несколько обязательных параметров:

```
Usage: dbf-encode.py --in=inDBF --out=outDBF --encin=UTF8 --encout=CP1251
```

- DBFin - имя исходного файла dbf, который требуется преобразовать.
- DBFout - имя конечного файла dbf, куда будет записан результат.
- encin - кодировка исходного DBF файла.
- encout - кодировка выходного DBF файла.

Пример использования:

Конвертировать adygeya-admin-a.dbf в adygeya-admin-a2.dbf из кодировки UTF8 в кодировку CP1251.

```
python dbf-encode.py --in=adygeya-admin-a.dbf --out=adygeya-admin-a2.dbf --encin=UTF8 --encout=CP1251
```

[Скачать](/programs/python/dbf-encode.zip) полную версию dbf-encode.py
