---
title: 'Эффект разбиения на прямоугольники при экспорте из ArcGIS 8.x'
ann: 'Для тех, кто сталкивался с проблемой разбиения экспортируемых в векторный формат карт на множество вертикальных прямоугольников, но не смог побороть эту проблему.'
created: 2003-11-01
authors:
  - name: 'Максим Дубинин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2'
forumThread: 9800
---

Данный эффект носит название "dicing" и связан с оптимизацией ArcGIS и Arcview3 процесса вывода на экран и на печать. В этом режиме все полигоны имеющие более чем 20.000 вертексов разбиваются на вертикальные прямоугольники при экспорте.

![](/images/dicing1.gif)

В отличие от ArcGIS, данную проблему в Arcview 3.x можно решить только убрав все заливки у объектов, что в большинстве случаев конечно неприемлемо. В ArcGIS, используя VBA режим разбиения можно отключить. Для этого необходимо перед началом сеанса работы с ArcGIS, или перед экспортом, выполнить небольшой макрос на VBA ([скачать макрос выключения режима Dicing](/other/dice-off.bas)).

```
Public Sub turnOffDicing()
  Dim pGeometryEnv As IGeometryEnvironment3
  Set pGeometryEnv = New GeometryEnvironment
  pGeometryEnv.DicingEnabled = False
End Sub
```

После экспорта режим желательно включить обратно ([скачать макрос включения режима Dicing](/other/dice-on.bas)).

```
Public Sub turnOnDicing()
  Dim pGeometryEnv As IGeometryEnvironment3
  pGeometryEnv.DicingEnabled = True
End Sub
```

![](/images/dicing2.gif)

Для того, чтобы выполнить макросы, достаточно в ArcGIS выбрать **Tools\\Macros\\VisualBasic Editor** и импортировать (**File\\Import file**) [первый](/other/dice-on.bas) или [второй](/other/dice-off.bas) макрос. Затем в списке модулей (см. рисунок) выбрать соответствующий модуль (DicingOn и DicingOff для первого и второго макросов) и запустить его на выполнение (**Run\\Run Macro**).

Для отключения режима, нужно ту же операцию проделать со вторым скриптом.

Оба макроса можно сохранить в Normal.mxt, чтобы не нужно было загружать их из каждого проекта. Для этого, при выбранном в Visual Basic Editor пункта Normal.mxt нужно импортировать оба файла и сохранить Normal.mxt.

**По умолчанию считается, что режим разбиения на прямоугольники - включен! То есть выполнен первый макрос.**
