---
title: 'Карта мира с произвольным центральным меридианом в MapInfo'
ann: 'Статья представляет собой пошаговое руководство для пользователей MapInfo по подготовке карты мира для отображения в проекциях с меридианом, отличающимся от среднего меридиана имеющихся слоёв.'
created: 2013-03-24
authors:
  - name: 'ErnieBoyd'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=10457'
forumThread: 13195
---

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Введение](#Введение)
  - [1.1 Данные](#Данные)
  - [1.2 Постановка задачи](#Постановка_задачи)
- [2 Построение карты с помощью программы PacWorld](#Построение_карты_с_помощью_программы_PacWorld)
- [3 Построение карты вручную](#Построение_карты_вручную)
  - [3.1 Конструирование координатной сетки и «океана»](#Конструирование_координатной_сетки_и_«океана»)
  - [3.2 Разрезание слоя](#Разрезание_слоя)
  - [3.3 Перемещение половины слоя на 360°](#Перемещение_половины_слоя_на_360°)
  - [3.4 Воссоединение слоя](#Воссоединение_слоя)
  - [3.5 Отображение карты в проекциях](#Отображение_карты_в_проекциях)
- [4 Заключение](#Заключение)
- [5 Ссылки](#Ссылки)

## <a id="Введение"></a>Введение

Опишем проблему парой картинок. Предположим, нужно отобразить стандартную карту мира в проекции Робинсона с центральным меридианом 150° з. д.

<div class="thumb tnone"><div class="thumbinner" style="width:482px;"><a href="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_01.png" class="image"><img alt="" src="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_01.png" decoding="async" width="480" height="300" class="thumbimage"></a>  <div class="thumbcaption">Так рисует карту MapInfo</div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:482px;"><a href="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_42.png" class="image"><img alt="" src="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_42.png" decoding="async" width="480" height="301" class="thumbimage"></a>  <div class="thumbcaption">Такую карту хотелось бы видеть</div></div></div>

Очевидно, MapInfo, как многие другие ГИС, при отображении карты в какой-либо проекции не оборачивает отображаемые слои вокруг меридиана-антипода, который отстоит на 180° от центрального. Это позволяет создавать карты мира, разрезанные по произвольной линии, например, линии смены дат. Однако для пользователя свобода, как обычно, идёт рука об руку с дополнительными хлопотами. Если имеющаяся в наличии карта должна быть отображена в форме милой глазу симметричной фигуры в проекции, центральный меридиан которой отличается от среднего меридиана исходной карты, то картографу для этого придётся приложить некоторые усилия.

### <a id="Данные"></a>Данные

В качестве тестового материала используем карту мира [GSHHG](http://www.soest.hawaii.edu/pwessel/gshhg/), которая распространяется под лицензией LGPL. Эта карта развивается как географическая основа открытого проекта [GMT](http://www.soest.hawaii.edu/gmt/). GMT умеет оборачивать данные вокруг меридиана-антипода, поэтому слои карты в «родном» формате не содержат разрезанных объектов. Однако при экспорте слоёв в формат ESRI shapefiles полигоны под меридианом 180° разрезаются на восточную и западную часть, что даёт карту в стандартном диапазоне долгот ±180°. Для демонстрации возьмём из GSHHG несколько слоёв грубого (crude) разрешения.

### <a id="Постановка_задачи"></a>Постановка задачи

Наша задача - отобразить карту в паре проекций с центральным меридианом 150° з. д. Для достижения этой цели создадим новые слои в диапазоне долгот от 330° з. д. до 30° в. д. Кроме того, дополним карту слоями сетки параллелей и меридианов **grid15** и «океана» **ocean**.

## <a id="Построение_карты_с_помощью_программы_PacWorld"></a>Построение карты с помощью программы PacWorld

Утилита [PacWorld](http://www.mapinfotools.com/index.php?option=com_sobi2&amp;sobi2Task=sobi2Details&amp;catid=2&amp;sobi2Id=380&amp;Itemid=72) от IAA Pty Ltd решает задачу преобразования карты из стандартного диапазона долгот в диапазон 0°–360°. Поскольку она доступна в кодах MapBasic, можно модифицировать её для работы с произвольным центральным меридианом.

Алгоритм работы начинается с создания полигона, одной из сторон которого является начальный меридиан. Объекты слоя разрезается этим полигоном. Затем объекты западного полушария модифицируются: каждый узел перемещается на 360° к востоку.

Недостатки **PacWorld**, помимо упомянутой жёсткой привязки к меридиану 180° в. д.:

- разрезы материков на краю карты отображаются в проекциях несглаженными прямыми отрезками; — легко исправить, запрограммировав вставку промежуточных узлов в сторону полигона, образованную начальным меридианом;
- некорректно трансформируется Антарктида; — можно обойти эту проблему через конвертирование полигона в полилинию и обратно с некоторым редактированием;
- зависание при переносе объектов с большим количеством узлов; с картой GSHHG это происходит уже для слоя континентов со средним (intermediate) разрешением; похоже, дело в принципиальной ограниченности ресурсов, выделяемых программам MapBasic; — фатальный недостаток.

Главная проблема с зависанием связана не с процедурой разрезания. Зависание происходит в процессе перемещения узлов. Можно модифицировать **PacWorld** так, чтобы он только разрезал объекты, а перемещение осуществить другими средствами. Однако с методической точки зрения полезно поработать руками.

## <a id="Построение_карты_вручную"></a>Построение карты вручную

### <a id="Конструирование_координатной_сетки_и_«океана»"></a>Конструирование координатной сетки и «океана»

Построим слой параллелей и меридианов **grid15** программой **GridMaker**, входящей в набор стандартных утилит MapInfo. Используем четыре линии по контуру для создания слоя «океана» **ocean**.

| <div class="thumb tnone"><div class="thumbinner" style="width:122px;"><a href="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_02.png" class="image"><img alt="" src="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_02.png" decoding="async" width="120" height="141" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_02.png" class="internal" title="Увеличить"></a></div>Диалог GridMaker: параметры введены</div></div></div> | <div class="thumb tnone"><div class="thumbinner" style="width:162px;"><a href="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_03.png" class="image"><img alt="" src="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_03.png" decoding="async" width="160" height="100" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_03.png" class="internal" title="Увеличить"></a></div>Слой grid15 создан</div></div></div> | <div class="thumb tnone"><div class="thumbinner" style="width:162px;"><a href="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_04.png" class="image"><img alt="" src="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_04.png" decoding="async" width="160" height="100" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_04.png" class="internal" title="Увеличить"></a></div>Выделим крайние линии</div></div></div> |
| --- | --- | --- |
| <div class="thumb tnone"><div class="thumbinner" style="width:162px;"><a href="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_05.png" class="image"><img alt="" src="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_05.png" decoding="async" width="160" height="100" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_05.png" class="internal" title="Увеличить"></a></div>Скопируем в косметический слой</div></div></div> | <div class="thumb tnone"><div class="thumbinner" style="width:162px;"><a href="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_08.png" class="image"><img alt="" src="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_08.png" decoding="async" width="160" height="100" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_08.png" class="internal" title="Увеличить"></a></div>Объединим и превратим в полигон</div></div></div> | <div class="thumb tnone"><div class="thumbinner" style="width:162px;"><a href="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_11.png" class="image"><img alt="" src="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_11.png" decoding="async" width="160" height="100" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_11.png" class="internal" title="Увеличить"></a></div>Сохраним косметику в слой <b>ocean</b></div></div></div> |

### <a id="Разрезание_слоя"></a>Разрезание слоя

Разрежем слой континентов и островов **GSHHS_c_L1** на две половины полигоном слоя **ocean**. Часть, попадающую на полигон (и, следовательно, на будущую карту), сохраним как новый слой с прежним именем **GSHHS_c_L1** в другую папку. Часть, не попадающую на полигон, экспортируем в файл формата MIF/MID под именем **GSHHS_c_L1_1.MIF**.

| <div class="thumb tnone"><div class="thumbinner" style="width:302px;"><a href="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_17.png" class="image"><img alt="" src="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_17.png" decoding="async" width="300" height="188" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_17.png" class="internal" title="Увеличить"></a></div>Откроем ocean и исходный слой островов GSHHS_c_L1</div></div></div> | <div class="thumb tnone"><div class="thumbinner" style="width:302px;"><a href="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_18.png" class="image"><img alt="" src="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_18.png" decoding="async" width="300" height="188" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_18.png" class="internal" title="Увеличить"></a></div>Выделим все объекты слоя островов</div></div></div> | <div class="thumb tnone"><div class="thumbinner" style="width:302px;"><a href="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_19.png" class="image"><img alt="" src="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_19.png" decoding="async" width="300" height="188" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_19.png" class="internal" title="Увеличить"></a></div>Перейдём в режим выбора изменяющих объектов</div></div></div> |
| --- | --- | --- |
| <div class="thumb tnone"><div class="thumbinner" style="width:302px;"><a href="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_20.png" class="image"><img alt="" src="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_20.png" decoding="async" width="300" height="188" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_20.png" class="internal" title="Увеличить"></a></div>Укажем <b>ocean</b> в качестве изменяющего объекта</div></div></div> | <div class="thumb tnone"><div class="thumbinner" style="width:302px;"><a href="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_22.png" class="image"><img alt="" src="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_22.png" decoding="async" width="300" height="188" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_22.png" class="internal" title="Увеличить"></a></div>После команды [Erase Outside] сохраним объекты в новый слой <b>GSHHS_c_L1</b>; восстановим таблицу</div></div></div> | <div class="thumb tnone"><div class="thumbinner" style="width:302px;"><a href="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_27.png" class="image"><img alt="" src="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_27.png" decoding="async" width="300" height="188" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_27.png" class="internal" title="Увеличить"></a></div>Повторим действия с выделениями; после команды [Erase] экспортируем объекты в файл MIF</div></div></div> |

### <a id="Перемещение_половины_слоя_на_360°"></a>Перемещение половины слоя на 360°

Чтобы объекты из файла **GSHHS_c_L1_1.MIF** оказались на своих местах на будущей карте, их необходимо перенести на 360° к западу. К сожалению, перенести объекты ровно на заданное число градусов по долготе или широте в MapInfo практически невозможно. Мы слукавили, говоря о построении карты вручную от начала и до конца.

Приведём листинг программы, которая смещает объекты файла MIF/MID на заданные приращения координат ∆*X* и ∆*Y*:

```c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define NKEYS 12
#define STRMAX 1024

/* ========================================================================== *
 * shiftxy
 *
 * Программа считывает объекты из одного файла MIF,
 * сдвигает их на dx, dy в координатных единицах слоя и
 * записывает в другой файл MIF.
 *
 * Usage: shiftxy <input> <output> <dx> <dy>
 *
 * Действия с файлами MID не выполняются,
 * просто используйте оригинал после копирования или перименования.
 * -------------------------------------------------------------------------- */
int main(int argc, char *argv[])
{
  char buf[STRMAX], w[8][128];
  char *keyword[NKEYS] = {
    "Arc", "Ellipse", "Line", "Pline", "Point", "Region", "Rect",
    "Roundrect", "Text", "Multipoint", "Center", "Multiple"
  };
  double dx, dy, x, y, x2, y2;
  int nsec, npt, t, k;
  FILE *fp0, *fp1;

  if (argc < 5) {
    puts("usage: shiftxy <input> <output> <dx> <dy>");
    exit(EXIT_SUCCESS);
  }
  if ((fp0 = fopen(argv[1], "r")) == NULL) {
    fprintf(stderr, "can't open %s\n", argv[1]);
    exit(EXIT_FAILURE);
  }
  if ((fp1 = fopen(argv[2], "w")) == NULL) {
    fprintf(stderr, "can't create %s\n", argv[2]);
    exit(EXIT_FAILURE);
  }
  dx = atof(argv[3]);
  dy = atof(argv[4]);
  nsec = npt = t = 0;
  while (fgets(buf, STRMAX, fp0) != NULL) {
    if (npt == 0) {
      if (nsec == 0) {
	switch (t) {
	case 2: /* Text string */
	  fputs(buf, fp1);
	  t = 1;
	  break;
	case 1: /* Text bbox */
	  sscanf(buf, "%s %s %s %s", w[0], w[1], w[2], w[3]);
	  x = atof(w[0]) + dx;
	  y = atof(w[1]) + dy;
	  x2 = atof(w[2]) + dx;
	  y2 = atof(w[3]) + dy;
	  fprintf(fp1, "    %f %f %f %f\n", x, y, x2, y2);
	  t = 0;
	  break;
	default:
	  sscanf(buf, "%s %s %s %s %s %s %s",
		 w[0], w[1], w[2], w[3], w[4], w[5], w[6]);
	  for (k = 0; k < NKEYS - 1; k++) {
	    if (strcmp(w[0], keyword[k]) == 0)
	      break;
	  }
	  switch (k) {
	  case 8: /* "Text" */
	    t = 2;
	    fputs(buf, fp1);
	    break;
	  case 9: /* "Multipoint" */
	    npt = atoi(w[1]);
	    fputs(buf, fp1);
	    break;
	  case 5: /* "Region" */
	    nsec = atoi(w[1]);
	    fputs(buf, fp1);
	    break;
	  case 3: /* "Pline" */
	    if (strcmp(w[1], keyword[NKEYS - 1]) == 0) /* "Pline Multiple" */
	      nsec = atoi(w[2]);
	    else
	      npt = atoi(w[1]);
	    fputs(buf, fp1);
	    break;
	  case 4: /* "Point" */
	    x = atof(w[1]) + dx;
	    y = atof(w[2]) + dy;
	    fprintf(fp1, "%s %f %f\n", w[0], x, y);
	    break;
	  case 10: /* "Center" */
	    x = atof(w[1]) + dx;
	    y = atof(w[2]) + dy;
	    fprintf(fp1, "    %s %f %f\n", w[0], x, y);
	    break;
	  case 1: /* "Ellipse" */
	  case 2: /* "Line" */
	  case 6: /* "Rect" */
	    x = atof(w[1]) + dx;
	    y = atof(w[2]) + dy;
	    x2 = atof(w[3]) + dx;
	    y2 = atof(w[4]) + dy;
	    fprintf(fp1, "%s %f %f %f %f\n",
		    w[0], x, y, x2, y2);
	    break;
	  case 7: /* "Roundrect" */
	    x = atof(w[1]) + dx;
	    y = atof(w[2]) + dy;
	    x2 = atof(w[3]) + dx;
	    y2 = atof(w[4]) + dy;
	    fprintf(fp1, "%s %f %f %f %f %s\n",
		    w[0], x, y, x2, y2, w[5]);
	    break;
	  case 0: /* "Arc" */
	    x = atof(w[1]) + dx;
	    y = atof(w[2]) + dy;
	    x2 = atof(w[3]) + dx;
	    y2 = atof(w[4]) + dy;
	    fprintf(fp1, "%s %f %f %f %f %s %s\n",
		    w[0], x, y, x2, y2, w[5], w[6]);
	    break;
	  default:
	    fputs(buf, fp1);
	  }
	}
      } else {
	npt = atoi(buf);
	fputs(buf, fp1);
	nsec--;
      }
    } else {
      sscanf(buf, "%s %s", w[0], w[1]);
      x = atof(w[0]) + dx;
      y = atof(w[1]) + dy;
      fprintf(fp1, "%f %f\n", x, y);
      npt--;
    }
  }
  fclose(fp1);
  fclose(fp0);
  return 0;
}
/* ========================================================================== */
```

Сохраним код в файл **shiftxy.c**. Исполняемый модуль можно создать, например, компилятором **gcc**:

```bash
$ gcc -o shiftxy shiftxy.c
```

Для MS Windows можно загрузить уже скомпилированную [программу](/images/wiki/mapinfo-worldmap-custom-meridian/Shiftxy.zip "Shiftxy.zip").

Утилита **shiftxy** запускается в командной строке с четырьмя аргументами: имя входного файла MIF, имя выходного файла MIF, сдвиг ∆*X*, сдвиг ∆*Y*. Переместим объекты **GSHHS_c_L1_1.MIF** на 360 координатных единиц слоя к западу и запишем в **GSHHS_c_L1_2.MIF**:

```bash
shiftxy GSHHS_c_L1_1.MIF GSHHS_c_L1_2.MIF -360 0
```

Создадим файл **GSHHS_c_L1_2.MID** из **GSHHS_c_L1_2.MID** копированием или переименованием:

```bash
copy GSHHS_c_L1_1.MID GSHHS_c_L1_2.MID
```

Теперь понятно, зачем мы экспортировали в MIF вместо сохранения в нормальный слой.

### <a id="Воссоединение_слоя"></a>Воссоединение слоя

Импортируем новый MIF с передвинутыми объектами и сольём его с новым слоем **GSHHS_c_L1**:

<table cellspacing="10">
<tbody><tr valign="top">
<td><div class="center"><div class="thumb tnone"><div class="thumbinner" style="width:162px;"><a href="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_34.png" class="image"><img alt="" src="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_34.png" decoding="async" width="160" height="100" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_34.png" class="internal" title="Увеличить"></a></div>Откроем новый слой <b>GSHHS_c_L1</b></div></div></div></div>
</td>
<td><div class="center"><div class="thumb tnone"><div class="thumbinner" style="width:162px;"><a href="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_37.png" class="image"><img alt="" src="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_37.png" decoding="async" width="160" height="100" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_37.png" class="internal" title="Увеличить"></a></div>Импортируем <b>GSHHS_c_L1_2.MIF</b> в <b>GSHHS_c_L1_2</b></div></div></div></div>
</td>
<td><div class="center"><div class="thumb tnone"><div class="thumbinner" style="width:122px;"><a href="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_39.png" class="image"><img alt="" src="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_39.png" decoding="async" width="120" height="50" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_39.png" class="internal" title="Увеличить"></a></div>Добавим записи и объекты <b>GSHHS_c_L1_2</b> к <b>GSHHS_c_L1</b></div></div></div></div>
</td>
<td><div class="center"><div class="thumb tnone"><div class="thumbinner" style="width:162px;"><a href="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_40.png" class="image"><img alt="" src="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_40.png" decoding="async" width="160" height="100" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_40.png" class="internal" title="Увеличить"></a></div>Слой <b>GSHHS_c_L1</b> со средним меридианом 150° з. д. готов</div></div></div></div>
</td></tr></tbody></table>

### <a id="Отображение_карты_в_проекциях"></a>Отображение карты в проекциях

Повторим описанные действия с несколькими слоями GSHHG, содержащими водоёмы, реки и сухопутные границы, чтобы получить в результате готовую карту.

<div class="thumb tnone"><div class="thumbinner" style="width:482px;"><a href="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_41.png" class="image"><img alt="" src="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_41.png" decoding="async" width="480" height="301" class="thumbimage"></a>  <div class="thumbcaption">Карта из преобразованных слоёв</div></div></div>

Добавим в файл **MAPINFOW.PRJ** описание проекций Мольвейде и Робинсона с центральным меридианом 150° з. д.:

```
"Mollweide (Equal-Area) 150W WGS84", 13, 104, 7, -150
"Robinson 150W WGS84", 12, 104, 7, -150
```

Отобразим полученные слои в заданных проекциях:

<div class="thumb tnone"><div class="thumbinner" style="width:482px;"><a href="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_42.png" class="image"><img alt="" src="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_42.png" decoding="async" width="480" height="301" class="thumbimage"></a>  <div class="thumbcaption">Карта в проекции Робинсона</div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:482px;"><a href="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_43.png" class="image"><img alt="" src="/images/wiki/mapinfo-worldmap-custom-meridian/Non-std_map_43.png" decoding="async" width="480" height="301" class="thumbimage"></a>  <div class="thumbcaption">Карта в проекции Мольвейде</div></div></div>

## <a id="Заключение"></a>Заключение

Предложенная последовательность действий позволяет получить набор слоёв со средним меридианом, совпадающим с центральным меридианом проекции. Можно усложнить задачу, заменив меридиан сворачивания более сложной линией.

Если подобные задачи возникают часто и связаны с данными больших объёмов, имеет смысл автоматизировать процесс, скажем, написав программу на языке C++ с MapInfo API.

## <a id="Ссылки"></a>Ссылки

- [MapInfo Professional Documentation](http://www.pbinsight.com/support/product-documentation/details/mapinfo-professional)
- [GSHHG — A Global Self-consistent, Hierarchical, High-resolution Geography Database, Paul Wessel, Walter H. F. Smith](http://www.soest.hawaii.edu/pwessel/gshhg/)
- [PacWorld](http://www.mapinfotools.com/index.php?option=com_sobi2&amp;sobi2Task=sobi2Details&amp;catid=2&amp;sobi2Id=380&amp;Itemid=72)
