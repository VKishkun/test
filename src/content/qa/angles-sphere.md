---
title: 'Вычисление угла образованного тремя точками на сфере'
ann: 'Немного геометрии для решения задачи нахождения угла для случая сферы, используемый код может применяться в других расширениях.'
created: 2006-06-06
authors:
  - name: 'Максим Дубинин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2'
forumThread: 1002
related:
  - title: 'Вычисление расстояния и начального азимута между двумя точками на сфере'
    href: '/qa/great-circles/'
  - title: 'Степанов Н.Н. Сферическая тригонометрия'
    href: '/docs/'
  - title: 'Law of cosines (spherical)'
    href: 'http://en.wikipedia.org/wiki/Law_of_cosines_%28spherical%29'
---

<img src="/images/angles-sphere-01.gif" width="232" height="232" align="left">

Согласно сферической теореме косинусов: косинус одной стороны сферического треугольника равняется произведению косинусов двух других его сторон плюс произведение синусов тех же сторон на косинус угла между ними.

Одно из отличий сферического треугольника от обычного заключается в том, что сумма его углов больше 180 градусов.

В уравнениях используются угловые длины в радианах.

![](/images/angles-sphere-02.gif)

Отсюда, зная координаты трех точек и вычислив расстояния между ними [по формулам вычисления расстояний на сфере](/qa/great-circles/), можно получить любой из трех углов, например угол A:

<img src="/images/angles-sphere-03.gif" alt="формула угла" width="271" height="62">

[Скачать пример расчета в Excel](/other/calc-sphere-angle.rar)

Вычислениям приведенным выше соответствует следующий код на языке Avenue (координаты трех точек и расчеты расстояний передаются отдельно) ([скачать скрипт](/programs/scripts/sphere-angle.ave)):

```
'вычисление расстояний по формулам большого круга,
'GreatCirclesDist - название скрипта для вычислений
'расстояний по формулам большого круга в проекте
pnts = {}
pnts = pnts.add(a)
pnts = pnts.add(b)
ab = av.run("GreatCirclesDist", pnts).Get(0)
pnts = {}
pnts = pnts.add(b)
pnts = pnts.add(c)
bc = av.run("GreatCirclesDist", pnts).Get(0)
pnts = {}
pnts = pnts.add(a)
pnts = pnts.add(c)
ca = av.run("GreatCirclesDist", pnts).Get(0)
A = (((a.cos) - (b.cos*c.cos))/b.sin*c.sin).ACos.AsDegrees
```
