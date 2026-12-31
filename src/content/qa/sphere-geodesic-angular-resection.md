---
title: 'Задачи на сфере: угловая засечка'
ann: 'Угловая засечка — это нахождение положения точки по координатам двух исходных пунктов и значениям азимутов направлений с этих пунктов на определяемую точку.'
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
<dd>начальные направления с пунктов <i>Q</i>₁, <i>Q</i>₂ на точку <i>Q</i>₃ — <i>α</i>₁₃, <i>α</i>₂₃.</dd>
<dt>Определяемые величины</dt>
<dd>координаты точки <i>Q</i>₃ — <i>φ</i>₃, <i>λ</i>₃.</dd></dl>

## <a id="Алгоритм"></a>Алгоритм

<div class="thumb tright"><div class="thumbinner" style="width:292px;"><a href="/images/wiki/sphere-geodesic-angular-resection/Sphere-task-angular.png" class="image"><img alt="" src="/images/wiki/sphere-geodesic-angular-resection/Sphere-task-angular.png" decoding="async" width="290" height="290" class="thumbimage"></a>  <div class="thumbcaption">Угловая засечка</div></div></div>

Решение любого вида засечек сводится к нахождению полярных координат искомой точки, т.е. начального направления и расстояния на неё с одного из исходных пунктов. На конечном этапе координаты находятся из решения прямой геодезической задачи. Поскольку в угловой засечке направления *α*₁₃ и *α*₂₃ уже заданы, остаётся определить расстояние *σ*₁₃ или *σ*₂₃.

На рисунке синим цветом выделены заданные элементы сферических треугольников, красным цветом неизвестные, зелёным — вспомогательные элементы. Очевидно, в треугольнике *Q*₁*Q*₂*Q*₃ нет ни одного известного элемента. Однако из решения обратной геодезической задачи для пунктов *Q*₁, *Q*₂ могут быть получены расстояние *σ*₁₂, а также азимуты *α*₁₂ и *α*₂₁, после чего углы *β*₁ и *β*₂ вычисляются как разности азимутов при соответствующих пунктах. Далее из решения треугольника *Q*₁*Q*₂*Q*₃ найдём сторону *σ*₁₃.

**Последовательность действий:**

1. решить обратную геодезическую задачу для *Q*₁, *Q*₂: по *φ*₁, *λ*₁, *φ*₂, *λ*₂ получить *α*₁₂, *α*₂₁, *σ*₁₂;
2. вычислить углы *β*₁, *β*₂;
3. в треугольнике *Q*₁*Q*₂*Q*₃ по *σ*₁₂, *β*₁, *β*₂ вычислить *σ*₁₃;
4. решить прямую геодезическую задачу для *Q*₁, *Q*₃: по *φ*₁, *λ*₁, *α*₁₃, *σ*₁₃ вычислить *φ*₃, *λ*₃.

Действия по первому и последнему пунктам рассмотрены в статьях [Задачи на сфере: обратная геодезическая задача](/qa/sphere-geodesic-invert-problem/) и [Задачи на сфере: прямая геодезическая задача](/qa/sphere-geodesic-direct-problem/).

Углы *β*₁, *β*₂ и длина *σ*₁₃ вычисляются по формулам:

