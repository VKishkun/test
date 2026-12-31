---
title: 'Краткое введение в ГИС. Часть 1: Введение в ГИС'
created: 2013-08-09
authors:
  - name: 'Алексей Еськов'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=15497'
forumThread: 14464
---

<a id="container"></a>

<table style="border-spacing:0;">
<tbody><tr>
<td style="background-color:#D3D3D3;border-top:0.5pt solid #000000;border-bottom:none;border-left:0.5pt solid #000000;border-right:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;"><b>ГИС для преподавателей</b>
</td>
<td colspan="2" style="background-color:#D3D3D3;border-top:0.5pt solid #000000;border-bottom:none;border-left:0.5pt solid #000000;border-right:0.5pt solid #000000;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;"><b>Часть 1: Введение в ГИС</b>
</td></tr>
<tr>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;"><center><a href="/images/wiki/_shared/AGentleIntroductionToGIS_RU_html_m54b43492.png" class="image"><img alt="AGentleIntroductionToGIS RU html m54b43492.png" src="/images/wiki/_shared/AGentleIntroductionToGIS_RU_html_m54b43492.png" decoding="async" width="156" height="184"></a></center>
</td>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">Цель: Понимание, что такое ГИС и для чего они используются.
<p><br>
Ключевые слова: ГИС, Компьютер, Карты, Данные, Информационные системы, Пространство, Анализ
</p>
</td></tr></tbody></table>

**Обзор:**

Подобно тому, как мы пользуемся текстовым редактором для работы с наборами слов и подготовки документов, мы можем использовать **ГИС-приложение** для работы с наборами **пространственной информации** на компьютере. ГИС расшифровывается как «**Географическая Информационная Система**». Любая ГИС состоит из следующих взаимосвязанных компонентов:

- **Цифровые данные** – географическая информация, которую Вы просматриваете и анализируете, используя аппаратное и программное обеспечение.
- **Аппаратное обеспечение** – компьютеры, используемые для хранения, отображения и обработки данных.
- **Программное обеспечение** – компьютерные программы, исполняемые на аппаратном обеспечении и позволяющие работать с цифровыми данными. Программное обеспечение, являющееся частью геоинформационной системы, называется ГИС-приложением.

С ГИС-приложением Вы можете открывать цифровые карты на своем компьютере, создавать новую пространственную информацию и добавлять ее на карту, подготавливать карты для печати, отвечающие Вашим потребностям, и выполнять пространственный анализ.

Ниже приведен простой пример использования ГИС. Представьте, что предприятие здравоохранения отметило место проживания и дату визита для каждого проходящего лечение пациента:

