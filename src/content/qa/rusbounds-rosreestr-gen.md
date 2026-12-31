---
title: 'Генерализованные слои границ субъектов РФ'
ann: 'Разные уровни упрощения и скачка данных.'
created: 2011-07-07
authors:
  - name: 'Максим Дубинин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2'
forumThread: 8145
---

Здесь приводится краткое описание генерализованных слоёв административного деления РФ на уровне субъектов РФ. Состояние деления на 2010 год. Операции по обработке данных производились в ArcGIS 9.3 (Arcinfo). Возможны артефакты упрощения.

Представленные наборы могут быть использованы для веб-картографии, простых тематических карт, визуализации статистики и так далее, там, где критичным является количество узлов объектов и/или повышенная точность и детализированность границ не нужна.

Кодировка атрибутивных таблиц CP1251.

Каждый слой также сопровождается файлом в формате GeoJSON.

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Методика подготовки данных](#Методика_подготовки_данных)
- [2 Оригинальные данные](#Оригинальные_данные)
- [3 Уровни генерализации и получение упрощенных данных](#Уровни_генерализации_и_получение_упрощенных_данных)
  - [3.1 Порог 1000 метров](#Порог_1000_метров)
  - [3.2 Порог 5000 метров](#Порог_5000_метров)
  - [3.3 Порог 10000 метров](#Порог_10000_метров)
- [4 Ссылки по теме](#Ссылки_по_теме)

## <a id="Методика_подготовки_данных"></a>Методика подготовки данных

Параметры N1-N4, которые меняются в зависимости от выбранного уровня генерализации. Их значения приводятся ниже.

0\. Источник данных: [Коллективный проект по картированию границ субъектов РФ](/qa/rusbounds-rosreestr/)

1\. Перепроецирование в Альберс-Сибирь, WGS84 ([параметры проекции](/qa/gis-lab-projections/)) (отметьте, что используется ГСК WGS84, а не SK42)

Исправлена вручную ошибка с лишней линией вдоль 180 меридиана (adv.editing - explode, select, merge)

2\. Arctoolbox\\Simplify polygon (management), алгоритм упрощения: POINT_REMOVE, Maximum Allowable Offset: N1, Minimum area: N2, Resolve_errors

3\. Обновить поле AREA новыми значениями площади.

4\. Выбрать все полигоны у которых \[AREA\]\<N3

5\. Arctoolbox\\Eliminate (management). Eliminating polygon by border.

6\. Выбрать все полигоны у которых \[AREA\]\<N4

7\. Удалить выбранные

## <a id="Оригинальные_данные"></a>Оригинальные данные

Полигонов: 1506\
Узлов: 628363\
Размер shp-файла на диске: 10 138 369

[![Rusbounds-rosreestr-gen-03.gif](/images/wiki/rusbounds-rosreestr-gen/Rusbounds-rosreestr-gen-03.gif)](/images/wiki/rusbounds-rosreestr-gen/Rusbounds-rosreestr-gen-03.gif)

[Скачать оригинальные данные](/data/rusbounds-rosreestr-gen/regions2010_sib.7z)

## <a id="Уровни_генерализации_и_получение_упрощенных_данных"></a>Уровни генерализации и получение упрощенных данных

Основным параметром генерализации является пороговое расстояние между узлами (tolerance, maximum allowable offset) или параметр N1 выше, по которому уровни и получили свое название. Чем выше это значение, тем сильнее упрощение.

### <a id="Порог_1000_метров"></a>Порог 1000 метров

N1: 1000\
N2: 1000\
N3: 10000000\
N4: 10000000\
Полигонов: 428\
Узлов: 48007\
Размер shp-файла на диске: 792 208

[![Rusbounds-rosreestr-gen-04.gif](/images/wiki/rusbounds-rosreestr-gen/Rusbounds-rosreestr-gen-04.gif)](/images/wiki/rusbounds-rosreestr-gen/Rusbounds-rosreestr-gen-04.gif)

[Скачать данные](/data/rusbounds-rosreestr-gen/regions2010_sib_gen1.7z)

### <a id="Порог_5000_метров"></a>Порог 5000 метров

N1: 5000\
N2: 5000\
N3: 25000000\
N4: 25000000\
Полигонов: 208\
Узлов: 10801\
Размер shp-файла на диске: 184 584

[![Rusbounds-rosreestr-gen-01.gif](/images/wiki/rusbounds-rosreestr-gen/Rusbounds-rosreestr-gen-01.gif)](/images/wiki/rusbounds-rosreestr-gen/Rusbounds-rosreestr-gen-01.gif)

[Скачать данные](/data/rusbounds-rosreestr-gen/regions2010_sib_gen5.7z)

### <a id="Порог_10000_метров"></a>Порог 10000 метров

N1: 10000\
N2: 10000\
N3: 50000000\
N4: 50000000\
Полигонов: 209\
Узлов: 5896\
Размер shp-файла на диске: 106 172

[![Rusbounds-rosreestr-gen-02.gif](/images/wiki/rusbounds-rosreestr-gen/Rusbounds-rosreestr-gen-02.gif)](/images/wiki/rusbounds-rosreestr-gen/Rusbounds-rosreestr-gen-02.gif)

[Скачать данные](/data/rusbounds-rosreestr-gen/regions2010_sib_gen10.7z)

[Скачать данные - центроиды для субъектов федерации](/data/rusbounds-rosreestr-gen/region2010_centroid.zip)

## <a id="Ссылки_по_теме"></a>Ссылки по теме

- [Свободные данные по границам субъектов РФ](/qa/rusbounds-rosreestr/)
