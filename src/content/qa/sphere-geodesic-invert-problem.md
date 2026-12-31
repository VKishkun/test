---
title: 'Задачи на сфере: обратная геодезическая задача'
ann: 'Обратная геодезическая задача — это нахождение начального направления и расстояния между двумя точками с известными координатами.'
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
  - [3.1 Преобразование сферических координат в декартовы](#Преобразование_сферических_координат_в_декартовы)
  - [3.2 Вращение вокруг оси](#Вращение_вокруг_оси)
  - [3.3 Преобразование декартовых координат в сферические](#Преобразование_декартовых_координат_в_сферические)
- [4 Пример программной реализации](#Пример_программной_реализации)
- [5 Решение обратной задачи средствами PROJ](#Решение_обратной_задачи_средствами_PROJ)
- [6 Альтернативные методы](#Альтернативные_методы)
- [7 Ссылки](#Ссылки)

## <a id="Общие_положения"></a>Общие положения

В качестве модели Земли принимается сфера с радиусом *R*, равным среднему радиусу земного эллипсоида. Аналогом прямой линии на плоскости является геодезическая линия на поверхности. На сфере геодезическая линия — дуга большого круга.

Введём следующие обозначения:

- *φ* — географическая широта,
- *λ* — географическая долгота,
- *α* — азимут дуги большого круга,
- *σ* — сферическое расстояние (длина дуги большого круга, выраженная в долях радиуса шара).

Линейное расстояние по дуге большого круга *s* связано со сферическим расстоянием *σ* формулой *s* = *R σ*.

Прямая и обратная геодезические задачи являются важными элементами более сложных геодезических задач.

## <a id="Постановка_задачи"></a>Постановка задачи

<div class="thumb tright"><div class="thumbinner" style="width:292px;"><a href="/images/wiki/sphere-geodesic-invert-problem/Sphere-task-inverse.png" class="image"><img alt="" src="/images/wiki/sphere-geodesic-invert-problem/Sphere-task-inverse.png" decoding="async" width="290" height="290" class="thumbimage"></a>  <div class="thumbcaption">Обратная геодезическая задача</div></div></div>

<dl><dt>Исходные данные</dt>
<dd>координаты пунктов <i>Q</i>₁ и <i>Q</i>₂ на сфере — <i>φ</i>₁, <i>λ</i>₁ и <i>φ</i>₂, <i>λ</i>₂.</dd>
<dt>Определяемые величины</dt>
<dd>расстояние между пунктами и начальный азимут направления с точки <i>Q</i>₁ на пункт <i>Q</i>₂ — <i>σ</i>, <i>α</i>₁.</dd></dl>

На рисунке синим цветом выделены заданные элементы сферического треугольника, красным цветом неизвестные.

## <a id="Алгоритм"></a>Алгоритм

Существует великое множество подходов к решению поставленной задачи. Рассмотрим простой и надёжный векторный метод.

**Последовательность решения**:

1. преобразовать углы *φ*₂ и *λ*₂ в декартовы координаты,
2. развернуть координатные оси вокруг оси *Z* на угол *λ*₁,
3. развернуть координатные оси вокруг оси *Y* на угол (90° − *φ*₁),
4. преобразовать декартовы координаты в сферические.

Можно устранить второй пункт, если в первом заменить долготу *λ*₂ на разность долгот (*λ*₂ − *λ*₁).

Пример реализации алгоритма в виде функции языка Си:

```c
/*
 * Решение обратной геодезической задачи
 *
 * Аргументы исходные:
 *     pt1  - {широта, долгота} точки Q1
 *     pt2  - {широта, долгота} точки Q2
 *
 * Аргументы определяемые:
 *     azi  - азимут начального направления
 *     dist - расстояние (сферическое)
 */
void SphereInverse(double pt1[], double pt2[], double *azi, double *dist)
{
  double x[3], pt[2];

  SpherToCart(pt2, x);			// сферические -> декартовы
  Rotate(x, pt1[1], 2);			// первое вращение
  Rotate(x, M_PI_2 - pt1[0], 1);	// второе вращение
  CartToSpher(x, pt);	     		// декартовы -> сферические
  *azi = M_PI - pt[1];
  *dist = M_PI_2 - pt[0];

  return;
}
```

Следует заметить, что прямая и обратная задача математически идентичны, и алгоритмы их решения зеркально отражают друг друга.

### <a id="Преобразование_сферических_координат_в_декартовы"></a>Преобразование сферических координат в декартовы

<dl><dd><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle {\begin{aligned}x&#x26;=\cos \varphi \cos \lambda \\y&#x26;=\cos \varphi \sin \lambda \\z&#x26;=\sin \varphi \end{aligned}}}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<mrow class="MJX-TeXAtom-ORD">
<mtable columnalign="right left right left right left right left right left right left" rowspacing="3pt" columnspacing="0em 2em 0em 2em 0em 2em 0em 2em 0em 2em 0em" displaystyle="true">
<mtr>
<mtd>
<mi>x</mi>
</mtd>
<mtd>
<mi></mi>
<mo>=</mo>
<mi>cos</mi>
<mo>⁡</mo>
<mi>φ</mi>
<mi>cos</mi>
<mo>⁡</mo>
<mi>λ</mi>
</mtd>
</mtr>
<mtr>
<mtd>
<mi>y</mi>
</mtd>
<mtd>
<mi></mi>
<mo>=</mo>
<mi>cos</mi>
<mo>⁡</mo>
<mi>φ</mi>
<mi>sin</mi>
<mo>⁡</mo>
<mi>λ</mi>
</mtd>
</mtr>
<mtr>
<mtd>
<mi>z</mi>
</mtd>
<mtd>
<mi></mi>
<mo>=</mo>
<mi>sin</mi>
<mo>⁡</mo>
<mi>φ</mi>
</mtd>
</mtr>
</mtable>
</mrow>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle {\begin{aligned}x&#x26;=\cos \varphi \cos \lambda \\y&#x26;=\cos \varphi \sin \lambda \\z&#x26;=\sin \varphi \end{aligned}}}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/8fbcf54044baa3a8341694d39e02eae961a1350a.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -3.838ex; width:15.438ex; height:8.843ex;" alt="{\displaystyle {\begin{aligned}x&#x26;=\cos \varphi \cos \lambda \\y&#x26;=\cos \varphi \sin \lambda \\z&#x26;=\sin \varphi \end{aligned}}}"></span></dd></dl>

В данном случае в качестве сферических координат *φ*, *λ* подставим *φ*₂, *λ*₂.

Реализация на Си:

```c
/*
 * Преобразование сферических координат в вектор
 *
 * Аргументы исходные:
 *     y - {широта, долгота}
 *
 * Аргументы определяемые:
 *     x - вектор {x, y, z}
 */
void SpherToCart(double y[], double x[])
{
  double p;

  p = cos(y[0]);
  x[2] = sin(y[0]);
  x[1] = p * sin(y[1]);
  x[0] = p * cos(y[1]);

  return;
}
```

### <a id="Вращение_вокруг_оси"></a>Вращение вокруг оси

Представим оператор вращения вокруг оси *X* на угол *θ* в следующем виде:

<dl><dd><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle {\begin{aligned}x&#x27;&#x26;=x\\y&#x27;&#x26;=y\cos \theta +z\sin \theta \\z&#x27;&#x26;=-y\sin \theta +z\cos \theta \end{aligned}}}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<mrow class="MJX-TeXAtom-ORD">
<mtable columnalign="right left right left right left right left right left right left" rowspacing="3pt" columnspacing="0em 2em 0em 2em 0em 2em 0em 2em 0em 2em 0em" displaystyle="true">
<mtr>
<mtd>
<msup>
<mi>x</mi>
<mo>′</mo>
</msup>
</mtd>
<mtd>
<mi></mi>
<mo>=</mo>
<mi>x</mi>
</mtd>
</mtr>
<mtr>
<mtd>
<msup>
<mi>y</mi>
<mo>′</mo>
</msup>
</mtd>
<mtd>
<mi></mi>
<mo>=</mo>
<mi>y</mi>
<mi>cos</mi>
<mo>⁡</mo>
<mi>θ</mi>
<mo>+</mo>
<mi>z</mi>
<mi>sin</mi>
<mo>⁡</mo>
<mi>θ</mi>
</mtd>
</mtr>
<mtr>
<mtd>
<msup>
<mi>z</mi>
<mo>′</mo>
</msup>
</mtd>
<mtd>
<mi></mi>
<mo>=</mo>
<mo>−</mo>
<mi>y</mi>
<mi>sin</mi>
<mo>⁡</mo>
<mi>θ</mi>
<mo>+</mo>
<mi>z</mi>
<mi>cos</mi>
<mo>⁡</mo>
<mi>θ</mi>
</mtd>
</mtr>
</mtable>
</mrow>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle {\begin{aligned}x'&#x26;=x\\y'&#x26;=y\cos \theta +z\sin \theta \\z'&#x26;=-y\sin \theta +z\cos \theta \end{aligned}}}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/283ddc7416976d93ad9de4e0538ddf5ebb3c5bad.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -3.838ex; width:22.453ex; height:8.843ex;" alt="{\displaystyle {\begin{aligned}x&#x27;&#x26;=x\\y&#x27;&#x26;=y\cos \theta +z\sin \theta \\z&#x27;&#x26;=-y\sin \theta +z\cos \theta \end{aligned}}}"></span></dd></dl>

Операторы вращения вокруг осей *Y* и *Z* получаются перестановкой символов.

Реализация вращения вокруг *i*-ой координатной оси на Си:

```c
/*
 * Вращение вокруг координатной оси
 *
 * Аргументы:
 *     x - входной/выходной 3-вектор
 *     a - угол вращения
 *     i - номер координатной оси (0..2)
 */
void Rotate(double x[], double a, int i)
{
  double c, s, xj;
  int j, k;

  j = (i + 1) % 3;
  k = (i - 1) % 3;
  c = cos(a);
  s = sin(a);
  xj = x[j] * c + x[k] * s;
  x[k] = -x[j] * s + x[k] * c;
  x[j] = xj;

  return;
}
```

### <a id="Преобразование_декартовых_координат_в_сферические"></a>Преобразование декартовых координат в сферические

<dl><dd><span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle {\begin{aligned}\lambda &#x26;=\operatorname {arctg\,} {\dfrac {y}{x}}\\\varphi &#x26;=\operatorname {arctg\,} {\dfrac {z}{\sqrt {x^{2}+y^{2}}}}\end{aligned}}}">
<semantics>
<mrow class="MJX-TeXAtom-ORD">
<mstyle displaystyle="true" scriptlevel="0">
<mrow class="MJX-TeXAtom-ORD">
<mtable columnalign="right left right left right left right left right left right left" rowspacing="3pt" columnspacing="0em 2em 0em 2em 0em 2em 0em 2em 0em 2em 0em" displaystyle="true">
<mtr>
<mtd>
<mi>λ</mi>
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
<mi>y</mi>
<mi>x</mi>
</mfrac>
</mstyle>
</mrow>
</mtd>
</mtr>
<mtr>
<mtd>
<mi>φ</mi>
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
<mi>z</mi>
<msqrt>
<msup>
<mi>x</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
<mo>+</mo>
<msup>
<mi>y</mi>
<mrow class="MJX-TeXAtom-ORD">
<mn>2</mn>
</mrow>
</msup>
</msqrt>
</mfrac>
</mstyle>
</mrow>
</mtd>
</mtr>
</mtable>
</mrow>
</mstyle>
</mrow>
<annotation encoding="application/x-tex">{\displaystyle {\begin{aligned}\lambda &#x26;=\operatorname {arctg\,} {\dfrac {y}{x}}\\\varphi &#x26;=\operatorname {arctg\,} {\dfrac {z}{\sqrt {x^{2}+y^{2}}}}\end{aligned}}}</annotation>
</semantics>
</math></span><img src="/images/wiki/_math/fffc07bdd287b7cede04d60adffcbe28dda94f08.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -5.005ex; width:21.917ex; height:11.176ex;" alt="{\displaystyle {\begin{aligned}\lambda &#x26;=\operatorname {arctg\,} {\dfrac {y}{x}}\\\varphi &#x26;=\operatorname {arctg\,} {\dfrac {z}{\sqrt {x^{2}+y^{2}}}}\end{aligned}}}"></span></dd></dl>

В данном случае в роли сферических координат *φ*, *λ* окажутся углы (90° − *σ*), (180° − *α*₁).

Реализация на Си:

```c
/*
 * Преобразование вектора в сферические координаты
 *
 * Аргументы исходные:
 *     x - {x, y, z}
 *
 * Аргументы определяемые:
 *     y - {широта, долгота}
 *
 * Возвращает:
 *     длину вектора
 */
double CartToSpher(double x[], double y[])
{
  double p;

  p = hypot(x[0], x[1]);
  y[1] = atan2(x[1], x[0]);
  y[0] = atan2(x[2], p);

  return hypot(p, x[2]);
}
```

## <a id="Пример_программной_реализации"></a>Пример программной реализации

Исходники вышеприведённых функций можно найти в архиве [Sph.zip](/images/wiki/_shared/Sph.zip "Sph.zip") в файле **sph.c**. Кроме того, в файл **sph.h** включены следующие определения:

```c
#define A_E 6371.0				// радиус Земли в километрах
#define Degrees(x) (x * 57.29577951308232)	// радианы -> градусы
#define Radians(x) (x / 57.29577951308232)	// градусы -> радианы
```

Теперь напишем программу, которая обращается к функции `SphereInverse` для решения обратной задачи:

```c
#include <stdio.h>
#include <stdlib.h>
#include "sph.h"

int main(int argc, char *argv[])
{
  char buf[1024];
  double pt1[2], pt2[2];
  double lat1, lon1, lat2, lon2, azi1, azi2, dist;

  while (fgets(buf, 1024, stdin) != NULL) {
    sscanf(buf, "%lf %lf %lf %lf", &lat1, &lon1, &lat2, &lon2);
    pt1[0] = Radians(lat1);
    pt1[1] = Radians(lon1);
    pt2[0] = Radians(lat2);
    pt2[1] = Radians(lon2);
    SphereInverse(pt2, pt1, &azi2, &dist);		// Решение обратной задачи
    SphereInverse(pt1, pt2, &azi1, &dist);		// Вычисление обратного азимута
    printf("%f\t%f\t%.4f\n", Degrees(azi1), Degrees(azi2), dist * A_E);
  }
  return 0;
}
```

В архиве [Sph.zip](/images/wiki/_shared/Sph.zip "Sph.zip") этот код находится в файле **inv.c**. Создадим исполняемый модуль **inv** компилятором **gcc**:

```bash
$ gcc -o inv inv.c sph.c -lm
```

Впрочем, в архиве есть **Makefile**. Для MS Windows готовую программу **inv.exe** можно найти в архиве [Sph-win32.zip](/images/wiki/_shared/Sph-win32.zip "Sph-win32.zip").

Программа читает данные из стандартного ввода консоли и отправляет результаты на стандартный вывод. Для чтения и записи файлов используются символы перенаправления потока «\>» и «\<» соответственно. Из каждой строки ввода программа считывает координаты двух точек *φ*₁, *λ*₁, *φ*₂, *λ*₂, которые должны быть в градусах, решает обратную задачу и записывает в строку вывода *α*₁, *α*₂, *s* (азимуты прямого и обратного направлений в градусах; расстояние между пунктами в километрах, а точнее, в единицах, определённых константой `A_E`).

Создадим файл **inv.dat**, содержащий одну строку данных:

```
30 0 52 54
```

После запуска программы

```bash
$ inv < inv.dat
```

получим *α*₁, *α*₂, *s*:

```
44.804060 262.415109 5001.1309
```

В архиве [Sph-py.zip](/images/wiki/_shared/Sph-py.zip "Sph-py.zip") находятся скрипты на языке Питон. Выполнение скрипта в командной консоли:

```bash
$ python inv.py inv.dat
```

## <a id="Решение_обратной_задачи_средствами_PROJ"></a>Решение обратной задачи средствами PROJ

В пакет PROJ входит программа **geod**, предназначенная для решения прямых и обратных геодезических задач на сфере. Так выглядит команда обработки файла **inv.dat**:

```bash
$ geod +a=6371000 +b=6371000 -I -f "%f" -F "%.4f" +units=km inv.dat
```

Параметр `+a` определяет радиус сферы, `-I` — решение обратных задач, `-f` — формат вывода угловых величин, `-F` — формат вывода длин линий, `+units` — единица измерения расстояний. В результате получим идентичный вывод:

```
44.804060 -97.584891 5001.1309
```

Различие значений *α*₂ на 360° объясняется тем, что **inv** выводит азимуты в диапазоне от 0° до 360°, а **geod** от −180° до +180°.

## <a id="Альтернативные_методы"></a>Альтернативные методы

Некоторые элементы альтернативных методов решения обратной задачи представлены в статье [Вычисление расстояния и начального азимута между двумя точками на сфере](/qa/great-circles/).

В большинстве своём другие методы основаны на сферической тригонометрии. Многие из них используют вычисление *σ* или *α*₁ по таким функциям, как синус, косинус или гаверсинус. Это приводит к неоднозначности результатов вблизи особых значений, когда производная функции равна нулю. Такие методы не могут считаться универсальными.

К наиболее надёжным относится следующий способ:

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle {\begin{aligned}\xi &#x26;=\sin \varphi _{2}\cos \varphi _{1}-\cos \varphi _{2}\sin \varphi _{1}\cos(\lambda _{2}-\lambda _{1})\\\eta &#x26;=\cos \varphi _{2}\sin(\lambda _{2}-\lambda _{1})\\\operatorname {tg\,} \alpha _{1}&#x26;={\dfrac {\eta }{\xi }}\\\operatorname {tg\,} \sigma &#x26;={\dfrac {\xi \cos \alpha _{1}+\eta \sin \alpha _{1}}{\sin \varphi _{1}\sin \varphi _{2}+\cos \varphi _{1}\cos \varphi _{2}\cos(\lambda _{2}-\lambda _{1})}}\end{aligned}}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mrow class="MJX-TeXAtom-ORD"><mtable columnalign="right left right left right left right left right left right left" rowspacing="3pt" columnspacing="0em 2em 0em 2em 0em 2em 0em 2em 0em 2em 0em" displaystyle="true"><mtr><mtd><mi>ξ</mi></mtd><mtd><mi></mi><mo>=</mo><mi>sin</mi><mo>⁡</mo><msub><mi>φ</mi><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msub><mi>cos</mi><mo>⁡</mo><msub><mi>φ</mi><mrow class="MJX-TeXAtom-ORD"><mn>1</mn></mrow></msub><mo>−</mo><mi>cos</mi><mo>⁡</mo><msub><mi>φ</mi><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msub><mi>sin</mi><mo>⁡</mo><msub><mi>φ</mi><mrow class="MJX-TeXAtom-ORD"><mn>1</mn></mrow></msub><mi>cos</mi><mo>⁡</mo><mo stretchy="false">(</mo><msub><mi>λ</mi><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msub><mo>−</mo><msub><mi>λ</mi><mrow class="MJX-TeXAtom-ORD"><mn>1</mn></mrow></msub><mo stretchy="false">)</mo></mtd></mtr><mtr><mtd><mi>η</mi></mtd><mtd><mi></mi><mo>=</mo><mi>cos</mi><mo>⁡</mo><msub><mi>φ</mi><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msub><mi>sin</mi><mo>⁡</mo><mo stretchy="false">(</mo><msub><mi>λ</mi><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msub><mo>−</mo><msub><mi>λ</mi><mrow class="MJX-TeXAtom-ORD"><mn>1</mn></mrow></msub><mo stretchy="false">)</mo></mtd></mtr><mtr><mtd><mrow class="MJX-TeXAtom-OP MJX-fixedlimits"><mi mathvariant="normal">t</mi><mi mathvariant="normal">g</mi><mspace width="thinmathspace"></mspace></mrow><mo>⁡</mo><msub><mi>α</mi><mrow class="MJX-TeXAtom-ORD"><mn>1</mn></mrow></msub></mtd><mtd><mi></mi><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mfrac><mi>η</mi><mi>ξ</mi></mfrac></mstyle></mrow></mtd></mtr><mtr><mtd><mrow class="MJX-TeXAtom-OP MJX-fixedlimits"><mi mathvariant="normal">t</mi><mi mathvariant="normal">g</mi><mspace width="thinmathspace"></mspace></mrow><mo>⁡</mo><mi>σ</mi></mtd><mtd><mi></mi><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mfrac><mrow><mi>ξ</mi><mi>cos</mi><mo>⁡</mo><msub><mi>α</mi><mrow class="MJX-TeXAtom-ORD"><mn>1</mn></mrow></msub><mo>+</mo><mi>η</mi><mi>sin</mi><mo>⁡</mo><msub><mi>α</mi><mrow class="MJX-TeXAtom-ORD"><mn>1</mn></mrow></msub></mrow><mrow><mi>sin</mi><mo>⁡</mo><msub><mi>φ</mi><mrow class="MJX-TeXAtom-ORD"><mn>1</mn></mrow></msub><mi>sin</mi><mo>⁡</mo><msub><mi>φ</mi><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msub><mo>+</mo><mi>cos</mi><mo>⁡</mo><msub><mi>φ</mi><mrow class="MJX-TeXAtom-ORD"><mn>1</mn></mrow></msub><mi>cos</mi><mo>⁡</mo><msub><mi>φ</mi><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msub><mi>cos</mi><mo>⁡</mo><mo stretchy="false">(</mo><msub><mi>λ</mi><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msub><mo>−</mo><msub><mi>λ</mi><mrow class="MJX-TeXAtom-ORD"><mn>1</mn></mrow></msub><mo stretchy="false">)</mo></mrow></mfrac></mstyle></mrow></mtd></mtr></mtable></mrow></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle {&#92;begin{aligned}&#92;xi &#x26;=&#92;sin &#92;varphi &#95;{2}&#92;cos &#92;varphi &#95;{1}-&#92;cos &#92;varphi &#95;{2}&#92;sin &#92;varphi &#95;{1}&#92;cos(&#92;lambda &#95;{2}-&#92;lambda &#95;{1})&#92;&#92;&#92;eta &#x26;=&#92;cos &#92;varphi &#95;{2}&#92;sin(&#92;lambda &#95;{2}-&#92;lambda &#95;{1})&#92;&#92;&#92;operatorname {tg&#92;,} &#92;alpha &#95;{1}&#x26;={&#92;dfrac {&#92;eta }{&#92;xi }}&#92;&#92;&#92;operatorname {tg&#92;,} &#92;sigma &#x26;={&#92;dfrac {&#92;xi &#92;cos &#92;alpha &#95;{1}+&#92;eta &#92;sin &#92;alpha &#95;{1}}{&#92;sin &#92;varphi &#95;{1}&#92;sin &#92;varphi &#95;{2}+&#92;cos &#92;varphi &#95;{1}&#92;cos &#92;varphi &#95;{2}&#92;cos(&#92;lambda &#95;{2}-&#92;lambda &#95;{1})}}&#92;end{aligned}}}</annotation></semantics></math></span><img src="/images/wiki/_math/5686eadffa6280231ae643fd60050cf4bd61a641.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -8.505ex; width:50.43ex; height:18.176ex;" alt="{\displaystyle {\begin{aligned}\xi &#x26;=\sin \varphi _{2}\cos \varphi _{1}-\cos \varphi _{2}\sin \varphi _{1}\cos(\lambda _{2}-\lambda _{1})\\\eta &#x26;=\cos \varphi _{2}\sin(\lambda _{2}-\lambda _{1})\\\operatorname {tg\,} \alpha _{1}&#x26;={\dfrac {\eta }{\xi }}\\\operatorname {tg\,} \sigma &#x26;={\dfrac {\xi \cos \alpha _{1}+\eta \sin \alpha _{1}}{\sin \varphi _{1}\sin \varphi _{2}+\cos \varphi _{1}\cos \varphi _{2}\cos(\lambda _{2}-\lambda _{1})}}\end{aligned}}}"></span>

В сферической тригонометрии углы и стороны должны быть в диапазоне \[0, 180°\]. Алгоритмизация формул требует анализа и обработки случаев, когда входные величины не попадают в эти рамки.

## <a id="Ссылки"></a>Ссылки

- [Вычисление расстояния и начального азимута между двумя точками на сфере](/qa/great-circles/)
- [Задачи на сфере: прямая геодезическая задача](/qa/sphere-geodesic-direct-problem/)
- [Задачи на сфере: угловая засечка](/qa/sphere-geodesic-angular-resection/)
- [Задачи на сфере: линейная засечка](/qa/sphere-geodesic-linear-resection/)
- [Краткий справочник по сферической тригонометрии](http://www.pm298.ru/sferich.php)
- [man_geod – PROJ.4](http://trac.osgeo.org/proj/wiki/man_geod)
- [Earth radius](http://en.wikipedia.org/wiki/Earth_radius)
- [Степанов Н. Н. Сферическая тригонометрия](/docs/books/sphere-trigonometry/sphere-trigonometry.rar)