<table style="border-spacing:0;">
<tbody><tr>
<td style="background-color:#000000;border-top:0.5pt solid #000000;border-bottom:0.5pt solid #000000;border-left:0.5pt solid #000000;border-right:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;color:#FFFFFF">Долгота
</td>
<td style="background-color:#000000;border-top:0.5pt solid #000000;border-bottom:0.5pt solid #000000;border-left:0.5pt solid #000000;border-right:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;color:#FFFFFF">Широта
</td>
<td style="background-color:#000000;border-top:0.5pt solid #000000;border-bottom:0.5pt solid #000000;border-left:0.5pt solid #000000;border-right:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;color:#FFFFFF">Болезнь
</td>
<td style="background-color:#000000;border:0.5pt solid #000000;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;color:#FFFFFF">Дата
</td></tr>
<tr>
<td style="border-top:0.5pt solid #000000;border-bottom:0.5pt solid #000000;border-left:0.5pt solid #000000;border-right:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">26.870436
</td>
<td style="border-top:0.5pt solid #000000;border-bottom:0.5pt solid #000000;border-left:0.5pt solid #000000;border-right:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">-31.909519
</td>
<td style="border-top:0.5pt solid #000000;border-bottom:0.5pt solid #000000;border-left:0.5pt solid #000000;border-right:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">Грипп
</td>
<td style="border:0.5pt solid #000000;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">13/12/2008
</td></tr>
<tr>
<td style="border-top:0.5pt solid #000000;border-bottom:0.5pt solid #000000;border-left:0.5pt solid #000000;border-right:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">26.868682
</td>
<td style="border-top:0.5pt solid #000000;border-bottom:0.5pt solid #000000;border-left:0.5pt solid #000000;border-right:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">-31.909259
</td>
<td style="border-top:0.5pt solid #000000;border-bottom:0.5pt solid #000000;border-left:0.5pt solid #000000;border-right:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">Грипп
</td>
<td style="border:0.5pt solid #000000;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">24/12/2008
</td></tr>
<tr>
<td style="border-top:0.5pt solid #000000;border-bottom:0.5pt solid #000000;border-left:0.5pt solid #000000;border-right:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">26.867707
</td>
<td style="border-top:0.5pt solid #000000;border-bottom:0.5pt solid #000000;border-left:0.5pt solid #000000;border-right:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">-31.910494
</td>
<td style="border-top:0.5pt solid #000000;border-bottom:0.5pt solid #000000;border-left:0.5pt solid #000000;border-right:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">Грипп
</td>
<td style="border:0.5pt solid #000000;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">22/01/2009
</td></tr>
<tr>
<td style="border-top:0.5pt solid #000000;border-bottom:0.5pt solid #000000;border-left:0.5pt solid #000000;border-right:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">26.854908
</td>
<td style="border-top:0.5pt solid #000000;border-bottom:0.5pt solid #000000;border-left:0.5pt solid #000000;border-right:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">-31.920759
</td>
<td style="border-top:0.5pt solid #000000;border-bottom:0.5pt solid #000000;border-left:0.5pt solid #000000;border-right:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">Корь
</td>
<td style="border:0.5pt solid #000000;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">11/01/2009
</td></tr>
<tr>
<td style="border-top:0.5pt solid #000000;border-bottom:0.5pt solid #000000;border-left:0.5pt solid #000000;border-right:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">26.855817
</td>
<td style="border-top:0.5pt solid #000000;border-bottom:0.5pt solid #000000;border-left:0.5pt solid #000000;border-right:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">-31.921929
</td>
<td style="border-top:0.5pt solid #000000;border-bottom:0.5pt solid #000000;border-left:0.5pt solid #000000;border-right:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">Корь
</td>
<td style="border:0.5pt solid #000000;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">26/01/2009
</td></tr>
<tr>
<td style="border-top:0.5pt solid #000000;border-bottom:0.5pt solid #000000;border-left:0.5pt solid #000000;border-right:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">26.852764
</td>
<td style="border-top:0.5pt solid #000000;border-bottom:0.5pt solid #000000;border-left:0.5pt solid #000000;border-right:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">-31.921929
</td>
<td style="border-top:0.5pt solid #000000;border-bottom:0.5pt solid #000000;border-left:0.5pt solid #000000;border-right:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">Корь
</td>
<td style="border:0.5pt solid #000000;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">10/02/2009
</td></tr>
<tr>
<td style="border-top:0.5pt solid #000000;border-bottom:0.5pt solid #000000;border-left:0.5pt solid #000000;border-right:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">26.854778
</td>
<td style="border-top:0.5pt solid #000000;border-bottom:0.5pt solid #000000;border-left:0.5pt solid #000000;border-right:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">-31.925112
</td>
<td style="border-top:0.5pt solid #000000;border-bottom:0.5pt solid #000000;border-left:0.5pt solid #000000;border-right:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">Корь
</td>
<td style="border:0.5pt solid #000000;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">22/02/2009
</td></tr>
<tr>
<td style="border-top:0.5pt solid #000000;border-bottom:0.5pt solid #000000;border-left:0.5pt solid #000000;border-right:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">26.869072
</td>
<td style="border-top:0.5pt solid #000000;border-bottom:0.5pt solid #000000;border-left:0.5pt solid #000000;border-right:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">-31.911988
</td>
<td style="border-top:0.5pt solid #000000;border-bottom:0.5pt solid #000000;border-left:0.5pt solid #000000;border-right:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">Грипп
</td>
<td style="border:0.5pt solid #000000;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">02/02/2009
</td></tr>
<tr>
<td style="border-top:0.5pt solid #000000;border-bottom:0.5pt solid #000000;border-left:0.5pt solid #000000;border-right:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">26.863354
</td>
<td style="border-top:0.5pt solid #000000;border-bottom:0.5pt solid #000000;border-left:0.5pt solid #000000;border-right:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">-31.916406
</td>
<td style="border-top:0.5pt solid #000000;border-bottom:0.5pt solid #000000;border-left:0.5pt solid #000000;border-right:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">Ветряная оспа
</td>
<td style="border:0.5pt solid #000000;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">26/02/2009
</td></tr></tbody></table>

