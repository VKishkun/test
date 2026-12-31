---
title: 'ShortcutManager - панель инструментов для запуска внешних приложений в QGIS'
ann: 'Описание инструмента для создания панели внешних инструментов в QGIS.'
created: 2015-03-31
authors:
  - name: 'Максим Дубинин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2'
forumThread: 18876
---

Если вы каждый день открываете QGIS, он превращается для вас в своеобразную операционную среду и скоро начинает казаться удобным запускать некоторые другие инструменты прямо из него, а не другими средствами операционной системы.

[Shortcut Manager](http://plugins.qgis.org/plugins/shortcut_manager/) - это инструмент для создания своей панели инструментов в QGIS, на которой можно разместить ярлыки для любых внешних программ или ассоциированных файлов.

Другим способом применения модуля является создание преднастроенных установщиков QGIS "заточенных" на решение каких-то задач, где требуется запуск нескольких внешних инструментов и их удобно сложить на одну панель.

<table bgcolor="Lightblue">
<tbody><tr>
<td>Создано в
</td>
<td><a href="http://nextgis.ru" rel="nofollow"><img alt="Nextgis.png" src="/images/wiki/_shared/Nextgis.png" decoding="async" width="100" height="33"></a>
</td>
<td>Веб ГИС для вашей организации по доступной цене
</td></tr></tbody></table>

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Замечания по установке](#Замечания_по_установке)
- [2 Работа с расширением](#Работа_с_расширением)
- [3 Контакты](#Контакты)
- [4 Ссылки по теме](#Ссылки_по_теме)

### <a id="Замечания_по_установке"></a>Замечания по установке

Расширение доступно из [официального репозитория](http://plugins.qgis.org/plugins/shortcut_manager/).

Shortcut Manager находится в разработке и протестирован с QGIS 2.6 и выше. Расширение работает в Windows и Linux (Ubuntu).

Исходный код модуля ([репозиторий](https://github.com/nextgis/shortcut_manager) на Github) можно получить выполнив команду

```
git clone git@github.com:nextgis/shortcut_manager.git
```

### <a id="Работа_с_расширением"></a>Работа с расширением

После установки расширения в панели инструментов Модули появится подменю расширения с кнопкой вызова. Кнопка открывает контейнер ярлыков, изначально он пуст.

[![Shortcutmanager-01.png](/images/wiki/shortcut_manager/Shortcutmanager-01.png)](/images/wiki/shortcut_manager/Shortcutmanager-01.png)

Для создания ярлыка нужно создать "Создать ярлык". В появившемся окне найти нужную вам программу или файл.

[![Shortcutmanager-02.png](/images/wiki/shortcut_manager/Shortcutmanager-02.png)](/images/wiki/shortcut_manager/Shortcutmanager-02.png)

Указать имя для ярлыка:

[![Shortcutmanager-03.png](/images/wiki/shortcut_manager/Shortcutmanager-03.png)](/images/wiki/shortcut_manager/Shortcutmanager-03.png)

Выбрать иконку (автоматически будет взята иконка из файла, но можно выбрать и другую):

[![Shortcutmanager-04.png](/images/wiki/shortcut_manager/Shortcutmanager-04.png)](/images/wiki/shortcut_manager/Shortcutmanager-04.png)

После чего нажать завершить. Добавленный ярлык появится на панели управления ярлыками, где можно будет удалить или изменить.

[![Shortcutmanager-05.png](/images/wiki/shortcut_manager/Shortcutmanager-05.png)](/images/wiki/shortcut_manager/Shortcutmanager-05.png)

Ярлык так же появится на панели инструментов:

[![Shortcutmanager-06.png](/images/wiki/shortcut_manager/Shortcutmanager-06.png)](/images/wiki/shortcut_manager/Shortcutmanager-06.png)

Точно таким же образом происходит и работа с ассоциированными в системе документами. Вы можете выбрать в качестве ярлыка например документ и, если он имеет ассоциацию в системе (текстовый редактор), то при щелчке на нем он будет автоматически открыт в этом редакторе.

[![Shortcutmanager-07.png](/images/wiki/shortcut_manager/Shortcutmanager-07.png)](/images/wiki/shortcut_manager/Shortcutmanager-07.png)

Или на панели:

[![Shortcutmanager-08.png](/images/wiki/shortcut_manager/Shortcutmanager-08.png)](/images/wiki/shortcut_manager/Shortcutmanager-08.png)

### <a id="Контакты"></a>Контакты

Если вы нашли ошибку или у вас есть предложения по улучшению расширения — воспользуйтесь [багтрекером](https://github.com/nextgis/shortcut_manager/issues). Кроме того, вопросы по использованию расширения можно задать авторам [напрямую](http://nextgis.ru/contact/).

### <a id="Ссылки_по_теме"></a>Ссылки по теме

- [Установка модулей расширения в QGIS](/qa/qgis-install-plugin/)
- [Документация по QGIS](/docs/qgis/)
