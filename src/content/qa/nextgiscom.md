---
title: 'Создание Веб ГИС на nextgis.com'
ann: 'Пример использования и описание нюансов nextgis.com - сервиса по созданию своей Веб ГИС'
created: 2016-10-31
authors:
  - name: 'Максим Дубинин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2'
forumThread: 21713
---

<table bgcolor="Lightblue">
<tbody><tr>
<td>Создано в
</td>
<td><a href="http://nextgis.ru" rel="nofollow"><img alt="Nextgis.png" src="/images/wiki/_shared/Nextgis.png" decoding="async" width="100" height="33"></a>
</td>
<td>Веб ГИС для вашей организации по доступной цене
</td></tr></tbody></table>

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Введение](#Введение)
- [2 Общее устройство сервиса](#Общее_устройство_сервиса)
- [3 Условия использования](#Условия_использования)
- [4 Ход работы](#Ход_работы)
  - [4.1 Создание учетной записи](#Создание_учетной_записи)
  - [4.2 Создание Веб ГИС](#Создание_Веб_ГИС)
  - [4.3 Загрузка данных](#Загрузка_данных)
    - [4.3.1 Векторные слои](#Векторные_слои)
    - [4.3.2 Векторные стили](#Векторные_стили)
    - [4.3.3 Растровые слои](#Растровые_слои)
    - [4.3.4 Растровые стили](#Растровые_стили)
  - [4.4 Создание веб карты](#Создание_веб_карты)
  - [4.5 Сервисы](#Сервисы)
  - [4.6 Регулирование доступа](#Регулирование_доступа)
- [5 Заключение](#Заключение)
- [6 Полезные ссылки](#Полезные_ссылки)

## <a id="Введение"></a>Введение

Если вы уже используете ГИС или только начинаете, наверняка перед вами возникает задача поделиться результатами своей работы с коллегами или публикой удобным образом. Конечно, вы можете просто послать файлы или скриншоты почтой или раздать их через dropbox/google drive и т.п. До поры до времени такой подход вполне работоспособен.

Но что если вам:

- Лень "возиться" с файлами (они большие, их много, надо как-то передавать стили и т.д.).
- Нужно чтобы принимающая сторона не просто получила данные, а увидела их представление в нужном вам виде.
- Нужно быстро организовать общее хранилище данных для команды.

В этой статье приводится краткая информация про сервис nextgis.com - новую разработку компании NextGIS, позволяющую организовать хранилище геоданных с функциями визуализации, организации сервисов доступа (WMS, WFS) и управления данными.

Важные моменты:

- Эта статья (и пока сервис в целом) исходит из предпосылки, что у вас уже есть геоданные.
- Эта статья не является сравнением сервисов. Если вам нравится другой сервис - отлично, напишите про него отдельную статью.

Если вам нужно больше информации, вы можете ознакомиться с руководством "Введение в Веб ГИС" (ссылки см. ниже).

## <a id="Общее_устройство_сервиса"></a>Общее устройство сервиса

Сервис представляет собой серверное приложение. Пользователь сервиса получает адрес вида username.nextgis.com, перейдя по которому и авторизовавшись, он может:

- Загружать свои векторные данные в форматах ESRI Shape, GeoJSON для создания векторных слоёв
- Загружать свои растровые данные в формате GeoTIFF для создания растровых слоёв
- Создавать подключения к сервисам WMS, использовать эти подключения для создания слоёв WMS
- Создавать подключения к базам PostGIS, использовать эти подключения для создания слоёв PostGIS
- Объединять созданные слои в веб-карты, настраивать их
- Делиться созданными веб-картами, встраивать их в другие сайты
- Использовать данные через API
- Заводить и настраивать доступ пользователям для совместной работы

Это далеко не полный список возможностей.

Важные определения:

**Ресурс** - в nextgis.com практически всё является ресурсом: слои данных, сервисы, карты, стили. Ресурсы могут быть вложены друг в друга и имеют определенное поведение. Каждый ресурс имеет стандартный набор свойств, имя, права доступа, описание и набор специфичных, например для веб карты это набор слоёв, а для векторного слоя - данные.

## <a id="Условия_использования"></a>Условия использования

На данный момент доступно два плана использования сервиса - бесплатный (Free) и Премиум (Premium). Главное отличие бесплатного плана - невозможность закрывать данные от пользователей. Все данные должны быть доступны для чтения всем пользователям вашей Веб ГИС даже гостям.

Помимо расширенного управления доступом, позволяющим защищать данные от гостей, план Премиум так же дает возможность использовать свой домен и элементы оформления, а так же дает больше производительности и функциональности.

В этой статье идет речь о работе в рамках бесплатного плана.

[Подробное сравнение планов](https://nextgis.ru/nextgis-com/plans/).

## <a id="Ход_работы"></a>Ход работы

Для работы будем использовать набор тестовых данных по городу Крымск. Скачать данные для самостоятельной работы можно [здесь](https://github.com/nextgis/testdata/tree/master/ngw_krymsk).

### <a id="Создание_учетной_записи"></a>Создание учетной записи

Чтобы начать работу, зайдем на nextgis.ru и нажмем на кнопку "Создать Веб ГИС".

Если вы еще не сделали этого раньше, нужно будет зарегистрироваться. Регистрация позволит вам получить свою учетную запись в NextGIS (т.н. NextGIS ID), использовать её сервисы, скачивать ПО и данные и т.д.

Просто введите свой адрес электронной почты и пароль. Дождитесь письма и подтвердите свой адрес электронной почты.

### <a id="Создание_Веб_ГИС"></a>Создание Веб ГИС

Веб ГИС является одним из сервисов NextGIS, поэтому, после того как вы зарегистрировались, нужно создать собственно Веб ГИС. Собственно всё, что для этого нужно, это выбрать для неё уникальное имя, описание и язык интерфейса.

Создание вашей Веб ГИС займет несколько минут и о готовности сообщат по электронной почте.

После создания:

- Изменить имя нельзя.
- Описание пока изменить нельзя, но будет можно.
- Язык интерфейса изменять можно, но некоторые специфичные вещи (например имя администратор/administrator, название основной карты/main webmap) автоматически не переведутся.

После создания, просто перейдите по адресу вашей Веб ГИС и вы попадёте в её административный интерфейс.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/nextgiscom/Nextgiscom-01.png" class="image"><img alt="" src="/images/wiki/nextgiscom/Nextgiscom-01.png" decoding="async" width="700" height="448" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/nextgiscom/Nextgiscom-01.png" class="internal" title="Увеличить"></a></div><center>Административный интерфейс nextgis.com</center></div></div></div>

### <a id="Загрузка_данных"></a>Загрузка данных

Веб ГИС мы создали, но данными не наполнили, займемся этим.

Создание ресурсов и наполнение их данными делается с помощью панели справа (Создать ресурс).

Для начала создадим группу (папку). Как и папки на диске - группы удобный способ организовать данные. В панели справа выберите Группа ресурсов и введите имя: Krymsk. Нажмите Создать. После создания, группа автоматически станет активной и следующие ресурсы будут создаваться уже в ней.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/nextgiscom/Nextgiscom-02.png" class="image"><img alt="" src="/images/wiki/nextgiscom/Nextgiscom-02.png" decoding="async" width="700" height="488" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/nextgiscom/Nextgiscom-02.png" class="internal" title="Увеличить"></a></div><center>Создание группы</center></div></div></div>

#### <a id="Векторные_слои"></a>Векторные слои

Загрузим несколько векторных слоёв.

1. В панели справа выберем Векторный слой
2. Зададим наименование: admin
3. Переключимся на вкладку Векторный слой и, либо нажмем на ссылку в области загрузки данных или перетащим на неё файл admin.geojson
4. Нажмем Создать

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/nextgiscom/Nextgiscom-03.png" class="image"><img alt="" src="/images/wiki/nextgiscom/Nextgiscom-03.png" decoding="async" width="700" height="490" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/nextgiscom/Nextgiscom-03.png" class="internal" title="Увеличить"></a></div><center>Создание векторного слоя</center></div></div></div>

То же самое повторим со слоем Здания (buildings) и Дороги (highways) самостоятельно.

#### <a id="Векторные_стили"></a>Векторные стили

Как и в других уважающих себя ГИС, в nextgis.com представление данных отделено от самих данных. Поэтому, чтобы *показать* данные слоя на карте, нужно сначала создать для них стиль.

Делается это просто:

1. Выбираем слой для которого нужно создать стиль
2. Выбираем тип стиля (MapServer или QGIS)
3. В зависимости от того, что выбрано - либо редактируем текстовое представление стиля руками, либо загружаем файл QML (получить его можно настроив и сохранив стиль в QGIS)

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/nextgiscom/Nextgiscom-05.png" class="image"><img alt="" src="/images/wiki/nextgiscom/Nextgiscom-05.png" decoding="async" width="700" height="348" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/nextgiscom/Nextgiscom-05.png" class="internal" title="Увеличить"></a></div><center>Векторный слой (дороги) и вложенный стиль (highway-style), справа - два варианта стилей</center></div></div></div>

Важные свойства стилей:

- Стиль это тоже ресурс и с ним можно производить те же действия, что и с остальными (создавать, удалять, переименовывать и т.д.);
- У одного слоя стилей может быть несколько;
- На карты кладутся стили (представления данных), а не слои (сами данные)!

Еще одно важное свойство стиля - стиль зависит от того, чем он будет рисоваться (движка отрисовки-рендеринга), поэтому форматов стилей может быть несколько. На данный момент, отрисовывать данные в nextgis.com можно с помощью MapServer и QGIS. Каждый из них имеет свой набор достоинств и недостатков. Сравним их:

**Стили MapServer**

- Плюсы
  - Человекочитаемые, можно редактировать вручную
  - Достаточно стабильны
- Минусы
  - Нет визуального редактора
  - Относительно слабые возможности визуализации

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/nextgiscom/Nextgiscom-04.png" class="image"><img alt="" src="/images/wiki/nextgiscom/Nextgiscom-04.png" decoding="async" width="700" height="290" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/nextgiscom/Nextgiscom-04.png" class="internal" title="Увеличить"></a></div><center>Пример стиля MapServer для полигонального слоя</center></div></div></div>

**Стили QGIS**

- Плюсы
  - Человеконечитаемые, XML трудно понять.
  - Продвинутые возможности визуализации
- Минусы
  - Удобно редактировать только в интерфейсе QGIS
  - Быстро развиваются, отдельные элементы могут не поддерживаться прошлыми версиями программы.

#### <a id="Растровые_слои"></a>Растровые слои

В Веб ГИС также можно загружать и растровые данные. Подход точно такой же. На вход принимаются данные в формате GeoTIFF. Растры должны быть трехканальными (RGB).

#### <a id="Растровые_стили"></a>Растровые стили

Для отображения растрового слоя, так же как и для векторного нужен стиль. Но, в отличие от векторного, растровый стиль является просто заглушкой и настраивать/изменять его пока нельзя.

### <a id="Создание_веб_карты"></a>Создание веб карты

Веб-карта в сервисе nextgis.com не единственным продуктом систмы. В отличие от конкурентов, сервис позиционируется в первую очередь как средство создания Веб ГИС и хранения геоданных и только потом как визуализатор. Это следствие того, что сервис является частью общей инфраструктуры ГИС, включающей так же настольные, мобильные клиенты и средства разработки. В такой, более широкой картине мира, веб-карты хоть и полезны, но не обязательно первичны. Первичны средства удобной дистрибуции данных между компонентами системы, их хранения и обеспечения доступа.

Тем не менее, если слои созданы, наполнены данными, раскрашены (т.е. заведены стили), то можно сделать из них веб-карту.

Делается это так:

1\. Создаём новый ресурс - Веб Карта, как обычно, указываем ему имя

<div class="thumb tnone"><div class="thumbinner" style="width:731px;"><a href="/images/wiki/nextgiscom/Nextgiscom-06.png" class="image"><img alt="" src="/images/wiki/nextgiscom/Nextgiscom-06.png" decoding="async" width="729" height="301" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/nextgiscom/Nextgiscom-06.png" class="internal" title="Увеличить"></a></div><center>Новый ресурс - Веб-карта</center></div></div></div>

2\. Добавляем необходимые слои (их можно перетаскивать вверх и вниз). Если вы не видите в списке нужного слоя проверьте, создан ли для него стиль (см. выше).

3\. Настраиваем слои, указывая прозрачность, масштабы отображения, включен слой по умолчанию или выключен, название слоя в списке и т.д.

<div class="thumb tnone"><div class="thumbinner" style="width:730px;"><a href="/images/wiki/nextgiscom/Nextgiscom-07.png" class="image"><img alt="" src="/images/wiki/nextgiscom/Nextgiscom-07.png" decoding="async" width="728" height="365" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/nextgiscom/Nextgiscom-07.png" class="internal" title="Увеличить"></a></div><center>Добавление и настройка слоёв на веб-карте</center></div></div></div>

4\. Дополнительная настройка веб-карты в целом, например чтобы карта сразу открывалась на нужном месте, можно указать её начальный охват (руками введя координаты или "взяв" их с одного из слоёв.

<div class="thumb tnone"><div class="thumbinner" style="width:727px;"><a href="/images/wiki/nextgiscom/Nextgiscom-07.png" class="image"><img alt="" src="/images/wiki/nextgiscom/Nextgiscom-07.png" decoding="async" width="725" height="363" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/nextgiscom/Nextgiscom-07.png" class="internal" title="Увеличить"></a></div><center>Выбор слоя для начального охвата карты</center></div></div></div>

5\. Наконец после создания, карту можно открыть и посмотреть.

<div class="thumb tnone"><div class="thumbinner" style="width:727px;"><a href="/images/wiki/nextgiscom/Nextgiscom-15.png" class="image"><img alt="" src="/images/wiki/nextgiscom/Nextgiscom-15.png" decoding="async" width="725" height="512" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/nextgiscom/Nextgiscom-15.png" class="internal" title="Увеличить"></a></div><center>Веб-карта</center></div></div></div>

А вот так выглядит ссылка на ресурс Веб-карта, которой можно поделиться с коллегами и друзьями: <https://demo.nextgis.ru/resource/4419/display>

### <a id="Сервисы"></a>Сервисы

Данные загружены, карты нарисованы - прекрасно. Но выше мы говорили о том, что nextgis.com это не столько карты, сколько данные и их доставка. А значит нам нужны методы доставки данных в наши приложения. Желательно, чтобы они были стандартизованы OGC.

На данный момент nextgis.com умеет предоставлять два вида сервисов WMS и WFS-T.

Создадим WMS сервис. Процесс создания практически полностью аналогичен созданию Веб-карты.

1\. Нажимаем создать WMS сервис. Задаём название:

<div class="thumb tnone"><div class="thumbinner" style="width:726px;"><a href="/images/wiki/nextgiscom/Nextgiscom-12.png" class="image"><img alt="" src="/images/wiki/nextgiscom/Nextgiscom-12.png" decoding="async" width="724" height="268" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/nextgiscom/Nextgiscom-12.png" class="internal" title="Увеличить"></a></div><center>Новый ресурс - WMS сервис</center></div></div></div>

2\. Так же как и в веб-карте, "набираем" слои и задаем их порядок, указываем некоторые параметры

<div class="thumb tnone"><div class="thumbinner" style="width:730px;"><a href="/images/wiki/nextgiscom/Nextgiscom-13.png" class="image"><img alt="" src="/images/wiki/nextgiscom/Nextgiscom-13.png" decoding="async" width="728" height="313" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/nextgiscom/Nextgiscom-13.png" class="internal" title="Увеличить"></a></div><center>Слои WMS сервиса</center></div></div></div>

3\. Нажимаем Создать. В описании сервиса будет указана ссылка которую нужно использовать чтобы добавить новый сервис и его слои в свою настольную ГИС или приложение.

<div class="thumb tnone"><div class="thumbinner" style="width:719px;"><a href="/images/wiki/nextgiscom/Nextgiscom-14.png" class="image"><img alt="" src="/images/wiki/nextgiscom/Nextgiscom-14.png" decoding="async" width="717" height="364" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/nextgiscom/Nextgiscom-14.png" class="internal" title="Увеличить"></a></div><center>Результат создания WMS сервиса</center></div></div></div>

### <a id="Регулирование_доступа"></a>Регулирование доступа

Ваша Веб ГИС на nextgis.com из коробки поддерживает многопользовательскую работу. Вы можете создавать пользователей для совместного редактирования слоёв или для загрузки данных или даже управления ресурсами Веб ГИС. Администратор Веб ГИС может создавать пользователей через Панель управления.

Этих пользователей он же может назначать редакторами или администраторами.

<div class="thumb tnone"><div class="thumbinner" style="width:729px;"><a href="/images/wiki/nextgiscom/Nextgiscom-09.png" class="image"><img alt="" src="/images/wiki/nextgiscom/Nextgiscom-09.png" decoding="async" width="727" height="497" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/nextgiscom/Nextgiscom-09.png" class="internal" title="Увеличить"></a></div><center>Создание пользователя</center></div></div></div>

На бесплатном плане:

- Гости могут увидеть (и скачать!) все ресурсы, но не могут их изменить
- Редакторы могут изменять ресурсы
- Администраторы - удалять и создавать новые

Поэтому содержание вкладки Права доступа любого ресурса весьма лаконично:

<div class="thumb tnone"><div class="thumbinner" style="width:728px;"><a href="/images/wiki/nextgiscom/Nextgiscom-10.png" class="image"><img alt="" src="/images/wiki/nextgiscom/Nextgiscom-10.png" decoding="async" width="726" height="254" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/nextgiscom/Nextgiscom-10.png" class="internal" title="Увеличить"></a></div><center>Права доступа на бесплатном плане</center></div></div></div>

Возможностей на платном плане неизмеримо больше. Вы можете:

- Создавать свои группы
- Назначать разным ресурсам разные права для разных пользователей
- многое другое

<div class="thumb tnone"><div class="thumbinner" style="width:728px;"><a href="/images/wiki/nextgiscom/Nextgiscom-11.png" class="image"><img alt="" src="/images/wiki/nextgiscom/Nextgiscom-11.png" decoding="async" width="726" height="796" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/nextgiscom/Nextgiscom-11.png" class="internal" title="Увеличить"></a></div><center>Права доступа на плане Премиум</center></div></div></div>

## <a id="Заключение"></a>Заключение

Сервис только начал свою работу, но уже используется сотнями пользователей по всему миру. Возможных направлений развития очень много и авторам очень важна обратная связь как для облегчения сиюминутных задач, снятия барьеров вхождения, так и для определения направлений стратегического развития.

## <a id="Полезные_ссылки"></a>Полезные ссылки

- [Главная страница сервиса nextgis.com](https://nextgis.com)
- [Начало работы с Веб ГИС](https://docs.nextgis.ru/docs_ngcom/source/toc.html)
- [Обратная связь](https://nextgis.ru/help/)