Из таблицы видно, что случаи кори приходятся на январь и февраль. Местоположение дома каждого пациента отмечено в таблице в виде широты и долготы. Используя эти данные в ГИС-приложении, мы можем быстро узнать больше деталей о закономерностях распространения болезни:

[![AGentleIntroductionToGIS RU html m1376cfc2.png](/images/wiki/gentle-intro-gis-1/AGentleIntroductionToGIS_RU_html_m1376cfc2.png)](/images/wiki/gentle-intro-gis-1/AGentleIntroductionToGIS_RU_html_m1376cfc2.png)

*Рисунок 1: Пример, показывающий записи о пациентах в ГИС-приложении. Легко увидеть, что пациенты, больные корью, живут близко друг от друга.*

**Подробнее о ГИС:**

ГИС – это относительно новая область знаний, берущая свое начало в 1970-х годах. Раньше компьютеризированные системы были доступны только для крупных компаний и университетов, располагающих дорогостоящим оборудованием. Сегодня любой обладатель персонального компьютера или ноутбука может пользоваться ГИС-приложениями. Со временем ГИС-приложения также стали более простыми в использовании – раньше требовалось длительное обучение, а теперь любой человек может приступить к использованию ГИС для повседневных нужд. Как описано выше, ГИС – это больше, чем просто программное обеспечение, они охватывают все аспекты управления и использования цифровых геоданных. В предложенном руководстве мы будем говорить главным образом о ГИС-приложениях.

**Что такое ГИС-приложение (программное обеспечение)?**

Вы можете видеть пример того, как выглядит **ГИС-приложение**, выше на Рисунке 1. ГИС-приложения – это компьютерные программы с графическим пользовательским интерфейсом, управляемым мышью и клавиатурой. Приложение содержит главное меню в верхней части окна («Файл», «Редактирование» и др.), которое при нажатии мышью показывает соответствующие командные панели. Команды предоставляют возможность сообщить ГИС-приложению, что именно Вы хотите сделать. Например, Вы можете использовать меню для отправки команды на добавление нового слоя в список отображения.

[![AGentleIntroductionToGIS RU html m28661bbe.png](/images/wiki/gentle-intro-gis-1/AGentleIntroductionToGIS_RU_html_m28661bbe.png)](/images/wiki/gentle-intro-gis-1/AGentleIntroductionToGIS_RU_html_m28661bbe.png)

*Рисунок 2: Меню приложения, открываемое мышью, показывает набор опций,*

*каждая из которых является выполняемой командой.*

**Панели инструментов** (ряды небольших иконок с командами, которые могут быть запущены кликом мыши) обычно располагаются прямо под главным меню и предоставляют быстрый доступ к наиболее часто используемым функциям.

[![AGentleIntroductionToGIS RU html 46d1710f.png](/images/wiki/gentle-intro-gis-1/AGentleIntroductionToGIS_RU_html_46d1710f.png)](/images/wiki/gentle-intro-gis-1/AGentleIntroductionToGIS_RU_html_46d1710f.png)

<i>Рисунок 3: Панели инструментов обеспечивают быстрый доступ к часто используемым функциям. Наведение указателя на иконку обычно\
вызывает всплывающую подсказку с описанием соответствующей функции.</i>

Часто используемая функция ГИС-приложения – отображение **картографических слоев**. Картографические слои хранятся в виде файлов на диске или внутри базы данных. Обычно каждый картографический слой соответствует конкретным объектам реального мира, например слой дорог показывает дорожную сеть.

Когда Вы открываете слой в ГИС-приложении, он появляется в **области карты**.

