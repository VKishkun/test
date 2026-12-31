---
title: 'Каталог данных Declass (Corona)'
ann: 'Описание индексного каталога открытых данных Corona доступных через EarthExplorer USGS'
created: 2013-01-08
authors:
  - name: 'Максим Дубинин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2'
forumThread: 12571
---

В 1995 г. президент США рассекретил и отдал в открытый доступ данные шпионских миссий CORONA, ARGON, LANYARD за 1960-80е гг ([подробнее о данных и о том как их получить](/qa/corona/)).

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Лицензия](#Лицензия)
- [2 Количество данных](#Количество_данных)
- [3 Каталог данных](#Каталог_данных)
- [4 Метаданные](#Метаданные)
- [5 Ограничения](#Ограничения)

### <a id="Лицензия"></a>Лицензия

Public domain

### <a id="Количество_данных"></a>Количество данных

Данные разделены на два каталога различающиеся по количеству атрибутивных полей и представляющих несколько разные типы данных: DECLASS I и DECLASS II ([подробнее о данных](/qa/corona/)).

На данный момент в каталоге:

- DECLASS I - 912495 сцен (весь мир)
- DECLASS II - 48507 сцен (весь мир).

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/declass-catalog/DeclassI-catalog-all.png" class="image"><img alt="" src="/images/wiki/declass-catalog/DeclassI-catalog-all.png" decoding="async" width="700" height="351" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/declass-catalog/DeclassI-catalog-all.png" class="internal" title="Увеличить"></a></div>Покрытие данными DECLASS I (красным)</div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/declass-catalog/DeclassII-catalog-all.png" class="image"><img alt="" src="/images/wiki/declass-catalog/DeclassII-catalog-all.png" decoding="async" width="700" height="352" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/declass-catalog/DeclassII-catalog-all.png" class="internal" title="Увеличить"></a></div>Покрытие данными DECLASS II (зеленым)</div></div></div>

Из них доступны для скачивания:

- DECLASS I - 13052 сцен (весь мир)
- DECLASS II - 1296 сцен (весь мир).

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/declass-catalog/DeclassI-catalog-down.png" class="image"><img alt="" src="/images/wiki/declass-catalog/DeclassI-catalog-down.png" decoding="async" width="700" height="353" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/declass-catalog/DeclassI-catalog-down.png" class="internal" title="Увеличить"></a></div>Покрытие данными DECLASS I доступных для бесплатной загрузки (красным)</div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/declass-catalog/DeclassII-catalog-down.png" class="image"><img alt="" src="/images/wiki/declass-catalog/DeclassII-catalog-down.png" decoding="async" width="700" height="468" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/declass-catalog/DeclassII-catalog-down.png" class="internal" title="Увеличить"></a></div>Покрытие данными DECLASS II доступных для бесплатной загрузки (зеленым)</div></div></div>

### <a id="Каталог_данных"></a>Каталог данных

Здесь можно получить слой, который можно использовать в ГИС, чтобы получить быстрый ответ на вопрос, покрыта ли моя территория свободнодоступными снимками DECLASS I/II. Слой показывает данные на весь мир.

Каталоги: формат ESRI Shape. Каталог данных доступных для бесплатной загрузки можно получить из общего каталога сделав запрос DOWNLOAD='yes'.

- DECLASS I: [http://gis-lab.info/data/declass-meta/declassI-catalog.7z](/data/declass-meta/declassI-catalog.7z) (~38 Mb)
- DECLASS II: [http://gis-lab.info/data/declass-meta/declassII-catalog.7z](/data/declass-meta/declassII-catalog.7z) (~4 Mb)

Атрибутивные таблицы каталогов представляют собой полную копию исходных метаданных со следующими добавлениями:

- В DECLASS I добавлено поле DOWNLOAD со значениями yes/no
- В DECLASS I добавлено поле BROWSE со ссылкой на полную копию изображения предварительного просмотра (preview).

**Note: В DECLASS II такое поле не добавлено, так как пока непонятно, как формируется название превью для этих данных. Если разберетесь - напишите!**

Загрузить скрипты, использовавшийся для создания каталогов в формате Shape можно [здесь](/programs/python/declass_catalog_maker.7z). Скрипта два, соответственно для DECLASS 1 и DECLASS 2.

Пример строки для запуска:

```
python declass_catalog_2.py c:\temp\meta result errorlog
```

### <a id="Метаданные"></a>Метаданные

Все метаданные для DECLASS I одним архивом можно скачать здесь: [http://gis-lab.info/data/declass-meta/declassI-meta.7z](/data/declass-meta/declassI-meta.7z) (~2 Mb)

Все метаданные для DECLASS II одним архивом можно скачать здесь: [http://gis-lab.info/data/declass-meta/declassII-meta.7z](/data/declass-meta/declassII-meta.7z) (~20 Mb)

### <a id="Ограничения"></a>Ограничения

На данный момент в слоях каталога отсутствуют полигоны абрисов снимков пересекающие 180 меридиан. Таких снимков:

- Для DECLASS I - 10574
- Для DECLASS II - 177

Буду признателен за предложения по исправлению кода для их правильной обработки.
