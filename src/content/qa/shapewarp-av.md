---
title: 'Привязка векторных данных находящихся в неизвестной или файловой системе координат в Arcview GIS'
ann: 'Решение задачи с которой часто приходится сталкиваться при работе с непривязанными векторными данными в Arcview GIS'
created: 2008-07-19
authors:
  - name: 'Денис Рыков'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=6901'
forumThread: 2337
---

На заре ГИС, пользователями, создающими данные (особенно начинающими) относительно мало внимания внимания уделялось их системе координат. Зачастую, отсканированные материалы, минуя процесс географической привязки сразу отправлялись на оцифровку, такое явление нередко и в наши дни и является типичной ошибкой начинающих пользователей. Результатом такого подхода обычно являются данные, не имеющие географической системы координат, которые, соответственно, невозможно наложить на другие - привязанные данные, трансформировать в другую систему координат, производить по ним вычисления длин, углов, координат объектов и т.д.

Эта статья иллюстрирует процесс привязки векторных данных с помощью расширения ShapeWarp для Arcview GIS. Это расширение, как и его близкий родственник предназначенный для привязки растровых материалов ImageWarp, создано Kenneth R. McVay. Для получения общей информации о процессе привязки в ArcGIS рекомендуем ознакомиться с \[shapewarp.html другой статьей\].

