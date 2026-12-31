---
title: 'Задачи на сфере: линейная засечка'
ann: 'Линейная засечка — это нахождение положения точки по координатам двух исходных пунктов и расстояниям от этих пунктов до определяемой точки.'
created: 2014-03-11
authors:
  - name: 'ErnieBoyd'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=10457'
forumThread: 16118
---

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Общие положения](#Общие_положения)
- [2 Постановка задачи](#Постановка_задачи)
- [3 Алгоритм](#Алгоритм)
- [4 Пример программной реализации](#Пример_программной_реализации)
- [5 Ссылки](#Ссылки)

## <a id="Общие_положения"></a>Общие положения

В качестве модели Земли принимается сфера с радиусом *R*, равным среднему радиусу земного эллипсоида. Аналогом прямой линии на плоскости является геодезическая линия на поверхности. На сфере геодезическая линия — дуга большого круга.

Введём следующие обозначения:

- *φ* — географическая широта,
- *λ* — географическая долгота,
- *α* — азимут дуги большого круга,
- *σ* — сферическое расстояние (длина дуги большого круга, выраженная в долях радиуса шара).

Линейное расстояние по дуге большого круга *s* связано со сферическим расстоянием *σ* формулой *s* = *R σ*.

## <a id="Постановка_задачи"></a>Постановка задачи

<dl><dt>Исходные данные</dt>
<dd>координаты пунктов <i>Q</i>₁, <i>Q</i>₂ — <i>φ</i>₁, <i>λ</i>₁, <i>φ</i>₂, <i>λ</i>₂,</dd>
<dd>расстояния от пунктов <i>Q</i>₁, <i>Q</i>₂ до точки <i>Q</i>₃ — <i>σ</i>₁₃, <i>σ</i>₂₃.</dd>
<dt>Определяемые величины</dt>
<dd>координаты точки <i>Q</i>₃ — <i>φ</i>₃, <i>λ</i>₃.</dd></dl>

## <a id="Алгоритм"></a>Алгоритм

<div class="thumb tright"><div class="thumbinner" style="width:292px;"><a href="/images/wiki/sphere-geodesic-linear-resection/Sphere-task-linear.png" class="image"><img alt="" src="/images/wiki/sphere-geodesic-linear-resection/Sphere-task-linear.png" decoding="async" width="290" height="290" class="thumbimage"></a>  <div class="thumbcaption">Линейная засечка</div></div></div>

Решение любого вида засечек сводится к нахождению полярных координат искомой точки, т.е. начального направления и расстояния на неё с одного из исходных пунктов. На конечном этапе координаты находятся из решения прямой геодезической задачи. Поскольку в линейной засечке расстояния *σ*₁₃ и *σ*₂₃ уже заданы, остаётся определить направление *α*₁₃ или *α*₂₃.

На рисунке синим цветом выделены заданные элементы сферических треугольников, красным цветом неизвестные, зелёным — вспомогательные элементы. Итак, в треугольнике *Q*₁*Q*₂*Q*₃ известны только два элемента — стороны *σ*₁₃ и *σ*₂₃. Из решения обратной геодезической задачи для пунктов *Q*₁, *Q*₂ можно получить недостающий третий элемент — расстояние *σ*₁₂, а также азимут *α*₁₂.

**Последовательность действий:**

1. решить обратную геодезическую задачу для *Q*₁, *Q*₂: по *φ*₁, *λ*₁, *φ*₂, *λ*₂ получить *α*₁₂, *σ*₁₂;
2. в треугольнике *Q*₁*Q*₂*Q*₃ по *σ*₁₂, *σ*₁₃, *σ*₂₃ вычислить угол *β*₁;
3. вычислить азимут *α*₁₃;
4. решить прямую геодезическую задачу для *Q*₁, *Q*₃: по *φ*₁, *λ*₁, *α*₁₃, *σ*₁₃ вычислить *φ*₃, *λ*₃.

Действия по первому и последнему пунктам рассмотрены в статьях [Задачи на сфере: обратная геодезическая задача](/qa/sphere-geodesic-invert-problem/) и [Задачи на сфере: прямая геодезическая задача](/qa/sphere-geodesic-direct-problem/).

Угол *β*₁ и азимут *α*₁₃ вычисляются по формулам:

<dl><dd><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle {\begin{aligned}\cos \beta _{1}&#x26;={\dfrac {\cos \sigma _{23}-\cos \sigma _{12}\cos \sigma _{13}}{\sin \sigma _{12}\sin \sigma _{13}}}\\\alpha _{13}&#x26;=\alpha _{12}\mp \beta _{1}\end{aligned}}}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<mrow class="MJX-TeXAtom-ORD">
<mtable columnalign="right left right left right left right left right left right left" rowspacing="3pt" columnspacing="0em 2em 0em 2em 0em 2em 0em 2em 0em 2em 0em" displaystyle="true">
<mtr>
<mtd>
<mi>cos</mi>
<mo>⁡</mo>
<msub>
<mi>β</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>1</mn>
</mrow>
</msub>
</mtd>
<mtd>
<mi></mi>
<mo>=</mo>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<mfrac>
<mrow>
<mi>cos</mi>
<mo>⁡</mo>
<msub>
<mi>σ</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>23</mn>
</mrow>
</msub>
<mo>−</mo>
<mi>cos</mi>
<mo>⁡</mo>
<msub>
<mi>σ</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>12</mn>
</mrow>
</msub>
<mi>cos</mi>
<mo>⁡</mo>
<msub>
<mi>σ</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>13</mn>
</mrow>
</msub>
</mrow>
<mrow>
<mi>sin</mi>
<mo>⁡</mo>
<msub>
<mi>σ</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>12</mn>
</mrow>
</msub>
<mi>sin</mi>
<mo>⁡</mo>
<msub>
<mi>σ</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>13</mn>
</mrow>
</msub>
</mrow>
</mfrac>
</mstyle>
</mrow>
</mtd>
</mtr>
<mtr>
<mtd>
<msub>
<mi>α</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>13</mn>
</mrow>
</msub>
</mtd>
<mtd>
<mi></mi>
<mo>=</mo>
<msub>
<mi>α</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>12</mn>
</mrow>
</msub>
<mo>∓</mo>
<msub>
<mi>β</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>1</mn>
</mrow>
</msub>
</mtd>
</mtr>
</mtable>
</mrow>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle {\begin{aligned}\cos \beta _{1}&#x26;={\dfrac {\cos \sigma _{23}-\cos \sigma _{12}\cos \sigma _{13}}{\sin \sigma _{12}\sin \sigma _{13}}}\\\alpha _{13}&#x26;=\alpha _{12}\mp \beta _{1}\end{aligned}}}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/74b93fbb9bf0ac6a32cec74df0b149e0e936f153.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -3.671ex; width:33.887ex; height:8.509ex;" alt="{\displaystyle {\begin{aligned}\cos \beta _{1}&#x26;={\dfrac {\cos \sigma _{23}-\cos \sigma _{12}\cos \sigma _{13}}{\sin \sigma _{12}\sin \sigma _{13}}}\\\alpha _{13}&#x26;=\alpha _{12}\mp \beta _{1}\end{aligned}}}"></span></dd></dl>

Если величина косинуса превышает единицу, задача поставлена некорректно, не выполняется закон «Длина стороны не может превышать сумму длин других сторон».

В общем случае имеется два решения, расположенных симметрично относительно большого круга *Q*₁*Q*₂. Следует явно определить, с какой стороны от направления *Q*₁*Q*₂ находится точка *Q*₃: если слева, как на рисунке, то в последней формуле ставим знак минус, если же справа — знак плюс.

## <a id="Пример_программной_реализации"></a>Пример программной реализации

Пример функции `SphereLinear` на языке Си, реализующей вышеизоложенный алгоритм:

```c
/*
 * Решение линейной засечки
 *
 * Аргументы исходные:
 *     pt1    - {широта, долгота} пункта Q1
 *     pt2    - {широта, долгота} пункта Q2
 *     dist13 - азимут направления Q1-Q3
 *     dist23 - азимут направления Q2-Q3
 *     clockwise - флаг направления:
 *                 0 - налево от линии Q1-Q2,
 *                 1 - направо от линии Q1-Q2
 *
 * Аргументы определяемые:
 *     pt3 - {широта, долгота} точки Q3
 */
int SphereLinear(double pt1[], double pt2[], double dist13, double dist23,
		 int right, double pt3[])
{
  double azi12, dist12, azi13;
  double cos_beta1;

  if (dist13 == 0.) {			      // Решение - точка Q1.
    pt3[0] = pt1[0];
    pt3[1] = pt1[1];
    return 0;
  } else if (dist23 == 0.) {		      // Решение - точка Q2.
    pt3[0] = pt2[0];
    pt3[1] = pt2[1];
    return 0;
  }

  SphereInverse(pt1, pt2, &azi12, &dist12);
  cos_beta1 = (cos(dist23) - cos(dist12) * cos(dist13))
    / (sin(dist12) * sin(dist13));
  if (fabs(cos_beta1) > 1.)		      // Решение не существует.
    return -1;
  azi13 = clockwise ? azi12 + acos(cos_beta1) : azi12 - acos(cos_beta1);
  SphereDirect(pt1, azi13, dist13, pt3);

  return 0;
}
```

Этот код находится в архиве [Sph.zip](/images/wiki/_shared/Sph.zip "Sph.zip") в файле **sph.c**. Кроме того, в файл **sph.h** включены следующие определения:

```c
#define A_E 6371.0				// радиус Земли в километрах
#define Degrees(x) (x * 57.29577951308232)	// радианы -> градусы
#define Radians(x) (x / 57.29577951308232)	// градусы -> радианы
```

Теперь напишем программу, которая обращается к функции `SphereLinear` для решения линейной засечки:

```c
#include <stdio.h>
#include <stdlib.h>
#include "sph.h"

int main(int argc, char *argv[])
{
  char buf[1024];
  double pt1[2], pt2[2], pt3[2];
  double lat1, lon1, lat2, lon2, dist13, dist23;
  int clockwise;

  while (fgets(buf, 1024, stdin) != NULL) {
    sscanf(buf, "%lf %lf %lf %lf %lf %lf %d",
	   &lat1, &lon1, &lat2, &lon2, &dist13, &dist23, &clockwise);
    pt1[0] = Radians(lat1);
    pt1[1] = Radians(lon1);
    pt2[0] = Radians(lat2);
    pt2[1] = Radians(lon2);
    if (SphereLinear(pt1, pt2, dist13 / A_E, dist23 / A_E, clockwise, pt3))
      puts("\t"); /* Решений нет */
    else
      printf("%f\t%f\n", Degrees(pt3[0]), Degrees(pt3[1]));
  }
  return 0;
}
```

В архиве [Sph.zip](/images/wiki/_shared/Sph.zip "Sph.zip") этот код находится в файле **lin.c**. Создадим исполняемый модуль **lin** компилятором **gcc**:

```bash
$ gcc -o lin lin.c sph.c -lm
```

Впрочем, в архиве есть **Makefile**. Для MS Windows готовую программу **lin.exe** можно найти в архиве [Sph-win32.zip](/images/wiki/_shared/Sph-win32.zip "Sph-win32.zip").

Программа читает данные из стандартного ввода консоли и отправляет результаты на стандартный вывод. Для чтения и записи файлов используются символы перенаправления потока «\>» и «\<» соответственно. Из каждой строки ввода программа считывает координаты первого и второго пунктов *φ*₁, *λ*₁, *φ*₂, *λ*₂ в градусах, расстояния *σ*₁₃ и *σ*₂₃ в километрах (точнее, в единицах константы `A_E`) и признак направления (0 — налево от линии *Q*₁*Q*₂, 1 — направо); решает линейную засечку; выводит в строку вывода координаты третьей точки *φ*₃, *λ*₃ в градусах.

Создадим файл **lin.dat**, содержащий одну строку данных:

```
30 0 60 30 5001.1309 1722.9431 1
```

После запуска программы

```bash
$ lin < lin.dat
```

получим *φ*₃, *λ*₃:

```
52.000001 54.000000
```

В архиве [Sph-py.zip](/images/wiki/_shared/Sph-py.zip "Sph-py.zip") находится код на языке Питон. Выполнение скрипта в командной консоли:

```bash
$ python lin.py lin.dat
```

## <a id="Ссылки"></a>Ссылки

- [Вычисление расстояния и начального азимута между двумя точками на сфере](/qa/great-circles/)
- [Вычисление угла образованного тремя точками на сфере](/qa/angles-sphere/)
- [Задачи на сфере: обратная геодезическая задача](/qa/sphere-geodesic-invert-problem/)
- [Задачи на сфере: прямая геодезическая задача](/qa/sphere-geodesic-direct-problem/)
- [Задачи на сфере: угловая засечка](/qa/sphere-geodesic-angular-resection/)
- [Краткий справочник по сферической тригонометрии](http://www.pm298.ru/sferich.php)
- [Earth radius](http://en.wikipedia.org/wiki/Earth_radius)
- [Степанов Н. Н. Сферическая тригонометрия](/docs/books/sphere-trigonometry/sphere-trigonometry.rar)