<dl><dd><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle {\begin{aligned}\beta _{1}&#x26;=\alpha _{12}-\alpha _{13}\\\beta _{2}&#x26;=\alpha _{23}-\alpha _{21}\\\sigma _{13}&#x26;=\operatorname {arctg\,} {\dfrac {\sin \beta _{2}\sin \sigma _{12}}{\cos \beta _{2}\sin \beta _{1}+\sin \beta _{2}\cos \beta _{1}\cos \sigma _{12}}}\end{aligned}}}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<mrow class="MJX-TeXAtom-ORD">
<mtable columnalign="right left right left right left right left right left right left" rowspacing="3pt" columnspacing="0em 2em 0em 2em 0em 2em 0em 2em 0em 2em 0em" displaystyle="true">
<mtr>
<mtd>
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
<msub>
<mi>α</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>12</mn>
</mrow>
</msub>
<mo>−</mo>
<msub>
<mi>α</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>13</mn>
</mrow>
</msub>
</mtd>
</mtr>
<mtr>
<mtd>
<msub>
<mi>β</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msub>
</mtd>
<mtd>
<mi></mi>
<mo>=</mo>
<msub>
<mi>α</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>23</mn>
</mrow>
</msub>
<mo>−</mo>
<msub>
<mi>α</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>21</mn>
</mrow>
</msub>
</mtd>
</mtr>
<mtr>
<mtd>
<msub>
<mi>σ</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>13</mn>
</mrow>
</msub>
</mtd>
<mtd>
<mi></mi>
<mo>=</mo>
<mrow class="MJX-TeXAtom-OP MJX-fixedlimits">
<mi mathvariant="normal">a</mi>
<mi mathvariant="normal">r</mi>
<mi mathvariant="normal">c</mi>
<mi mathvariant="normal">t</mi>
<mi mathvariant="normal">g</mi>
<mspace width="thinmathspace"></mspace>
</mrow>
<mo>⁡</mo>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<mfrac>
<mrow>
<mi>sin</mi>
<mo>⁡</mo>
<msub>
<mi>β</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msub>
<mi>sin</mi>
<mo>⁡</mo>
<msub>
<mi>σ</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>12</mn>
</mrow>
</msub>
</mrow>
<mrow>
<mi>cos</mi>
<mo>⁡</mo>
<msub>
<mi>β</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msub>
<mi>sin</mi>
<mo>⁡</mo>
<msub>
<mi>β</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>1</mn>
</mrow>
</msub>
<mo>+</mo>
<mi>sin</mi>
<mo>⁡</mo>
<msub>
<mi>β</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msub>
<mi>cos</mi>
<mo>⁡</mo>
<msub>
<mi>β</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>1</mn>
</mrow>
</msub>
<mi>cos</mi>
<mo>⁡</mo>
<msub>
<mi>σ</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>12</mn>
</mrow>
</msub>
</mrow>
</mfrac>
</mstyle>
</mrow>
</mtd>
</mtr>
</mtable>
</mrow>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle {\begin{aligned}\beta _{1}&#x26;=\alpha _{12}-\alpha _{13}\\\beta _{2}&#x26;=\alpha _{23}-\alpha _{21}\\\sigma _{13}&#x26;=\operatorname {arctg\,} {\dfrac {\sin \beta _{2}\sin \sigma _{12}}{\cos \beta _{2}\sin \beta _{1}+\sin \beta _{2}\cos \beta _{1}\cos \sigma _{12}}}\end{aligned}}}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/4da362d836266556e52440f4ef14892691396b22.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -5.338ex; width:47.503ex; height:11.843ex;" alt="{\displaystyle {\begin{aligned}\beta _{1}&#x26;=\alpha _{12}-\alpha _{13}\\\beta _{2}&#x26;=\alpha _{23}-\alpha _{21}\\\sigma _{13}&#x26;=\operatorname {arctg\,} {\dfrac {\sin \beta _{2}\sin \sigma _{12}}{\cos \beta _{2}\sin \beta _{1}+\sin \beta _{2}\cos \beta _{1}\cos \sigma _{12}}}\end{aligned}}}"></span></dd></dl>

Правда, до вычисления длины *σ*₁₃ необходимо проанализировать полученные значения углов *β*₁ и *β*₂. Ниже в коде функции можно увидеть пример такого анализа:

- если линии *Q*₁*Q*₃ и *Q*₂*Q*₃ совпадают с *Q*₁*Q*₂, решение не определено, т.к. решением может быть любая точка геодезической линии *Q*₁*Q*₂;
- если одна из линий *Q*₁*Q*₃ и *Q*₂*Q*₃ совпадает с *Q*₁*Q*₂, а другая нет, решением является пункт, из которого выходит другая;
- если линии *Q*₁*Q*₃ и *Q*₂*Q*₃ уходят в разные полушария от *Q*₁*Q*₂, функция находит ближайшее к *Q*₁*Q*₂ «ложное пересечение» этих линий.

Здесь необходимо пояснить, что на сфере две несовпадающие геодезические линии всегда пересекаются в двух точках-антиподах. В традиционной постановке задачи направление на нужное пересечение задаётся явно. Если же прямое и обратное направления по условию равнозначны, возникает вопрос выбора одного из антиподов: *φ*₃, *λ*₃ или *φ*₃′ = −*φ*₃, *λ*₃′ = *λ*₃ ± 180°.

## <a id="Пример_программной_реализации"></a>Пример программной реализации

Пример функции `SphereAngular` на языке Си, реализующей вышеизоложенный алгоритм:

```c
/*
 * Решение угловой засечки
 *
 * Аргументы исходные:
 *     pt1   - {широта, долгота} пункта Q1
 *     pt2   - {широта, долгота} пункта Q2
 *     azi13 - азимут направления Q1-Q3
 *     azi23 - азимут направления Q2-Q3
 *
 * Аргументы определяемые:
 *     pt3 - {широта, долгота} точки Q3
 */
int SphereAngular(double pt1[], double pt2[], double azi13, double azi23,
		  double pt3[])
{
  double azi12, dist12, azi21, dist13;
  double cos_beta1, sin_beta1, cos_beta2, sin_beta2, cos_dist12, sin_dist12;

  SphereInverse(pt2, pt1, &azi21, &dist12);
  SphereInverse(pt1, pt2, &azi12, &dist12);
  cos_beta1 = cos(azi13 - azi12);
  sin_beta1 = sin(azi13 - azi12);
  cos_beta2 = cos(azi21 - azi23);
  sin_beta2 = sin(azi21 - azi23);
  cos_dist12 = cos(dist12);
  sin_dist12 = sin(dist12);

  if (sin_beta1 == 0. && sin_beta2 == 0.)     // Решение - любая точка
    return -1;				      //   на большом круге Q1-Q2.
  else if (sin_beta1 == 0.) {
    pt3[0] = pt2[0];			      // Решение - точка Q2.
    pt3[1] = pt2[1];
    return 0;
  } else if (sin_beta2 == 0.) {		      // Решение - точка Q1.
    pt3[0] = pt1[0];
    pt3[1] = pt1[1];
    return 0;
  } else if (sin_beta1 * sin_beta2 < 0.) {    // Лучи Q1-Q3 и Q2-Q3 направлены
    if (fabs(sin_beta1) >= fabs(sin_beta2)) { //   в разные полусферы.
      cos_beta2 = -cos_beta2;		      // Выберем ближайшее решение:
      sin_beta2 = -sin_beta2;		      //   развернём луч Q2-Q3 на 180°;
    } else {				      //     иначе
      cos_beta1 = -cos_beta1;		      //   развернём луч Q1-Q3 на 180°.
      sin_beta1 = -sin_beta1;
    }
  }
  dist13 = atan2(fabs(sin_beta2) * sin_dist12,
		 cos_beta2 * fabs(sin_beta1)
		 + fabs(sin_beta2) * cos_beta1 * cos_dist12);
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

Теперь напишем программу, которая обращается к функции `SphereAngular` для решения угловой засечки:

```c
#include <stdio.h>
#include <stdlib.h>
#include "sph.h"

int main(int argc, char *argv[])
{
  char buf[1024];
  double pt1[2], pt2[2], pt3[2];
  double lat1, lon1, lat2, lon2, azi13, azi23;

  while (fgets(buf, 1024, stdin) != NULL) {
    sscanf(buf, "%lf %lf %lf %lf %lf %lf",
	   &lat1, &lon1, &lat2, &lon2, &azi13, &azi23);
    pt1[0] = Radians(lat1);
    pt1[1] = Radians(lon1);
    pt2[0] = Radians(lat2);
    pt2[1] = Radians(lon2);
    if (SphereAngular(pt1, pt2, Radians(azi13), Radians(azi23), pt3))
      puts("\t"); /* Бесконечно много решений на большом круге Q1-Q2 */
    else
      printf("%f\t%f\n", Degrees(pt3[0]), Degrees(pt3[1]));
  }
  return 0;
}
```

В архиве [Sph.zip](/images/wiki/_shared/Sph.zip "Sph.zip") этот код находится в файле **ang.c**. Создадим исполняемый модуль **ang** компилятором **gcc**:

```bash
$ gcc -o ang ang.c sph.c -lm
```

Впрочем, в архиве есть **Makefile**. Для MS Windows готовую программу **ang.exe** можно найти в архиве [Sph-win32.zip](/images/wiki/_shared/Sph-win32.zip "Sph-win32.zip").

Программа читает данные из стандартного ввода консоли и отправляет результаты на стандартный вывод. Для чтения и записи файлов используются символы перенаправления потока «\>» и «\<» соответственно. Из каждой строки ввода программа считывает координаты первого и второго пунктов *φ*₁, *λ*₁, *φ*₂, *λ*₂, начальные азимуты *α*₁₃ и *α*₂₃ в градусах; решает угловую засечку; выводит в строку вывода координаты третьей точки *φ*₃, *λ*₃ в градусах.

Создадим файл **ang.dat**, содержащий одну строку данных:

```
30 0 60 30 44.80406 110.389945
```

После запуска программы

```bash
$ ang < ang.dat
```

получим *φ*₃, *λ*₃:

```
52.000000 54.000000
```

В архиве [Sph-py.zip](/images/wiki/_shared/Sph-py.zip "Sph-py.zip") находится код на языке Питон. Выполнение скрипта в командной консоли:

```bash
$ python ang.py ang.dat
```

## <a id="Ссылки"></a>Ссылки

- [Вычисление расстояния и начального азимута между двумя точками на сфере](/qa/great-circles/)
- [Нахождение точки пересечения двух линий по углам и двум известным точкам (биангуляция)](/qa/biangulation/)
- [Задачи на сфере: обратная геодезическая задача](/qa/sphere-geodesic-invert-problem/)
- [Задачи на сфере: прямая геодезическая задача](/qa/sphere-geodesic-direct-problem/)
- [Задачи на сфере: линейная засечка](/qa/sphere-geodesic-linear-resection/)
- [Краткий справочник по сферической тригонометрии](http://www.pm298.ru/sferich.php)
- [Earth radius](http://en.wikipedia.org/wiki/Earth_radius)
- [Степанов Н. Н. Сферическая тригонометрия](/docs/books/sphere-trigonometry/sphere-trigonometry.rar)