Опишем по шагам процесс привязки с помощью ShapeWarp:

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Установка](#Установка)
- [2 Начало работы](#Начало_работы)
  - [2.1 Параметры проекта](#Параметры_проекта)
  - [2.2 Выбор тем для привязки](#Выбор_тем_для_привязки)
  - [2.3 Выбор GCP (Ground Control Point table)](<#Выбор_GCP_(Ground_Control_Point_table)>)
- [3 Инструменты ShapeWarp 2.2](#Инструменты_ShapeWarp_2.2)
- [4 Пример](#Пример)

## <a id="Установка"></a>Установка

Приложение ShapeWarp было создано средствами Dialog Designer и для работы требует наличия файлов avdlog.dll и avdlog.dat. Если у Вас их нет, скопируйте файл avdlog.dll в папку Bin32, файл avdlog.dat в папку Lib32 и файл ShapeWarp.avx в папку Ext32. После того, как необходимые файлы были скопированы, запустите ArcView GIS и выберите меню File - \> Extensions. В открывшемся окне отметьте расширение ShapeWarp 2.2.

[![shapewarp](/images/wiki/shapewarp-av/Shapewarp-02.gif)](/images/wiki/shapewarp-av/Shapewarp-02.gif "shapewarp")

## <a id="Начало_работы"></a>Начало работы

Прежде чем начать работать с ShapeWarp сохраните все свои рабочие данные. ShapeWarp удаляет существующие документы из проекта, поэтому, если вы начнёте работу с ShapeWarp не сохранив свои данные, то утеряете их безвозвратно. Для запуска ShapeWarp нажмите кнопку, на которой изображен красный ромб.

[![shapewarp](/images/wiki/shapewarp-av/Shapewarp-03.gif)](/images/wiki/shapewarp-av/Shapewarp-03.gif "shapewarp")

### <a id="Параметры_проекта"></a>Параметры проекта

После запуска программы вы увидите следующее окно:

[![shapewarp](/images/wiki/shapewarp-av/Shapewarp-04.gif)](/images/wiki/shapewarp-av/Shapewarp-04.gif "shapewarp")

TO View – это темы, к которым осуществляется привязка, FROM View – темы, которые необходимо привязать. Если данные в ваших TO View темах представлены в десятичных градусах, а вы хотите представить данные FROM View тем в других единицах измерения, то нажав кнопку Yes данного диалогового окна, откроется окно в котором следует установить необходимые параметры:

[![shapewarp](/images/wiki/shapewarp-av/Shapewarp-06.gif)](/images/wiki/shapewarp-av/Shapewarp-06.gif "shapewarp")

Если данные ваших TO View тем представлены не в десятичных градусах, то вам не следует задавать эти параметры (нажмите кнопку No в окне Set Projection).

Если вы ввели ошибочные данные в окне Projection Properties, то для исправления этого нажмите кнопку Cancel в этом же окне. Вам будет предложено подтвердить или отклонить внесенные изменения.

### <a id="Выбор_тем_для_привязки"></a>Выбор тем для привязки

Как только параметры проецирования установлены (если это было необходимо), переходим к выбору тем привязки. Выбираем тему, которую нужно привязать (FROM View):

[![shapewarp](/images/wiki/shapewarp-av/Shapewarp-07.gif)](/images/wiki/shapewarp-av/Shapewarp-07.gif "shapewarp")

Стоит отметить, что в качестве FROM View может выступать только shape-файл, с помощью ShapeWarp 2.2 мы не можем осуществить \[imagewarp.html привязку растра\]. Затем выбираем TO View тему. В качестве TO View данных могут выступать shape-файлы, растровые изображения и GRIDы.

### <a id="Выбор_GCP_(Ground_Control_Point_table)"></a>Выбор GCP (Ground Control Point table)

После выбора тем вам будет предложено выбрать таблицу точек привязки (GCP):

[![shapewarp](/images/wiki/shapewarp-av/Shapewarp-08.gif)](/images/wiki/shapewarp-av/Shapewarp-08.gif "shapewarp")

Если у вас имеется GCP таблица и вы желаете воспользоваться ей, то нажмите кнопку Yes и выберите нужную таблицу. Если у вас ее нет, то нажмите кнопку No и укажите путь, куда будет сохранена новая таблица.

## <a id="Инструменты_ShapeWarp_2.2"></a>Инструменты ShapeWarp 2.2

Окно программы после выбора исходных данных:

[![shapewarp](/images/wiki/shapewarp-av/Shapewarp-09.gif)](/images/wiki/shapewarp-av/Shapewarp-09.gif "shapewarp")

В качестве FROM View темы была выбрана карта Алтайского края с неизвестной системой координат, а в качестве TO View – карта Российской Федерации в системе координат WGS84.

Как видно из рисунка, стандартные кнопки, пункты меню и инструменты исчезли. Вместо них появилось окно инструментов:

[![shapewarp](/images/wiki/shapewarp-av/Shapewarp-10.gif)](/images/wiki/shapewarp-av/Shapewarp-10.gif "shapewarp")

Рассмотрим инструменты этого окна:

| Обозначение | Название | Описание |
| --- | --- | --- |
| <center><a href="/images/wiki/shapewarp-av/Shapewarp-11.gif" class="image" title="shapewarp"><img alt="shapewarp" src="/images/wiki/shapewarp-av/Shapewarp-11.gif" decoding="async" width="24" height="23"></a></center> | Select Tool | Позволяет выделять GCP-точки |
| <center><a href="/images/wiki/shapewarp-av/Shapewarp-12.gif" class="image" title="shapewarp"><img alt="shapewarp" src="/images/wiki/shapewarp-av/Shapewarp-12.gif" decoding="async" width="24" height="23"></a></center> | Move GCP | Позволяет перемещать GCP-точки |
| <center><a href="/images/wiki/shapewarp-av/Shapewarp-13.gif" class="image" title="shapewarp"><img alt="shapewarp" src="/images/wiki/shapewarp-av/Shapewarp-13.gif" decoding="async" width="25" height="23"></a></center> | GCP Pick Tool | Инструмент расстановки GCP-точек |
| <center><a href="/images/wiki/shapewarp-av/Shapewarp-14.gif" class="image" title="shapewarp"><img alt="shapewarp" src="/images/wiki/shapewarp-av/Shapewarp-14.gif" decoding="async" width="24" height="23"></a></center> | Zoom In Tool | Увеличение |
| <center><a href="/images/wiki/shapewarp-av/Shapewarp-15.gif" class="image" title="shapewarp"><img alt="shapewarp" src="/images/wiki/shapewarp-av/Shapewarp-15.gif" decoding="async" width="23" height="22"></a></center> | Zoom Out Tool | Уменьшение |
| <center><a href="/images/wiki/shapewarp-av/Shapewarp-16.gif" class="image" title="shapewarp"><img alt="shapewarp" src="/images/wiki/shapewarp-av/Shapewarp-16.gif" decoding="async" width="23" height="23"></a></center> | Pan | Сдвиг |
| <center><a href="/images/wiki/shapewarp-av/Shapewarp-17.gif" class="image" title="shapewarp"><img alt="shapewarp" src="/images/wiki/shapewarp-av/Shapewarp-17.gif" decoding="async" width="24" height="23"></a></center> | Select Feature | Выделение области |
| <center><a href="/images/wiki/shapewarp-av/Shapewarp-18.gif" class="image" title="shapewarp"><img alt="shapewarp" src="/images/wiki/shapewarp-av/Shapewarp-18.gif" decoding="async" width="24" height="23"></a></center> | Toggle Table of Contents | Легенда |
| <center><a href="/images/wiki/shapewarp-av/Shapewarp-19.gif" class="image" title="shapewarp"><img alt="shapewarp" src="/images/wiki/shapewarp-av/Shapewarp-19.gif" decoding="async" width="25" height="23"></a></center> | Toggle between Table and Views | Переключение на GCP-таблицу и обратно |
| <center><a href="/images/wiki/shapewarp-av/Shapewarp-20.gif" class="image" title="shapewarp"><img alt="shapewarp" src="/images/wiki/shapewarp-av/Shapewarp-20.gif" decoding="async" width="25" height="22"></a></center> | Calculate RMS | Расчет RMS |
| <center><a href="/images/wiki/shapewarp-av/Shapewarp-21.gif" class="image" title="shapewarp"><img alt="shapewarp" src="/images/wiki/shapewarp-av/Shapewarp-21.gif" decoding="async" width="24" height="23"></a></center> | Delete GCP’s | Удаление GCP-точек |
| <center><a href="/images/wiki/shapewarp-av/Shapewarp-22.gif" class="image" title="shapewarp"><img alt="shapewarp" src="/images/wiki/shapewarp-av/Shapewarp-22.gif" decoding="async" width="24" height="23"></a></center> | GCPS OFF | Включение/отключение GCP-точек |
| <center><a href="/images/wiki/shapewarp-av/Shapewarp-23.gif" class="image" title="shapewarp"><img alt="shapewarp" src="/images/wiki/shapewarp-av/Shapewarp-23.gif" decoding="async" width="24" height="23"></a></center> | Delete Selected GCP | Удаление выделенных GCP-точек |
| <center><a href="/images/wiki/shapewarp-av/Shapewarp-24.gif" class="image" title="shapewarp"><img alt="shapewarp" src="/images/wiki/shapewarp-av/Shapewarp-24.gif" decoding="async" width="71" height="67"></a></center> | Zoom to Selected, Zoom to Theme, Zoom to Extents, Select None, Zoom Out, Zoom In, Add Themes, and Zoom to Previous | Стандартные ArcView GIS кнопки |
|  | From | Расчет GCP |
|  | Go | Запуск процесса привязки |
|  | Quit | Выход |
|  | Snap | Параметры привязки |

При нажатии на кнопку Snap открывается диалоговое окно, в котором устанавливаются параметры прищелкивания.

[![shapewarp](/images/wiki/shapewarp-av/Shapewarp-25.gif)](/images/wiki/shapewarp-av/Shapewarp-25.gif "shapewarp")

В данном диалоговом окне кнопки распределены по двум категориям – From View и To View для соответствующих тем. В каждую категорию входят идентичные по своему назначению кнопки. Назначение кнопок понятно из их названия.

## <a id="Пример"></a>Пример

Итак, на начальном этапе имеем следующую картину:

[![shapewarp](/images/wiki/shapewarp-av/Shapewarp-09.gif)](/images/wiki/shapewarp-av/Shapewarp-09.gif "shapewarp")

В качестве привязываемой темы выбрана карта Алтайского края с неизвестной системой координат, а в качестве привязанной – карта Российской Федерации в системе координат WGS84.

1\. Нажимаем кнопку Snap на панели инструментов. Поскольку в TO View и FROM View открыто по одной теме, то кнопка выбора темы Pick Theme нам не нужна. Нажимаем кнопку Snap Type и для обоих тем выбираем тип прищелкивания. В нашем случае удобнее всего воспользоваться типом To Closest Boundary (к ближайшей границе). После того, как был выбран тип прищелкивания, необходимо указать области, в пределах которых он будет функционировать. Для этого необходимо воспользоваться инструментом Tolerance.

2\. Нажимаем кнопку [![shapewarp](/images/wiki/shapewarp-av/Shapewarp-13.gif)](/images/wiki/shapewarp-av/Shapewarp-13.gif "shapewarp") и расставляем точки привязки. Отметим, что точки привязки расставляются в следующем порядке: от TO View к FROM View. После расстановки точек имеем:

[![shapewarp](/images/wiki/shapewarp-av/Shapewarp-27.gif)](/images/wiki/shapewarp-av/Shapewarp-27.gif "shapewarp")

Стоит отметить сквозную нумерация точек привязки, то есть при удалении какой либо точки, номер следующей будет увеличен на единицу.

3\. После того, как точки привязки расставлены, вы можете рассчитать среднеквадратичную ошибку (RMS), нажав кнопку Calculate RMS. Затем следует переключиться к таблице точек привязки:

[![shapewarp](/images/wiki/shapewarp-av/Shapewarp-28.gif)](/images/wiki/shapewarp-av/Shapewarp-28.gif "shapewarp")

Как видно из приведенной таблицы, последнее поле представляет собой значение [среднеквадратичной ошибки](/qa/rmse/). В случае, если значение этой ошибки вас не удовлетворяет, вы можете либо отключить соответствующую точку привязки, либо изменить её расположение.

4\. На данном этапе всё готово к осуществлению привязки. Для её запуска нажимаем кнопку Go, указываем имя выходного shape-файла, соглашаемся с необходимостью создания отчёта, указываем имя отчёта и ждём завершения процесса привязки. При успешном завершении этой процедуры появляется окно, свидетельствующее об этом:

[![shapewarp](/images/wiki/shapewarp-av/Shapewarp-29.gif)](/images/wiki/shapewarp-av/Shapewarp-29.gif "shapewarp")

Процесс привязки окончен!

Отметим, что в результате ее выполнения помимо привязанного shape-файла была создана таблица точек привязки. Если вдруг вы захотите осуществить привязку повторно, добавив или отключив те или иные точки привязки, то подключив данную таблицу, вам не придётся повторно вручную расставлять эти точки, они будут добавлены автоматически.

После привязки необходимо проверить качество совпадения привязанного материала и набора данных к которому осуществлялась привязка.

**Ссылки по теме**

- [Географическая привязка растровых данных в ImageWarp](/qa/imagewarp/)
- [Координатная привязка карты в ArcMap](/qa/georef-ag/)
