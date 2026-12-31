---
title: 'Использование сервиса Экспресс Космоснимки из QGIS'
ann: 'Инструмент для работы с материалами сервиса Экспресс Космоснимки из проекта QGIS.'
created: 2013-03-11
authors:
  - name: 'Максим Дубинин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2'
forumThread: 13100
---

Разработка расширения выполнена [NextGIS](http://nextgis.ru) в рамках совместного проекта с [ИТЦ Сканэкс](http://scanex.ru).

Назначение инструмента — быстрое добавление базовой подложки и слоев, доступных пользователю по индивидуальному ключу [Экспресс Космоснимки](http://express.kosmosnimki.ru). Этот [сервис](http://search.kosmosnimki.ru/#express) позволяет отбирать и заказывать космическую съемку, а также предоставляет интерфейсы доступа к заказанным данным. Для получения более полной информации по условиям поставки и стоимости данных и мозаик обращайтесь, пожалуйста в Отдел продаж ИТЦ СКАНЭКС (тел.: +7(495) 739-73-85, e-mail: sales@scanex.ru).

<table bgcolor="Lightblue">
<tbody><tr>
<td>Создано в
</td>
<td><a href="http://nextgis.ru" rel="nofollow"><img alt="Nextgis.png" src="/images/wiki/_shared/Nextgis.png" decoding="async" width="100" height="33"></a>
</td>
<td>Веб ГИС для вашей организации по доступной цене
</td></tr></tbody></table>

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Получение и установка](#Получение_и_установка)
- [2 Работа с расширением](#Работа_с_расширением)
- [3 Контакты](#Контакты)
- [4 Ссылки по теме](#Ссылки_по_теме)

## <a id="Получение_и_установка"></a>Получение и установка

Расширение доступно из [официального репозитория](http://plugins.qgis.org/plugins/plugins.xml). Установка модуля осуществляется стандартными средствами ([подробнее](/qa/qgis-install-plugin/)). На данный момент модуль носит статус "экспериментального", поэтому при его установке из QGIS необходимо, чтобы было включено отображение экспериментальных модулей, иначе он не будет показан в списке доступных для установки ([подробнее](/qa/qgis-install-plugin/#.D0.A3.D1.81.D1.82.D0.B0.D0.BD.D0.BE.D0.B2.D0.BA.D0.B0_.D1.8D.D0.BA.D1.81.D0.BF.D0.B5.D1.80.D0.B8.D0.BC.D0.B5.D0.BD.D1.82.D0.B0.D0.BB.D1.8C.D0.BD.D1.8B.D1.85_.D0.BC.D0.BE.D0.B4.D1.83.D0.BB.D0.B5.D0.B9)).

Модуль ScanexExpress разработан для QGIS 1.9.0 или старше, для своей работы не требует наличия дополнительных модулей.

Исходный код модуля (лицензия GNU GPL v2, язык разработки Python) можно получить на [Github](https://github.com/nextgis/scanex_express) или выполнив команду:

```
git clone https://github.com/nextgis/scanex_express.git
```

## <a id="Работа_с_расширением"></a>Работа с расширением

После установки и включения расширения, в меню "Интернет" появляется пункт "ScanexExpress", на панели инструментов "Интернет" добавляются две кнопки:

[![Панель инструментов модуля](/images/wiki/express-kosmosnimki-qgis/Scaneexpress-01.gif)](/images/wiki/express-kosmosnimki-qgis/Scaneexpress-01.gif "Панель инструментов модуля")

Первая кнопка "Базовое покрытие" позволяет загрузить базовую бесплатную подложку сервиса Kosmosnimki.ru (данные Landsat, IRS, 55 городов IKONOS).

<div class="thumb tnone"><div class="thumbinner" style="width:700px;"><a href="/images/wiki/express-kosmosnimki-qgis/Scaneexpress-02.jpg" class="image"><img alt="" src="/images/wiki/express-kosmosnimki-qgis/Scaneexpress-02.jpg" decoding="async" width="698" height="580" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/express-kosmosnimki-qgis/Scaneexpress-02.jpg" class="internal" title="Увеличить"></a></div><center>Общий вид окна программы с базовой подложкой сервиса (видно покрытие данными IRS)</center></div></div></div>

Вторая кнопка "Мои слои" открывает диалог подключения к сервису Экспресс Космоснимки и использования данных этого сервиса.

<div class="thumb tnone"><div class="thumbinner" style="width:547px;"><a href="/images/wiki/express-kosmosnimki-qgis/Scaneexpress-03.gif" class="image"><img alt="" src="/images/wiki/express-kosmosnimki-qgis/Scaneexpress-03.gif" decoding="async" width="545" height="429" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/express-kosmosnimki-qgis/Scaneexpress-03.gif" class="internal" title="Увеличить"></a></div><center>Диалоговое окно "Мои слои"</center></div></div></div>

Подключение к сервису требует наличия индивидуального ключа авторизации (API-ключ прямого доступа). Подключение позволяет осуществлять доступ к результатам заказов непосредственно из QGIS. Если у Вас нет ключа, Вы можете его получить, нажав кнопку "Получить API-ключ". Далее, регистрируетесь как пользователь сервиса, либо вводите параметры уже существующей у Вас учетной записи. После оформления заказа в Отделе Продаж ИТЦ СКАНЭКС, администратор активирует полученный Вами API-ключ прямого доступа. Если Вы уже оформляли заказ ранее, то после ввода параметров учетной записи, ключ будет получен автоматически и добавлен в поле. Далее необходимо нажать кнопку "Подключиться". Для того чтобы при повторном подключении заново не вводить API-ключ, поставьте галочку " Сохранить API-ключ".

<div class="thumb tnone"><div class="thumbinner" style="width:685px;"><a href="/images/wiki/express-kosmosnimki-qgis/Scaneexpress-04.gif" class="image"><img alt="" src="/images/wiki/express-kosmosnimki-qgis/Scaneexpress-04.gif" decoding="async" width="683" height="465" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/express-kosmosnimki-qgis/Scaneexpress-04.gif" class="internal" title="Увеличить"></a></div><center>Диалоговое окно "Мои слои" после авторизации по ключу</center></div></div></div>

После успешного подключения, станут доступны купленные Вами наборы данных.

Для загрузки данных используется протокол WMS.

## <a id="Контакты"></a>Контакты

Если вы нашли ошибку или у вас есть предложения по улучшению расширения — воспользуйтесь [багтрекером](http://hub.qgis.org/projects/scanexexpress/issues). Кроме того, вопросы относительно расширения можно задать авторам [напрямую](http://www.nextgis.ru/contact/).

## <a id="Ссылки_по_теме"></a>Ссылки по теме

- [Сервис "Экспресс Космоснимки"](http://search.kosmosnimki.ru/#express)
- [Регистрация в сервисе "Экспресс Космоснимки"](http://my.kosmosnimki.ru/Account/Registration)