Область карты показывает графическое представление Вашего слоя. Когда Вы добавляете более одного слоя на карту, слои накладываются друг на друга. Рисунки 4-7 показывают карту, имеющую несколько добавленных слоев. Важная функция карты – навигация, включающая увеличение, уменьшение и передвигание карты.

| [![AGentleIntroductionToGIS RU html 4e878b82.png](/images/wiki/gentle-intro-gis-1/AGentleIntroductionToGIS_RU_html_4e878b82.png)](/images/wiki/gentle-intro-gis-1/AGentleIntroductionToGIS_RU_html_4e878b82.png)<br>*Рисунок 4: Слой городов, добавленный*<br>*на карту.* | [![AGentleIntroductionToGIS RU html 1fcdd286.png](/images/wiki/gentle-intro-gis-1/AGentleIntroductionToGIS_RU_html_1fcdd286.png)](/images/wiki/gentle-intro-gis-1/AGentleIntroductionToGIS_RU_html_1fcdd286.png)<br>*Рисунок 5: Слой школ, добавленный*<br>*на карту.* |
| --- | --- |
| [![AGentleIntroductionToGIS RU html 187f4909.png](/images/wiki/gentle-intro-gis-1/AGentleIntroductionToGIS_RU_html_187f4909.png)](/images/wiki/gentle-intro-gis-1/AGentleIntroductionToGIS_RU_html_187f4909.png)<br>*Рисунок 6: Слой железных дорог, добавленный на карту.* | [![AGentleIntroductionToGIS RU html 3090cc30.png](/images/wiki/gentle-intro-gis-1/AGentleIntroductionToGIS_RU_html_3090cc30.png)](/images/wiki/gentle-intro-gis-1/AGentleIntroductionToGIS_RU_html_3090cc30.png)<br>*Рисунок 7: Слой рек, добавленный*<br>*на карту.* |

В отличие от бумажных карт, карты, открытые в ГИС-приложениях, могут быть изменены после их создания. Вы можете менять форму и цвет условных обозначений картографических слоев. Например, если мы возьмем карту из Рисунка 7 и изменим ее условные обозначения, это полностью поменяет ее внешний вид, как показано на Рисунке 8. Условные обозначения играют важную роль в том, как мы читаем карты, и они быстро и просто меняются в ГИС-приложении.

[![AGentleIntroductionToGIS RU html m670b9462.png](/images/wiki/gentle-intro-gis-1/AGentleIntroductionToGIS_RU_html_m670b9462.png)](/images/wiki/gentle-intro-gis-1/AGentleIntroductionToGIS_RU_html_m670b9462.png)

*Рисунок 8: В ГИС-приложении легко можно изменять символику –*

*способ отображения данных на карте.*

Другая распространенная функция ГИС-приложений – это **легенда карты**. Легенда карты содержит список картографических слоев, загруженных в ГИС-приложение. В отличие от легенды бумажной карты, легенда в ГИС-приложении предоставляет возможность менять порядок слоев, скрывать их и создавать группы слоев. Перетаскивания слои мышью, можно изменить порядок их прорисовки на электронной карте. На Рисунках 9 и 10 легенда карты показана в левой части окна ГИС-приложения. После изменения порядка слоев реки отображаются поверх дорог, а не наоборот.

<table style="border-spacing:0;">
<tbody><tr>
<td colspan="3" style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;"><a href="/images/wiki/gentle-intro-gis-1/AGentleIntroductionToGIS_RU_html_m1e3fb78b.png" class="image"><img alt="AGentleIntroductionToGIS RU html m1e3fb78b.png" src="/images/wiki/gentle-intro-gis-1/AGentleIntroductionToGIS_RU_html_m1e3fb78b.png" decoding="async" width="903" height="344"></a>
</td></tr>
<tr>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;"><i>Рисунок 9: Перед изменением порядка слоев реки перекрываются<br>дорогами.</i>
</td>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">
</td>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:1.191cm;padding-right:0.191cm;"><i>Рисунок 10: После изменения порядка слоев реки отображаются поверх<br>дорог.</i>
</td></tr></tbody></table>

**Установка ГИС-приложения на Ваш компьютер:**

