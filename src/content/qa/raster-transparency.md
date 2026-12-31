---
title: 'Интерактивное управление прозрачностью растра в QGIS'
ann: 'Инструмент для быстрого управления прозрачностью.'
created: 2011-04-07
authors:
  - name: 'Александр Бруй'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=5325'
forumThread: 7573
---

Raster Transparency — расширение QGIS, позволяющее интерактивно задавать диапазон прозрачных пикселей растра.

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Замечания по установке](#Замечания_по_установке)
- [2 Работа с расширением](#Работа_с_расширением)
- [3 Контакты](#Контакты)
- [4 Ссылки по теме](#Ссылки_по_теме)

### <a id="Замечания_по_установке"></a>Замечания по установке

Расширение доступно из [официального репозитория](http://plugins.qgis.org/plugins/plugins.xml).

Raster Transparency разработан для QGIS версии 1.5.0 и старше и не имеет зависимостей. Расширение будет полезно тем, кто часто работает с классифицированными растрами, содержащими непрерывные значения, например 0-100%.

Исходный код модуля можно получить выполнив команду

```
svn co http://svn.gis-lab.info/raster_transparency raster_transparency
```

### <a id="Работа_с_расширением"></a>Работа с расширением

После активации расширения в левой части окна QGIS появится еще одна панель

[![Raster-transparency-01.png](/images/wiki/raster-transparency/Raster-transparency-01.png)](/images/wiki/raster-transparency/Raster-transparency-01.png)

Пользоваться расширением очень просто:

1. В таблице содержания (TOC) выбираем нужный растровый слой. Если выбран неподдерживаемый тип слоя, панель расширения блокируется.
2. При помощи ползунков задаем диапазоны значений пикселей, которые нужно сделать прозрачными. Верхний ползунок позволяет задавать значения «снизу», начиная с минимального значения, а нижний — «сверху», начиная с максимального значения.
3. После отпускания ползунка заданный диапазон значений будет трактоваться как прозрачный.

[![Raster-transparency-02.png](/images/wiki/raster-transparency/Raster-transparency-02.png)](/images/wiki/raster-transparency/Raster-transparency-02.png)

Еще несколько примеров. Исходный растр со значениями от 0 до 100 раскрашенный стандартной палитрой.

[![Raster-transparency-03.png](/images/wiki/raster-transparency/Raster-transparency-03.png)](/images/wiki/raster-transparency/Raster-transparency-03.png)

Результат работы расширения, слайдер установлен в значение 23, это означает, что все классы от 0 до 23 будут сделаны прозрачными:

[![Raster-transparency-04.png](/images/wiki/raster-transparency/Raster-transparency-04.png)](/images/wiki/raster-transparency/Raster-transparency-04.png)

Небольшое видео, демонстрирующее работу расширения можно посмотреть [здесь](http://screencast.com/t/K3FvtDlDe).

### <a id="Контакты"></a>Контакты

Если вы нашли ошибку или у вас есть предложения по улучшению расширения — воспользуйтесь [багтрекером](http://hub.qgis.org/projects/raster-transparency).

### <a id="Ссылки_по_теме"></a>Ссылки по теме

- [Установка модулей расширения в QGIS](/qa/qgis-install-plugin/)
- [Документация по QGIS](/docs/qgis/)
