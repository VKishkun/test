---
title: 'Geodesy Online - описание сервиса'
ann: 'Онлайн сервис для пересчета координат точек и установления параметров связи систем координат'
created: 2021-04-17
authors:
  - name: 'Geodesy Online'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=26997'
forumThread: 26997
---

## <a id="Обзор_сервиса"></a>Обзор сервиса

Современный комплекс онлайн сервисов для специалистов по геоинформационным технологиям и инженеров в области геопространственных данных **[Geodesy Online](https://geodesy.online/)** запустил новый веб-сервис для пересчета координат точек и установления параметров связи систем координат **[Geodesy Transform](https://transform.geodesy.online/)**

[<img alt="Geodesy Transform" src="/images/wiki/geodesy-online/Geodesy.online.overview.2.jpg" decoding="async" width="600" height="263">](/images/wiki/geodesy-online/Geodesy.online.overview.2.jpg "Geodesy Transform")

**[Geodesy Transform](https://transform.geodesy.online/)** представляет собой геодезическую программу, работающую в браузере, как вебсайт. Вы можете открыть ее на телефоне, компьютере, планшете или на любом другом устройстве, где есть браузер и интернет. Новый онлайн сервис позволяет пересчитывать точки между системами координат, устанавливать параметры связи, создавать свои системы координат. Поддерживает геоцентрические, сферические, плоские системы координат, различные типы проекций, модели геоидов. Осуществляет поиск высот по модели SRTM, пересчет нормальных высот в геодезические и обратно.

## <a id="Список_возможностей"></a>Список возможностей

Посмотрим более подробно на список возможностей Geodesy Transform.

- **Пересчет точек из одной системы координат в другую**
- **Поддержка геоцентрических, сферических, плоских систем координат**
- **Поддержка поперечно-цилиндрической проекции Меркатора, равноугольной конической проекции Ламберта и др.**

Пересчет точек - классическая задача для геодезии. Geodesy Transform поддерживает популярные типы СК и успешно справляется с задачей пересчета.

[<img alt="Geodesy Transform" src="/images/wiki/geodesy-online/Geodesy.online.overview.3.jpg" decoding="async" width="600" height="281">](/images/wiki/geodesy-online/Geodesy.online.overview.3.jpg "Geodesy Transform")

- **База данных популярных систем координат**
- **Создание новых систем координат**
- **Копирование систем координат**
- **Редактирование параметров систем координат**

Отличительной чертой Geodesy Transform является не только возможность выбора системы координат из списка (на данный момент представлено около 3000 систем сгруппированных по странам), но и создание новой системы координат. Функция копирования существующей системы координат будет полезна и сэкономит время при создании новой СК.

[<img alt="Geodesy Transform" src="/images/wiki/geodesy-online/Geodesy.online.overview.4.jpg" decoding="async" width="600" height="287">](/images/wiki/geodesy-online/Geodesy.online.overview.4.jpg "Geodesy Transform")

- **Поддержка моделей геоидов EGM 96, EGM 2008**
- **Расчет аномалий геоида**
- **Пересчет нормальных (ортометрических) высот в геодезические и обратно**

В приложении доступны популярные модели геоидов EGM 96 и EGM 2008. EGM 96 доступен с частотой шага 5', EGM 2008 с частотой шага 2,5' и 1'. Geodesy Transform позволяет устанавливать различные модели геоида для разных систем координат отдельно и выполнять расчеты между ними.

[<img alt="Geodesy Transform" src="/images/wiki/geodesy-online/Geodesy.online.overview.5.jpg" decoding="async" width="600" height="295">](/images/wiki/geodesy-online/Geodesy.online.overview.5.jpg "Geodesy Transform")

- **Поддержка различных единиц измерения**
- **Импорт/экспорт проектов**

Концепция Geodesy Transform предполагает работу в рамках отдельного проекта. Вначале необходимо создать хотя бы один проект. Настройки проекта предлагают широкий выбор линейных и угловых единиц измерения (градусы, радианы, гоны, милы, метры, футы). Здесь также задается режим работы (пересчет или калибровка) и некоторые настройки, связанные с отображением карты и таблиц с точками.

[<img alt="Geodesy Transform" src="/images/wiki/geodesy-online/Geodesy.online.overview.6.jpg" decoding="async" width="600" height="292">](/images/wiki/geodesy-online/Geodesy.online.overview.6.jpg "Geodesy Transform")

- **Скрытые параметры СК**

Интересной особенностью приложения является возможность скрывать параметры систем координат, которые при импорте проекта будут недоступны для просмотра. Такая возможность пригодится, если вы хотите поделиться проектом с другим пользователем, но при этом не хотите раскрывать параметры систем.

[<img alt="Geodesy Transform" src="/images/wiki/geodesy-online/Geodesy.online.overview.7.jpg" decoding="async" width="600" height="229">](/images/wiki/geodesy-online/Geodesy.online.overview.7.jpg "Geodesy Transform")

- **Коррекция координат точек в плане и по высоте**

Особенностью Geodesy Transform является поддержка коррекций по высоте и в плане. Представлены такие методы преобразований, как аффинное, гельмерт, смещение осей, аппроксимирующая плоскость, смещение по высоте.

[<img alt="Geodesy Transform" src="/images/wiki/geodesy-online/Geodesy.online.overview.8.jpg" decoding="async" width="600" height="295">](/images/wiki/geodesy-online/Geodesy.online.overview.8.jpg "Geodesy Transform")

- **Установление параметров связи между геоцентрическими, геодезическими и плоскими системами координат**

Установление параметров связи - ключевая особенность Geodesy Transform. Команда Geodesy Online предоставила простой и удобный инструмент для решения технически непростой задачи. Режим калибровки позволит осуществить поиск параметров связи систем строгим методом наименьших квадратов.

[<img alt="Geodesy Transform" src="/images/wiki/geodesy-online/Geodesy.online.overview.9.jpg" decoding="async" width="600" height="260">](/images/wiki/geodesy-online/Geodesy.online.overview.9.jpg "Geodesy Transform")

- **Импорт/экспорт точек в TXT формате**
- **Ручной ввод координат**

Ввод точек может осуществляться как вручную так и с помощью импорта из файла. Функция импорта и экспорта точек настраивается очень гибко. Пользователь может настроить такие параметры, как десятичный разделитель, разделитель групп разрядов, последовательность колонок, единицы измерения и некоторые другие. Все это позволяет легко подстроиться практически под любой формат текстового файла при импорте точек. Возможен экспорт точек в KML формате для последующего использования, например, в навигаторах или в Google Earth.

[<img alt="Geodesy Transform" src="/images/wiki/geodesy-online/Geodesy.online.overview.10.jpg" decoding="async" width="600" height="190">](/images/wiki/geodesy-online/Geodesy.online.overview.10.jpg "Geodesy Transform")

- **Экспорт точек в KML формате**

[<img alt="Geodesy Transform" src="/images/wiki/geodesy-online/Geodesy.online.overview.16.jpg" decoding="async" width="600" height="537">](/images/wiki/geodesy-online/Geodesy.online.overview.16.jpg "Geodesy Transform")

- **Отображение точек на карте OpenStreetMap**
- **Интерактивное создание точки кликом на карте**

Для удобства пользователя введенные точки могут отображаться на веб-карте. Предусмотрен ввод точки кликом на карте.

- **Точечная диаграмма для отображения точек локальных систем координат**

Для отображения точек в локальных системах, параметры которых неизвестны, Geodesy Transform предоставляет точечную диаграмму на координатной плоскости.

[<img alt="Geodesy Transform" src="/images/wiki/geodesy-online/Geodesy.online.overview.11.jpg" decoding="async" width="600" height="493">](/images/wiki/geodesy-online/Geodesy.online.overview.11.jpg "Geodesy Transform")

- **Определение и преобразование координат вашего местоположения в любую из поддерживаемых систем координат**

Предположим вы работаете на сайте с устройства, в котором есть GPS модуль, например, со смартфона или планшета. В таком случае вы сможете добавить координаты вашего местоположения как точку в таблицу и пересчитать в другую систему координат.

[<img alt="Geodesy Transform" src="/images/wiki/geodesy-online/Geodesy.online.overview.12.jpg" decoding="async" width="600" height="225">](/images/wiki/geodesy-online/Geodesy.online.overview.12.jpg "Geodesy Transform")

- **Импорт систем координат из формата Mapinfo (TMERC, LCC)**

Системы координат в файле Mapinfo? Загрузите файл и добавьте их прямо оттуда. Также Geodesy Transform позволяет импортировать отдельные строки из mapinfo файла.

[<img alt="Geodesy Transform" src="/images/wiki/geodesy-online/Geodesy.online.overview.13.jpg" decoding="async" width="600" height="189">](/images/wiki/geodesy-online/Geodesy.online.overview.13.jpg "Geodesy Transform")

- **Данные о SRTM высотах**

Geodesy Transform предоставляет данные о высоте SRTM (Shuttle Radar Topography Mission). При вводе координат приложение может рассчитать нормальную высоту (H<sub>norm</sub>), эллипсоидальную высоту (H<sub>ell</sub>) и аномалию геоида (A). Последние два параметра рассчитываются, если в настройках системы координат задан геоид.

[<img alt="Geodesy Transform" src="/images/wiki/geodesy-online/Geodesy.online.overview.14.jpg" decoding="async" width="600" height="199">](/images/wiki/geodesy-online/Geodesy.online.overview.14.jpg "Geodesy Transform")

- **[Напишите](https://geodesy.online/#contacts) какие еще функции необходимы вам?**

Сайт разработан энтузиастами для всех, кто, как и мы, влюблен в Геодезию.