Существует множество ГИС-приложений. Некоторые включают продвинутые узко специализированные инструменты и стоят десятки тысяч долларов за каждую лицензию. В то же время, существует ряд бесплатных ГИС-приложений. Выбор приложения зависит от того, какими финансами Вы располагаете, и от Ваших личных предпочтений. В контексте данного руководства используется приложение Quantum GIS, также известное как QGIS. Программа Quantum GIS абсолютно бесплатна, Вы можете копировать ее и предоставлять стольким людям, скольким пожелаете. Если Вы получили это руководство в печатной форме, к нему должна прилагаться копия QGIS. В ином случае, Вы можете посетить Интернет-страницу [http://qgis.org](http://qgis.org/) и загрузить бесплатную копию.

**Геоданные:**

Теперь мы знаем, что такое ГИС и ГИС-приложения, поговорим о **геоданных**. Данные – это определенная **информация**. Информация, которую мы используем в ГИС, обычно имеет географическую (пространственную) привязку. Вспомните вышеупомянутый пример данных предприятия здравоохранения. Для хранения записей о пациентах создана таблица следующего вида:

<table style="border-spacing:0;">
<tbody><tr>
<td style="background-color:#000000;border-top:0.5pt solid #000000;border-bottom:0.5pt solid #000000;border-left:0.5pt solid #000000;border-right:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;color:#FFFFFF">Долгота
</td>
<td style="background-color:#000000;border-top:0.5pt solid #000000;border-bottom:0.5pt solid #000000;border-left:0.5pt solid #000000;border-right:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;color:#FFFFFF">Широта
</td>
<td style="background-color:#000000;border-top:0.5pt solid #000000;border-bottom:0.5pt solid #000000;border-left:0.5pt solid #000000;border-right:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;color:#FFFFFF">Болезнь
</td>
<td style="background-color:#000000;border:0.5pt solid #000000;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;color:#FFFFFF">Дата
</td></tr>
<tr>
<td style="border-top:0.5pt solid #000000;border-bottom:0.5pt solid #000000;border-left:0.5pt solid #000000;border-right:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">26.870436
</td>
<td style="border-top:0.5pt solid #000000;border-bottom:0.5pt solid #000000;border-left:0.5pt solid #000000;border-right:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">-31.909519
</td>
<td style="border-top:0.5pt solid #000000;border-bottom:0.5pt solid #000000;border-left:0.5pt solid #000000;border-right:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">Грипп
</td>
<td style="border:0.5pt solid #000000;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">13/12/2008
</td></tr></tbody></table>

Колонки долготы и широты содержат **географические (пространственные) данные**. Название болезни и дата являются **непространственными данными**. Распространенная функция ГИС – установление связи между первыми и вторыми. В сущности, ГИС-приложение может хранить множество сведений о каждом местоположении, в отличие от бумажной карты, возможности которой ограничены. Например, в рассматриваемую таблицу можно без труда вносить также пол и возраст пациентов. Добавив слой местоположений пациентов в ГИС-приложение, Вы можете задать его отображение так, что оно будет основано на возрасте или типе болезни, или на другом свойстве пациента по Вашему желанию, в то время как бумажная карта будет показывать только одно свойство. Таким образом, с ГИС-приложением мы можем изменить внешний вид своей карты, основываясь на непространственной информации, сопутствующей конкретным местоположениям.

ГИС-системы работают с многочисленными типами данных. **Векторные данные** хранятся в памяти компьютера в виде последовательностей координатных пар (X,Y). Векторные данные используются для представления точек, линий и областей (полигонов). На рисунке 11 показаны различные типы векторных данных, открытые в ГИС-приложении. Векторные данные будут более подробно рассмотрены в последующем содержании данного руководства.

[![AGentleIntroductionToGIS RU html m6678d906.png](/images/wiki/gentle-intro-gis-1/AGentleIntroductionToGIS_RU_html_m6678d906.png)](/images/wiki/gentle-intro-gis-1/AGentleIntroductionToGIS_RU_html_m6678d906.png)

*Рисунок 11: Векторные данные используются для представления*

*точек (города), линий (реки) и полигонов (границы районов).*

**Растровые данные** хранятся в виде сетки значений. Многочисленные спутники пролетают по околоземным орбитам, и создаваемые ими фотографии являются растровыми изображениями, которые можно просматривать в ГИС-приложении. Одно из основных видимых отличий растровых данных от векторных состоит в том, что когда Вы приближаете растровое изображение слишком близко, оно состоит из квадратов (см. Рисунки 12 и 13). Каждый из этих квадратов – отдельная клетка в сетке данных, составляющей растровое изображение. Растровые данные будут более подробно рассмотрены в последующем содержании данного руководства.

<table style="border-spacing:0;">
<tbody><tr>
<td colspan="3" style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;"><a href="/images/wiki/gentle-intro-gis-1/AGentleIntroductionToGIS_RU_html_m667e9a01.png" class="image"><img alt="AGentleIntroductionToGIS RU html m667e9a01.png" src="/images/wiki/gentle-intro-gis-1/AGentleIntroductionToGIS_RU_html_m667e9a01.png" decoding="async" width="817" height="306"></a>
</td></tr>
<tr>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;"><i>Рисунок 12: Спутниковый снимок – типичный пример<br>растровых данных. На этом снимке изображены горы.</i>
</td>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:0.191cm;padding-right:0.191cm;">
</td>
<td style="border:none;padding-top:0cm;padding-bottom:0cm;padding-left:1.591cm;padding-right:0.191cm;"><i>Рисунок 13: Те же самые данные, но на этот раз в большем<br>приближении. Видна сеточная структура изображения.</i>
</td></tr></tbody></table>

**Что мы узнали?**

Закрепим изученный материал:

- **ГИС** – это система из аппаратного и программного обеспечения и геоданных.
- **ГИС-приложение** позволяет Вам просматривать геоданные и является важной частью ГИС.
- ГИС-приложение обычно включает **главное меню**, **панели инструментов**, **область карты** и **легенду**.
- Географические данные, используемые в ГИС-приложении, бывают **растровые** и **векторные**.
- **Географические данные** могут быть объединены с **непространственными данными**.

**Попробуйте сами!**

Ниже приведено несколько примеров практических заданий для Ваших учеников:

- Опишите понятие ГИС своим ученикам, как сделано в данном руководстве. Попросите их назвать 3 причины, по которым использование ГИС более удобно по сравнению с бумажными картами. Ниже приведены примеры ответов:
  - ГИС-приложение позволяет создавать множество различных карт на основе одних и тех же данных;
  - ГИС – это отличный инструмент визуализации, который позволяет посмотреть на Вашу карту в разных масштабах;
  - Бумажные карты требуют длительной работы по созданию, и даже их просмотр занимает много времени. ГИС может хранить очень большие объемы данных и делает процесс поиска нужных местоположений простым и быстрым.

- Подумайте, как используются растровые данных из спутников. Например:
  - Во время природных катастроф растровые данные могут отображать пострадавшие территории. Например, свежий спутниковый снимок, сделанный во время наводнения, помогает найти людей, чьи дома ушли под воду.
  - Иногда люди причиняют вред окружающей среде, например складируют опасные химикаты, убивающие растения и животных. Используя данные со спутников, мы можем отслеживать подобные проблемы.
  - Службы городского планирования используют растровые данные со спутников, чтобы обнаружить новые постройки, и помочь в планировании инфраструктуры.

**Если у Вас нет компьютера:**

Многие темы, затрагиваемые в данном руководстве, можно наглядно показать с помощью проекционного аппарата и прозрачной пленки, т.к. они изображают похожее наложение слоев с информацией. Тем не менее, правильное понимание ГИС всегда достигается лучше с использованием компьютера.

**Дополнительные материалы:**

**Книга**: Desktop GIS: Mapping the Planet with Open Source Tools. Gary Sherman. ISBN: 9781934356067

**Веб-сайт**: <http://www.gisdevelopment.net/tutorials/tuman006.htm>

Руководство Пользователя QGIS также содержит более полную информацию о работе с QGIS.

**Что дальше?**

В следующих разделах мы более подробно покажем, как пользоваться ГИС-приложением. Все руководство основано на приложении QGIS. Давайте рассмотрим  [**векторные данные**](/qa/gentle-intro-gis-2/ "Плавное введение в ГИС. Часть 2: Векторные данные").
