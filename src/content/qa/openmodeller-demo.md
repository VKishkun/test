---
title: 'Пример использования openModeller Desktop для новых условий'
ann: 'Моделирование экологических ниш в openModeller Desktop.'
created: 2012-03-21
authors:
  - name: 'Александр Бруй'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=5325'
forumThread: 10121
---

В статье [«Начало работы с openModeller»](/qa/openmodeller-intro/) было показано как использовать openModeller Desktop для выявления областей, уязвимых к появлению инвазивных видов. Еще одна задача, которую можно решать при помощи openModeller — моделирование распространения видов в зависимости от изменения климата.

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Данные и ПО](#Данные_и_ПО)
- [2 Подготовка](#Подготовка)
- [3 Поиск мест потенциального обитания вида](#Поиск_мест_потенциального_обитания_вида)
- [4 Применение модели к нескольким наборам слоёв](#Применение_модели_к_нескольким_наборам_слоёв)
- [5 Ссылки по теме](#Ссылки_по_теме)

### <a id="Данные_и_ПО"></a>Данные и ПО

Чтобы повторить описанные в статье примеры необходимо:

1. [загрузить](http://sourceforge.net/projects/openmodeller/files/openModeller%20Desktop/1.1.0/openModellerDesktopSetup1.1.0.exe/download) и установить openModeller Desktop
2. [загрузить](/data/samples/om-demo.7z) архив с данными и распаковать его в какой-нибудь каталог.

После распаковки архив с данными мы получим:

- набор из 4х слоёв, описывающих текущий климат (папка CRU_CL1-present)
- набор из 4х слоёв, описывающих один из вариантов будущего климата (папка CRU_CL1-2050A2c)
- текстовый файл с описанием точек встречи нескольких видов на территории Австралии (Drosera_localities.txt)

### <a id="Подготовка"></a>Подготовка

openModeller Desktop работает не с отдельными слоями, а с так называемыми «наборами слоёв» (layersets). Каждый набор может состоять из произвольного числа растровых слоёв, которые представляют некие экологические, климатические и/или какие-то другие величины. Поэтому, прежде чем приступать непосредственно к моделированию, создадим необходимые наборы слоёв. Для этого

- запустим openModeller Desktop
- откроем менеджер наборов данных, нажав на кнопку `LayerSets`
- т.к. наборов еще нет, нам сразу предлагают создать новый. Зададим название набора «Present day climate»
- нажмем кнопку с зеленым знаком `+`

[![Openmodeller-demo-01.png](/images/wiki/openmodeller-demo/Openmodeller-demo-01.png)](/images/wiki/openmodeller-demo/Openmodeller-demo-01.png)

- укажем путь к папке CRU_CL1-present
- выберем все слои из этой папки

[![Openmodeller-demo-02.png](/images/wiki/openmodeller-demo/Openmodeller-demo-02.png)](/images/wiki/openmodeller-demo/Openmodeller-demo-02.png)

- нажмем `Apply`, новый набор должен появиться в списке `Available layersets`

[![Openmodeller-demo-03.png](/images/wiki/openmodeller-demo/Openmodeller-demo-03.png)](/images/wiki/openmodeller-demo/Openmodeller-demo-03.png)

Под списком `Available layersets` расположены кнопки управления наборами слоёв. Нам необходимо создать еще один набор, поэтому жмем на кнопку `New LayerSet` (первая слева) и, действуя по описанному выше алгоритму, создадим набор «Future climate» используя слои из папки CRU_CL1-2050A2c.

На этом подготовка закончена.

### <a id="Поиск_мест_потенциального_обитания_вида"></a>Поиск мест потенциального обитания вида

Имея данные о местах встречи вида на каком-то одном контитенте можно смоделировать распределение это вида по всему миру. Делается это так:

- запускаем openModeller Desktop
- откроем редактор экспериментов, нажав `New Experiment`
- зададим название эксперимента

[![Openmodeller-demo-04.png](/images/wiki/openmodeller-demo/Openmodeller-demo-04.png)](/images/wiki/openmodeller-demo/Openmodeller-demo-04.png)

- группе `Occurrence data` нажимаем зеленый `+` и открываем файл `Drosera_localities.txt`. В этом файле находятся данные о точках встречи нескольких видов на территории Австралии
- после загрузки файла снимаем галки во всех видов кроме Drosera_stolonifera

[![Openmodeller-demo-05.png](/images/wiki/openmodeller-demo/Openmodeller-demo-05.png)](/images/wiki/openmodeller-demo/Openmodeller-demo-05.png)

- в списке алгоритмов выбираем `Climate Space Model`
- в группе `Model Settings` (набор используемый для обучения) выбираем набор «Present day climate»
- в группе `Projection Settings` (набор, используемый для предсказания) выбираем набор «Present day climate»
- поле `Template` оставляем без изменений
- поле `Output format` меняем на `Arc/Info ASCII (floating point)`
- при необходимости указываем другой каталог для сохранения результатов в поле `Data directory`
- запускаем моделированием нажатием на `OK`

Через пару минут (в зависимости от производительность оборудования) модель будет построена и применена к набору «Present day climate»

[![Openmodeller-demo-06.png](/images/wiki/openmodeller-demo/Openmodeller-demo-06.png)](/images/wiki/openmodeller-demo/Openmodeller-demo-06.png)

### <a id="Применение_модели_к_нескольким_наборам_слоёв"></a>Применение модели к нескольким наборам слоёв

Чтобы получить предполагаемое распределение вида в будущем необходимо кроме точек встречи иметь два набора слоёв: описание текущих и предполагаемых условий. Модель строится с использованием текущих условий, а применяться будет к набору, описывающему предполагаемые условия:

- запускаем openModeller Desktop
- откроем редактор экспериментов, нажав `New Experiment`
- зададим название эксперимента
- группе `Occurrence data` нажимаем зеленый `+` и открываем файл `Drosera_localities.txt`. В этом файле находятся данные о точках встречи нескольких видов на территории Австралии
- после загрузки файла снимаем галки во всех видов кроме Drosera_stolonifera
- в списке алгоритмов выбираем `Climate Space Model`
- в группе `Model Settings` (набор используемый для обучения) выбираем набор «Present day climate»
- в группе `Projection Settings` (набор, используемый для предсказания) выбираем оба набора «Future climate» и «Present day climate».
- поле `Template` оставляем без изменений
- поле `Output format` меняем на `Arc/Info ASCII (floating point)`
- при необходимости указываем другой каталог для сохранения результатов в поле `Data directory`
- запускаем моделированием нажатием на `OK`

Дождавшись окончания процесса мы получим два растра, показывающих распределения вида в текущих (слева) и предполагаемых (справа) условиях.

<div class="thumb tright"><div class="thumbinner" style="width:402px;"><a href="/images/wiki/openmodeller-demo/Openmodeller-demo-06.png" class="image"><img alt="Openmodeller-demo-06.png" src="/images/wiki/openmodeller-demo/Openmodeller-demo-06.png" decoding="async" width="400" height="163" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/openmodeller-demo/Openmodeller-demo-06.png" class="internal" title="Увеличить"></a></div></div></div></div> <div class="thumb tright"><div class="thumbinner" style="width:402px;"><a href="/images/wiki/openmodeller-demo/Openmodeller-demo-07.png" class="image"><img alt="Openmodeller-demo-07.png" src="/images/wiki/openmodeller-demo/Openmodeller-demo-07.png" decoding="async" width="400" height="163" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/openmodeller-demo/Openmodeller-demo-07.png" class="internal" title="Увеличить"></a></div></div></div></div>

**Примечание**: выбирать оба набора данных в группе `Projection Settings` не обязательно, т.к. распределение вида в текущих условиях мы получили после выполнения предыдущего примера. Поэтому, можно было бы указать только набор «Future climate» и получить только один растр — показывающий распределение вида в предполагаемых условиях. Точно так же можно опустить первый пример и выполнить только второй, т.к. он дает как текущую картину, так и предполагаемую.

### <a id="Ссылки_по_теме"></a>Ссылки по теме

1. [openModeller Home](http://openmodeller.sourceforge.net/)
2. [Начало работы с openModeller](/qa/openmodeller-intro/)
3. [Консольные приложения openModeller](/qa/openmodeller-cmd/)
4. [Описание request-файлов openModeller](/qa/openmodeller-request/)
5. [Глобальная база данных по биоразнообразию — GBIF](/qa/gbif-intro/)
