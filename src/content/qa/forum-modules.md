---
title: 'Дополнительные модули форума'
created: 2013-01-31
authors:
  - name: 'Максим Дубинин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2'
forumThread: 12760
---

Это список модулей и настроек форума установленных на данный момент. Этот список необходимо иметь в виду при обновлении форума или его переустановке при необходимости.

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Обновление](#Обновление)
- [2 Администрирование форума](#Администрирование_форума)
  - [2.1 AutoMOD](#AutoMOD)
  - [2.2 Enable Browser Language Detection](#Enable_Browser_Language_Detection)
  - [2.3 Forum statistics](#Forum_statistics)
  - [2.4 Easy resize posted images](#Easy_resize_posted_images)
  - [2.5 Hide bots from "Who is online"](#Hide_bots_from_"Who_is_online")
- [3 Стили](#Стили)
  - [3.1 GISLABNEW](#GISLABNEW)
  - [3.2 Mobile](#Mobile)
  - [3.3 Minimalist](#Minimalist)
  - [3.4 Смена стилей через адрес](#Смена_стилей_через_адрес)
  - [3.5 Удаление sid в гостевой сессии](#Удаление_sid_в_гостевой_сессии)
- [4 Оповещения и отслеживание новостей](#Оповещения_и_отслеживание_новостей)
  - [4.1 \[Beta\]simple rss mod](#[Beta]simple_rss_mod)
  - [4.2 lastrss](#lastrss)
  - [4.3 Primy Notify](#Primy_Notify)
- [5 Регистрация](#Регистрация)
  - [5.1 Подписка на новости при регистрации](#Подписка_на_новости_при_регистрации)
  - [5.2 Anti-bot question](#Anti-bot_question)
- [6 Дополнительный BBCODE](#Дополнительный_BBCODE)
  - [6.1 \[BETA\] URL + IMG Prompt while posting (friendly bbcode)](<#[BETA]_URL_+_IMG_Prompt_while_posting_(friendly_bbcode)>)
  - [6.2 Подсветка синтаксисов GeShi](#Подсветка_синтаксисов_GeShi)
  - [6.3 BBCODE-SPOILER](#BBCODE-SPOILER)
- [7 Карма](#Карма)
  - [7.1 Скрипты для обновления количества статей пользователя](#Скрипты_для_обновления_количества_статей_пользователя)
  - [7.2 Скрипты для обновления количества проектов пользователя](#Скрипты_для_обновления_количества_проектов_пользователя)
  - [7.3 Reputation System](#Reputation_System)
- [8 Изменения в блок об участнике](#Изменения_в_блок_об_участнике)
- [9 Карты](#Карты)
  - [9.1 Mapbbcode](#Mapbbcode)

## <a id="Обновление"></a>Обновление

Конкретные пункты см. ниже по структуре.

1. Обновление с текущей версии до 3.1.6
2. Easy resize posted images
3. Доработанный стиль форума, соответствующий дизайну gis-lab.info. (Оставить только один стиль - этот).
4. Подписка на новости при регистрации (дополнительный пункт в форме регистрации, по умолчанию "ДА"
5. URL + IMG Prompt while posting (friendly bbcode)
6. Подсветка синтаксисов GeShi
7. BBCODE-SPOILER
8. Скрипты для обновления количества статей пользователя
9. Скрипты для обновления количества проектов пользователя
10. Reputation System
11. Ссылка на карту пользователей при щелчке на город

## <a id="Администрирование_форума"></a>Администрирование форума

### <a id="AutoMOD"></a>AutoMOD

Автоматическая установка и удаление модулей расширения, включает последнюю версию UMIL.

<https://www.phpbb.com/customise/db/official_tool/automod/>

- [Установка самого AutoMOD](https://www.phpbb.com/customise/db/official_tool/automod/faq/f_786)
- [Установка расширений с помощью AutoMOD](https://www.phpbb.com/customise/db/official_tool/automod/faq/f_792)
- Обязательно установить языковой пакет после установки самого AutoMOD ([отсюда](https://www.phpbb.com/customise/db/official_tool/automod/))

### <a id="Enable_Browser_Language_Detection"></a>Enable Browser Language Detection

- [http://www.phpbb.com/community/viewtopic.php?f=69&t=862955](http://www.phpbb.com/community/viewtopic.php?f=69&amp;t=862955)
- [http://gis-lab.info/forum/mods/langdetection/install.xml](https://gis-lab.info/forum/mods/langdetection/install.xml)

### <a id="Forum_statistics"></a>Forum statistics

Статистика открывается при нажатии на слово статистика на главной странице форума

- Модуль, [http://www.phpbb.com/community/viewtopic.php?f=70&t=596634](http://www.phpbb.com/community/viewtopic.php?f=70&amp;t=596634)
- Просмотр на форуме, [http://gis-lab.info/forum/fs.php](https://gis-lab.info/forum/fs.php)

### <a id="Easy_resize_posted_images"></a>Easy resize posted images

[http://www.phpbb.com/community/viewtopic.php?f=70&t=577794](http://www.phpbb.com/community/viewtopic.php?f=70&amp;t=577794)

Убирание времени от даты регистрации (нужна только дата, часы-минуты не нужны)

### <a id="Hide_bots_from_.22Who_is_online.22"></a><a id="Hide_bots_from_&quot;Who_is_online&quot;"></a>Hide bots from "Who is online"

[http://www.phpbb.com/community/viewtopic.php?f=46&t=858595&start=30](http://www.phpbb.com/community/viewtopic.php?f=46&amp;t=858595&amp;start=30)

## <a id="Стили"></a>Стили

### <a id="GISLABNEW"></a>GISLABNEW

Доработанный стиль форума, соответствующий дизайну gis-lab.info.

В файлы стиля продолжают вноситься регулярные доработки.

Используется всеми по умолчанию.

### <a id="Mobile"></a>Mobile

[http://startrekguide.com/community/viewtopic.php?f=39&t=5386&st=0&sk=t&sd=a&hilit=mobile](http://startrekguide.com/community/viewtopic.php?f=39&amp;t=5386&amp;st=0&amp;sk=t&amp;sd=a&amp;hilit=mobile)

### <a id="Minimalist"></a>Minimalist

<http://www.awesomestyles.com/demo/minimalistic>

### <a id="Смена_стилей_через_адрес"></a>Смена стилей через адрес

Включение возможности изменения стилей всеми пользователями через URL, [http://www.phpbb.com/community/viewtopic.php?f=74&t=1288395](http://www.phpbb.com/community/viewtopic.php?f=74&amp;t=1288395)

Примеры:

- [Основной стиль - http://gis-lab.info/forum/?style=1](https://gis-lab.info/forum/?style=1)

### <a id="Удаление_sid_в_гостевой_сессии"></a>Удаление sid в гостевой сессии

<http://www.arg.su/ru-RU/node/112>

## <a id="Оповещения_и_отслеживание_новостей"></a>Оповещения и отслеживание новостей

### <a id=".5BBeta.5Dsimple_rss_mod"></a><a id="[Beta]simple_rss_mod"></a>\[Beta\]simple rss mod

[http://www.phpbb.com/community/viewtopic.php?f=70&t=748885](http://www.phpbb.com/community/viewtopic.php?f=70&amp;t=748885) С исправлениями, чтобы код не "бил" ленту

### lastrss

Трансляция в блог постов из rss-ленты блога

[http://www.phpbb.com/community/viewtopic.php?f=70&t=829325](http://www.phpbb.com/community/viewtopic.php?f=70&amp;t=829325)

ОТКЛЮЧЕН

### <a id="Primy_Notify"></a>Primy Notify

Добавление текста сообщения и ЛС к электронному письму-оповещению

- <https://www.phpbb.com/community/viewtopic.php?t=1095015>
- <https://www.phpbb.com/customise/db/mod/prime_notify/>

## <a id="Регистрация"></a>Регистрация

### <a id="Подписка_на_новости_при_регистрации"></a>Подписка на новости при регистрации

Модификации страницы регистрации и подписка на новости GIS-Lab

- \\forum\\styles\\gislab\\template\\ucp_register.html
- \\forum\\includes\\ucp\\ucp_register.php

### <a id="Anti-bot_question"></a>Anti-bot question

- [http://www.phpbb.com/community/viewtopic.php?f=69&t=645075](http://www.phpbb.com/community/viewtopic.php?f=69&amp;t=645075)
- [http://gis-lab.info/forum/mods/anti-bot-question.xml](https://gis-lab.info/forum/mods/anti-bot-question.xml)

## <a id="Дополнительный_BBCODE"></a>Дополнительный BBCODE

### <a id=".5BBETA.5D_URL_.2B_IMG_Prompt_while_posting_.28friendly_bbcode.29"></a><a id="[BETA]_URL_+_IMG_Prompt_while_posting_(friendly_bbcode)"></a>\[BETA\] URL + IMG Prompt while posting (friendly bbcode)

[http://www.phpbb.com/community/viewtopic.php?f=70&t=723495&start=0&st=0&sk=t&sd=a](http://www.phpbb.com/community/viewtopic.php?f=70&amp;t=723495&amp;start=0&amp;st=0&amp;sk=t&amp;sd=a) editor.js - всплывающее окно для ввода ссылок на ресурсы и изображения

### <a id="Подсветка_синтаксисов_GeShi"></a>Подсветка синтаксисов GeShi

<http://www.phpbb.com/customise/db/mod/syntax_highlighter>

Убраны строка про формат и строка со скоростью парсинга, увеличен размер блока по высоте

BBCODE-SYNTAX

```
[syntax={SYNTAX}]{SIMPLETEXT}[/syntax]
```

Расширенная подсветка кода, укажите язык программирования

### <a id="BBCODE-SPOILER"></a>BBCODE-SPOILER

Сворачивающийся блок

```
[spoiler={TEXT1}]{TEXT2}[/spoiler]
<div style="padding: 3px; background-color: #FFFFFF; border: 1px solid #d8d8d8; font-size: 1em;"><div style="text-transform: uppercase; border-bottom: 1px solid #CCCCCC; margin-bottom: 3px; font-size: 0.8em; font-weight: bold; display: block;"><span onClick="if (this.parentNode.parentNode.getElementsByTagName('div')[1].getElementsByTagName('div')[0].style.display != '') {  this.parentNode.parentNode.getElementsByTagName('div')[1].getElementsByTagName('div')[0].style.display = ''; this.innerHTML = '<a href=\'#\' onClick=\'return false;\'>{TEXT1}</a>'; } else { this.parentNode.parentNode.getElementsByTagName('div')[1].getElementsByTagName('div')[0].style.display = 'none'; this.innerHTML = '<a href=\'#\' onClick=\'return false;\'>{TEXT1}</a>'; }" /><a href="#" onClick="return false;">{TEXT1}</a></span></div><div class="quotecontent"><div style="display: none;">{TEXT2}</div></div></div>
```

## <a id="Карма"></a>Карма

### <a id="Скрипты_для_обновления_количества_статей_пользователя"></a>Скрипты для обновления количества статей пользователя

### <a id="Скрипты_для_обновления_количества_проектов_пользователя"></a>Скрипты для обновления количества проектов пользователя

### <a id="Reputation_System"></a>Reputation System

Система репутации от Pico88

[https://www.phpbb.com/community/viewtopic.php?f=70&t=2147118](https://www.phpbb.com/community/viewtopic.php?f=70&amp;t=2147118)

Настройки репутации на форуме.

## <a id="Изменения_в_блок_об_участнике"></a>Изменения в блок об участнике

Добавлена ссылка на карту пользователей.

Файл: /forum/styles/gislabnew/template

После: `IF postrow.POSTER_JOINED`

```
<!-- IF postrow.POSTER_FROM --><dd><strong>{L_LOCATION}:</strong> {postrow.POSTER_FROM} (<a href="http://gis-lab.info/qa/users.html">на карте</a>)</dd><!-- ENDIF -->
```

## <a id="Карты"></a>Карты

### <a id="Mapbbcode"></a>Mapbbcode

Интеграция карт с поддержкой пользовательских объектов прямо в посты.

- Обсуждение модуля - <https://www.phpbb.com/community/viewtopic.php?t=2205161>
- Исходный код - <https://github.com/MapBBCode/mapbb-phpbb3>
- Пост на гислабе с примером - [http://gis-lab.info/forum/viewtopic.php?f=6&t=15270](https://gis-lab.info/forum/viewtopic.php?f=6&t=15270)

Требует адаптации нескольких файлов стиля. Поможет ctrl+f + "mapbb" или "map".
