---
title: 'Удаление и копирование векторных и растровых тем из TOC и с диска'
ann: 'Небольшое расширение для Arcview GIS позволяющее сделать работу еще немного удобнее.'
created: 2002-12-08
authors:
  - name: 'Максим Дубинин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2'
forumThread: 991
---

- TOC - table of contents, содержание, легенда. Область в окне Вида (View) где осуществляются операции по визуализации тем.

Перед людьми работающими с большим количеством растровых, векторных тем часто встает задача, как выделив темы удалить их сразу и из View и с диска физически. Например это часто необходимо для отбора снимков (preview Landsat, ASTER). Аналогичная задача стоит в случае копирования выбранных тем в новую папку (например отобранных растров).

Эти задачи удобно решать с помощью расширения Arcview GIS [copyfiles](/programs/avenue/copyfiles.zip).

[![Copy-delete-01.gif](/images/wiki/copy-delete/Copy-delete-01.gif)](/images/wiki/copy-delete/Copy-delete-01.gif)

В отличие от стандартной функции Arcview Manage Data Sources, это расширение работает непосредственно с содержанием вида, на практике это означает, что определив, какую тему вы хотите скопировать/удалить, вам НЕ нужно потом также находить эту тему в списке Manage Data Sources. Нужно просто выделить ее в TOC и осуществить необходимую операцию.

Это расширение позволяет:

1\. Скопировать в другую папку выбранные растровые/векторные темы, в том числе темы Image Analysis'а, вместе с дополнительными файлами avl, aux, rrd, sbn, sbx, tfw. [![Copy-delete-02.gif](/images/wiki/copy-delete/Copy-delete-02.gif)](/images/wiki/copy-delete/Copy-delete-02.gif)

2\. Удалить из вида и с диска выбранные растровые/векторные темы, кроме тем Image Analysis. [![Copy-delete-02.gif](/images/wiki/copy-delete/Copy-delete-02.gif)](/images/wiki/copy-delete/Copy-delete-02.gif)
