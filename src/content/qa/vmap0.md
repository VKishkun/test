---
title: 'VMap0 - получение данных'
ann: 'Ссылки для скачивания данных VMap0, описание и кодификатор смотрите в других статьях (ссылки ниже).'
created: 2006-04-23
authors:
  - name: 'Максим Дубинин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2'
forumThread: 1011
---

Данные VMap0 – относительно новая версия векторных данных, являющаяся следующей версией широко распространенных данных DCW ([подробнее о данных VMap0](/qa/vmap0-about/)).

Данные VMap0 в исходном формате VPF, на территорию всего земного шара, можно получить непосредственно на сайте [National Geospatial-Intelligence Agency](http://geoengine.nga.mil). Данные являются общественным достоянием (public domain) за исключением слоёв границ и Reference Library копирайтом на которые владеет ESRI (ограничения на использование этих данных неизвестны, поэтому они все равно публикуются, как и в исходных данных).

PRJ файлы можно [скачать](/data/vmap0/prj.7z) отдельно.

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Глобальные данные](#Глобальные_данные)
- [2 Данные на территорию России](#Данные_на_территорию_России)
- [3 Другое](#Другое)
- [4 Ссылки по теме](#Ссылки_по_теме)

## <a id="Глобальные_данные"></a>Глобальные данные

Данные по регионам мира в формате ESRI Shapefile (см. схему границ зон, [границы зон в формате shape](/data/vmap0/vmap0-continental-tiling.7z)):

- [Зона Eur, 104 Мб](/data/vmap0/eur.7z)
- [Зона Noa, 110 Мб](/data/vmap0/noa.7z)
- [Зона Soa, 90 Мб](/data/vmap0/soa.7z)
- [Зона Sas, 115 Мб](/data/vmap0/sas.7z)

Данные в формате SQL пригодные для загрузки в PostGIS/PostgreSQL

- [Зона Eur, 130 Мб](/data/vmap0/eur-sql.7z)

Данные конвертируются следующим образом:

```
for f in *shp
do
  #удалить расширение и заменить дефисы на подчеркивания
  name=$(basename $f .shp| tr "-" "_")
  #конвертировать файл $f из shp в набор команд sql
  shp2pgsql -d -I -s 4326 $f $name > ./sql/$name".sql"
done
```

Параметры доступа к серверу данных:

- Сервер: gis-lab.info
- База: vmap0
- Порт: 5432
- Имя/пароль: gislab/gislab

[![Границы зон Vmap0](/images/wiki/_shared/Vmap0-02.gif)](/images/wiki/_shared/Vmap0-02.gif "Границы зон Vmap0")

## <a id="Данные_на_территорию_России"></a>Данные на территорию России

Данные VMap0 на территорию России, преобразованные в формат Arcview shapefile можно получить на этой странице.

Данные полностью импортированы из формата VPF, обрезаны границей РФ, взятой из того же покрытия, склеены в единые слои из библиотек континентов Европы, Северной Америки и Азии, каждый слой имеет легенду в формате avl.

[**Скачать всю базу, 113 Mb**](/data/vmap0/vmap0.7z)

Скачать по слоям/темам (в каждом архиве может быть несколько слоев):

**Границы**

[Границы субъектов](/data/vmap0/bounds.7z) (2Mb)\
Границы субъектов РФ с убранными лишними разделителями и расширенной атрибутикой (2Mb) ([cp1251](/data/vmap0/bounds-correct.7z), [utf](/data/vmap0/bounds-correct-utf.7z), [sql](/data/vmap0/bnd-political-boundary-a.sql))\
[Только границы государств](/data/vmap0/world-bounds.7z) (8Mb)\
[Только границы государств, по зонам](/data/vmap0/political-boundaries.7z) (8Mb)

## <a id="Другое"></a>Другое

[Вспомогательные слои (качество данных, разграфка и т.д.)](/data/vmap0/data-quality.7z) (2Mb)\
[Рельеф и высоты](/data/vmap0/elevation.7z) (37Mb)\
[Гидросеть - точечные объекты](/data/vmap0/hydro-points.7z) (\<1Mb)\
[Гидросеть - линейные объекты](/data/vmap0/hydro-lines.7z) (9Mb)\
[Гидросеть - площадные объекты](/data/vmap0/hydro-area.7z) (6Mb)\
[Промышленность](/data/vmap0/industry.7z) (\<1Mb)\
[Физическая география](/data/vmap0/physical.7z) (\<1Mb)\
[Населенные пункты](/data/vmap0/population.7z) (\<1Mb)\
[![new](/images/wiki/_shared/New.gif)](/images/wiki/_shared/New.gif "new")Населенные пункты с русскоязычной атрибутикой и дополнительными полями ([подробнее](/qa/vmap0-settl-rus/))\
[Транспорт](/data/vmap0/transport.7z) (4Mb)\
[Инфраструктура](/data/vmap0/utility.7z) (1Mb)\
[Растительность](/data/vmap0/vegetation.7z) (16Mb)

Пример изображения построенного на основе данных VMap0 (щелкните на картинке, чтобы получить увеличенную версию с легендой).

<a rel="nofollow" class="external text" href="/images/vmap0-01b.jpg"></a>[![Vmap0-01.gif](/images/wiki/_shared/Vmap0-01.gif)](/images/wiki/_shared/Vmap0-01.gif)

## <a id="Ссылки_по_теме"></a>Ссылки по теме

- [Vmap0 - описание данных](/qa/vmap0-about/)
- [Vmap0 - кодификатор](/qa/vmap0-code/)
- [Vector Product Format (VPF) Overview](http://www.nga.mil/portal/site/nga01/index.jsp?epi-content=GENERIC&amp;itemID=a2986591e1b3af00VgnVCMServer23727a95RCRD&amp;beanID=1629630080&amp;viewID=Article)
- [VMap1 - получение данных](/qa/vmap1/)
