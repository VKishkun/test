---
title: 'Производительность аппаратного обеспечения в операциях с пространственными данными'
ann: 'Открытое исследование пытающееся ответить на вопрос какие компоненты аппаратного обеспечения больше всего влияют на производительность в операциях с пространственными данными.'
created: 2003-10-06
authors:
  - name: 'Игорь Поспелов (taimyr)'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=3'
  - name: 'Максим Дубинин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2'
forumThread: 1958
crumbs:
  - title: 'Проекты'
    href: '/projects/'
---

Приглашаем принять участие в исследовании производительности различных конфигураций аппаратного обеспечения с целью понять какие из компонент имеют наиболее сильное влияние на производительность и следовательно во что стоит вкладывать финансы. Планируется начать заполнение таблиц данными по результатам тестов приведенных ниже, а после набора необходимой базы - проанализировать результаты и попытаться сделать определенные выводы. Одновременно, информация представленная в таблице может дать пищу к размышлению и без дополнительного анализа, Вы можете просто сравнить результаты со своими.

Иногда, серия тестов проводится на одном и том же оборудовании, при меняющемся программном обеспечении (например при установки обновлений), следствие этого - появление "дублирующихся" описаний аппаратного обеспечения. Чтобы отразить это в тестах, помимо конфигурации оборудования в таблице отражается ссылка на другие тесты произведенные на этом же оборудовании. Например, Athlon 64x2 6000+ 3.1 ггц, 4x1 гб DDR2 PC6400 800 мгц, Server 2003 Enterprise (=B1) означает, что тот же компьютер использовался для теста B, номер 1.

В описание аппаратного обеспечения должно входить:

- Процессор
- Оперативная память
- Жесткий диск
- Версия операционной системы
- Версия ПО включая build (для ArcGIS: Help\\About Arcmap)

Из памяти должны быть выгружено все программное обеспечение кроме работающего ПО, включая основные резидентные программы (антивирусы и т.д.). Никаких операций в процессе работы производиться не должно. Результат должен подтверждаться копией экрана (print screen) соответственно окон лога ERDAS Imagine (Session Log), менеджера задач ArcGIS или файла генерируемого скриптом буферизации (см. примечание к тесту B).

Мы не ограничиваемся программными продуктами одного производителя, если вы знаете пакет производящий ту же операцию, что описана в тесте, присылайте нам свои результаты, это сделает возможным сравнить не только аппаратное, но и программное обеспечение.

## Тест A. Перепроектирование с распаковкой из MrSID

**Архив теста.** Исходный набор данных для скачивания недоступен. Описание и результаты теста сохранены.

**Данные**: мозаика Landsat TM 16974х19734 пикселей, источник: Global Land Cover Facility.\
**Операция**: DataPrep\\Reproject Images, исходная ситема координат UTM Zone 38/WGS 1984 (задана самим файлом), конечная система координат Geographic\\WGS 84, выходной формат: IMG, размер пиксела: 0.000259х0.000259, единицы: Degrees, режим rigorous transformation - включен, переключатель Ignore zeroes in stats - выключен, интерполяция - nearest neighbor ([подробнее](/qa/reproject/)).

Измерение времени производится по логу Erdas Imagine (Session\\Session log...), точность в секундах. Конечным результатом операции должен являться файл размером **2.5 Gb**.

| \# | Конфигурация аппартного обеспечения | ПО | Время выполнения операции, сек |
| --- | --- | --- | --- |
| 1<a id="3"></a><a name="a1"></a> | Intel Pentium 4 Duo 1.86 гГц, 2 Гб DDR, Windows XP Pro, SP2, swap 10 Гб<br> | ERDAS 8.5 | [82 мин 39 сек](/images/benchmark/19.12.2007-0001.jpg) |
| 2<a id="3"></a><a name="a2"></a> | Intel Pentium 4, 2.4 гГц, 512 Mb DDR, Windows 2000 Pro SP4, swap 1 гб <br> | ERDAS 8.5 | [99 мин 38 сек](/images/benchmark/19.12.2007-0001.jpg) |
| 3<a id="3"></a><a name="a3"></a> | AMD Opteron 248, 2.2 гГц, 2 гб, swap-файл: 2 гб<br> | ERDAS 8.7 | 52 мин 24 сек |
| 4<a id="a4"></a> | AMD Opteron 248, 2.2 гГц, 2 гб, swap-файл: 2 гб<br> | ERDAS 9.0 | 65 мин 25 сек |
| 5<a id="a5"></a> | Intel Pentium D 3.2 гГц, 2 гб DDR, Windows XP Pro, swap-файл: 2 гб<br> | ERDAS 8.7 | 51 мин 01 сек |
| 6<a id="a6"></a> | Intel Pentium D 3.0 гГц, 2 гб DDR, Windows XP Pro, swap-файл: 2 гб<br> | ERDAS 9.0 | 61 мин 36 сек |
| 7<a id="a7"></a> | Intel Pentium D 3.0 гГц, 3.5 гб DDR, Windows XP Pro, swap-файл: 2 гб<br> | ERDAS 9.0 | 64 мин 22 сек |
| 8<a id="a8"></a> | Intel Xeon 3.6 гГц, 8 гб DDR, Windows Server 2003 (=[B03](#b3)) <br> | ERDAS 9.0 | [53 мин 02 сек](/images/benchmark/21.12.2007-0008.gif) |
| 9<a id="a9"></a> | Intel Pentium 4 CPU 3.2 гГц, 2 гб DDR, Windows XP Pro, swap-файл: 2 гб | ERDAS 9.1 | 60 мин 37 сек |
| 10<a id="a10"></a> | Intel Pentium D 3.2 гГц, 3 гб DDR, Windows XP Pro, SP2 (=[A15](#a15),[B5](#b5),[17](#b17))<br> | ERDAS 9.0 | 58 мин 25 сек |
| 11<a id="a11"></a> | AMD Athlon 64x2 6000+ 3.1 ггц, 4x1 гб DDR2 PC6400 800 мгц, Server 2003 Enterprise (=[B1](#b1)) <br> | ERDAS 9.1 | [40 мин 58 сек](/images/benchmark/22.10.2007-0011.gif) |
| 12<a id="a12"></a> | AMD Turion 64x2 2.01 гГц, 1 гб RAM, Windows XP Pro SP2 (=[B18](#b18)) <br> | ERDAS 9.1 | [58 мин 54 сек](/images/benchmark/22.10.2007-0012.gif) |
| 13<a id="a13"></a> | Intel Pentium D CPU 2.80 гГц, 1Gb DDR, swap-файл 1.5 гб, Windows XP Pro, SP2<br> | ERDAS 8.4 | [46 мин 53 сек](/images/benchmark/21.12.2007-0013.jpg) |
| 14<a id="a14"></a> | Intel Pentium 4 CPU 3.0 гГц, 1Gb DDR, swap-файл 1.5 гб, Windows XP Pro, SP2 <br> | ERDAS 8.4 | [62 мин 35 сек](/images/benchmark/21.12.2007-0013.jpg) |
| 15<a id="a15"></a> | Intel Pentium D 3.2 гГц, 3 гб DDR, Windows XP Pro, SP2 (=[A10](#a10),[B5](#b5),[17](#b17))<br> | ERDAS 9.0 | [61 мин 58 сек](/images/benchmark/21.12.2007-0015.jpg) |
| 16<a id="a"></a><a name="a16"></a> | AMD Phenom 9600 2.3 ггц (4 ядра), 4x1 гб DDR2 PC6400 800 мгц, Server 2003 Enterprise (=[B20](#b20)) (А11, B1, B19 с замененным процессором)<br> | ERDAS 9.1 | 84 мин 10 сек |
| 17<a id="a2"></a><a name="a12"></a> | AMD Turion 64x2 2.01 гГц, 2 гб RAM, Windows XP Pro SP2 (=A12, B18 с добавленным 1 гБ памяти) <br> | ERDAS 9.1 | 57 мин 33 сек |
| 18<a id="a2"></a><a name="a18"></a> | AMD Athlon 64 3200+, 2Ггц, 1.5Гб, swap-файл 1.5 гб, Windows XP Pro SP2 | ERDAS 9.1 | [52 мин 07 сек](/images/benchmark/24.01.2008-0018.gif) |
| 19<a id="a2"></a><a name="a19"></a> | AMD Athlon 64 3200+, 2Ггц, 3Гб, swap-файл 1.5 гб, Windows XP Pro SP2 | ERDAS 9.1 | [46 мин 08 сек](/images/benchmark/24.01.2008-0019.gif) |
| 20<a id="a2"></a><a name="a20"></a> | AMD Athlon 64 3200+, 2Ггц, 3Гб, swap-файл 4.5 гб, Windows XP Pro SP2 | ERDAS 9.1 | [46 мин 14 сек](/images/benchmark/24.01.2008-0020.gif) |
| 21<a id="a"></a><a name="a21"></a> | AMD Phenom 9950 2.6 ггц (4 ядра) на Socket AM2 и Hypertrading I, 4x1 гб DDR2 PC6400 800 мгц, Server 2003 Enterprise (А16)<br> | ERDAS 9.1 | 74 мин 55 сек |
| 22<a id="a"></a><a name="a22"></a> | AMD Phenom 9950 2.6 ггц (4 ядра) на Socket AM2+ и Hypertrading III, 4x1 гб DDR2 PC6400 800 мгц, Server 2003 Enterprise (А21), система оптимизирована под фоновые службы, файл подкачки 2046-4092 мб (default параметры быстродействия)<br> | ERDAS 9.1 | [42 мин 25 сек](/images/benchmark/er22.gif) |
| 23<a id="a"></a><a name="a22"></a> | AMD Phenom 9950 2.6 ггц (4 ядра) на Socket AM2+ и Hypertrading III, 4x1 гб DDR2 PC6400 800 мгц, Server 2003 Enterprise (А21), система оптимизирована под приложения, файл подкачки 6000-10000 мб<br> | ERDAS 9.1 | [41 мин 43 сек](/images/benchmark/er23.gif) |
| 24 | HP Workstation xw8200, Intel Xeon 3.00 ггц, 2 ГБ ОЗУ, Windows XP Pro sp3<br> | ERDAS 9.1 | [57 мин 40 сек](/images/benchmark/er24.gif) |
| 25<a id="a"></a><a name="a22"></a> | AMD Phenom II 940 3.0 ггц (4 ядра) на Socket AM2+ и Hypertrading III, 4x2 гб DDR2 PC8500 1066 мгц, Server 2003 Enterprise (А22), файл подкачки 12000-20000 мб<br> | ERDAS 9.1 | [35 мин 31 сек](/images/benchmark/er25.gif) |
| 26 | AMD Athlon 64x2 6400+ 3.21 ггц, 4x1 гб DDR2 PC6400 800 мгц, Server 2003 x64 Enterprise<br> | ERDAS 9.1 | [32 мин 56 сек](/images/benchmark/er26.jpg) |
| 27 | AMD Turion 64x2 2.01 гГц, 2 гб RAM, Windows Vista Ultimate x64 (=a12)<br> | ERDAS 9.1 | [67 мин 55 сек](/images/benchmark/er27.jpg) |
| 28 | AMD Athlon 64x2 6400+ 3.21 ггц, 4x1 гб DDR2 PC6400 800 мгц, Server 2003 x64 Enterprise (=a26)<br> | ERDAS 9.2 | [24 мин 22 сек](/images/benchmark/er28.jpg) |
| 29 | AMD Phenom II 965 3.4 ггц (4 ядра) на Socket AM3 4x2 гб DDR3 PC12800 1266 мгц, Windows 7 Ultimate x64, файл подкачки - авто <br> | ERDAS 9.1 | [29 мин 06 сек](/images/benchmark/er29.jpg) |
| 30 | AMD Phenom II 965 3.4 ггц (4 ядра) на Socket AM3 4x2 гб DDR3 PC12800 1266 мгц, Windows 7 Ultimate x64, файл подкачки - авто <br> | ERDAS 9.2 | [20 мин 24 сек](/images/benchmark/er30.jpg) |
| 31 | Intel Core 2 Duo T9400 2,53 ГГц 2x2048 МБ DDR3-1066, (ноутбук Fujitsu-Siemens AMILO Xi 3650) Windows 7 Ultimate x64, файл подкачки - авто <br> | ERDAS 9.1 | [39 мин 22 сек](/images/benchmark/er31.jpg) |
| 32 | Intel Core 2 Duo T9400 2,53 ГГц 2x2048 МБ DDR3-1066, (ноутбук Fujitsu-Siemens AMILO Xi 3650) Windows 7 Ultimate x64, файл подкачки - авто <br> | ERDAS 9.2 | [25 мин 52 сек](/images/benchmark/er32.jpg) |
| 33 | Intel Core i7 920 8Gb Ram Windows7 Professional 64bit | ERDAS 10.1 | [9 мин 42 сек](/images/benchmark/er33.jpg) |

## Тест B. Буферизация векторных данных

**Архив теста.** Набор данных, скрипт и отдельные журналы измерений по старым адресам недоступны. Результаты приведены в таблице.

**Данные**: Объекты гидросети России (119405 объектов) из VMap0,\
**Операция**: Буферизация при помощи инструмента Buffer из Arctoolbox (Analysis Tools\\Proximity\\Buffer) на 1 км (все установки по умолчанию, растворение границ отключено). В новый проект загружен только один слой, фрейм данных не спроектирован.

**Примечание.** Время выполнения этого теста сильно меняется от запуска к запуску. Для более точной оценки использовали специальный скрипт. Он выполнял 100 операций буферизации и записывал время каждой операции в текстовый файл. В таблице такие результаты показаны как N min M sec (±K sec), то есть среднее время плюс-минус одно стандартное отклонение.

Сам скрипт как и данные могут находится в любой директории, перед запуском скрипта его необходимо отредактировать, изменив два параметра - указав директорию где находятся данные и полный путь к файлу набора инструментов анализа ArcGIS (\*.tbx):

```
# расположение данных
gp.workspace = "c:/temp/2"
# расположение тулбокса (папка ArcGIS)
gp.AddToolbox("C:/Gis/ArcGIS/ArcToolbox/Toolboxes/Analysis Tools.tbx")
```

Если скрипт не работает и выдается ошибка: **ImportError: No module named arcgisscripting**, значит установлена версия Python меньше 2.4 (например 2.1) и необходимо использовать скрипт **buffer-benchmark-21.py**. Скрипты проверены и работают для ArcGIS 9.0, 9.2.

| \# | Конфигурация аппартного обеспечения | ПО | Время выполнения операции, сек |
| --- | --- | --- | --- |
| 1<a id="b1"></a> | Athlon 64 x2 6000+ 3.1 ггц, 4x1 гб DDR2 PC6400 800 мгц, Server 2003 Enterprise (=[A11](#a11),[B19](#b19))<br> | ArcGIS 9.2<br> (build 1324) | 1 мин 8.9 сек (±1.6) |
| 19<a id="b19"></a> | Athlon 64 x2 6000+ 3.1 ггц, 4x1 гб DDR2 PC6400 800 мгц, Server 2003 Enterprise (=[A11](#a11),[B1](#b1))<br> | ArcGIS 9.2<br> (build 1380) | 1 мин 9.0 сек (±1.5) |
| 2<a id="b2"></a> | Intel Core Duo 1.87 гГц, 2 гб DDR, Windows XP Pro <br> | ArcGIS 9.0<br> (build 580) | 1 мин 48 сек |
| 3<a id="b3"></a> | Intel Xeon 3.6 гГц, 8 гб DDR, Windows Server 2003 (=[A08](#a8)) <br> | ArcGIS 9.1<br> (build 766) | 2 мин 01 сек |
| 4<a id="b4"></a> | Intel Pentium D 3.0 гГц, 2 гб DDR, Windows XP Pro, swap-файл: 2 гб<br> | ArcGIS 9.1<br> (build 722) | 2 мин 07 сек |
| 5<a id="b5"></a> | Intel Pentium D 3.2 гГц, 3 гб DDR, Windows XP Pro (=[B17](#b17),[A10](#b17))<br> | ArcGIS 9.2<br> (build 1350) | 2 мин 13.4 сек (±1.6) |
| 17<a id="b17"></a> | Intel Pentium D 3.2 гГц, 3 гб DDR, Windows XP Pro (=[B5](#b5),[A10](#a10))<br> | ArcGIS 9.2<br> (build 1380) | 2 мин 22.3 сек (±5.3) |
| 6<a id="b6"></a> | Intel Pentium D 3.0 гГц, 3.5 гб DDR, Windows XP Pro, swap-файл: 2 гб<br> | ArcGIS 9.1<br> (build 766) | 4 мин 00 сек |
| 7<a id="b7"></a> | Intel Pentium D 3.2 гГц, 2 гб DDR, Windows XP Pro, swap-файл: 2 гб<br> | ArcGIS 9.0<br> (build 580) | 2 мин 25 сек |
| 8<a id="b8"></a> | Intel Pentium 4 CPU 3.30 гГц, 1 гб DDR, Windows XP Pro, swap-файл: 1.5 гб | ArcGIS 9.2<br> (build 1350) | 2 мин 35 сек |
| 9<a id="b9"></a> | Intel Pentium 4 CPU 3.20 гГц, 2 гб DDR, Windows XP Pro, swap-файл: 2 гб | ArcGIS 9.0<br> (build 535) | 2 мин 39 сек |
| 10<a id="b10"></a> | Intel Pentium 4 CPU 3.80 гГц, 3 гб DDR, Windows XP Pro | ArcGIS 9.2<br> (build 1350) | 2 мин 40 сек |
| 11<a id="b11"></a> | Intel Pentium 4 CPU 3.80 гГц, 3 гб DDR, Windows XP Pro | ArcGIS 9.2<br> (build 1324) | 2 мин 57 сек |
| 12<a id="b12"></a> | Intel Pentium M CPU 1.80 гГц, 0.5 гб DDR, Windows XP Pro | ArcGIS 9.2<br> (build 1350) | 3 мин 27 сек |
| 13<a id="b13"></a> | AMD Sempron 2800+ 1.61 гГц, Windows XP Pro<br> | ArcGIS 9.0<br> (build 535) | 4 мин 25 сек |
| 14<a id="b14"></a> | Intel Pentium 4 CPU 1.80 гГц, 1 гб DDR, Windows XP Pro | ArcGIS 9.1<br> (build 750) | 5 мин 10 сек |
| 15<a id="b15"></a> | Intel Pentium 4 CPU 2.00 гГц, 512 мб DDR, Windows XP Pro, SP 2<br> | ArcGIS 9.0 (build 535) | 4 мин 25.1 сек (±23.5) |
| 18<a id="b18"></a> | AMD Turion 64x2 2.01 гГц, 1 гб RAM, Windows XP Pro SP2 (=[A12](#a12)) <br> | ArcGIS 9.2 (build 1350) | 2 мин 20.7 сек (±3.2) |
| 20<a id="b20"></a> | AMD Phenom 9600 2.3 ггц (4 ядра), 4x1 гб DDR2 PC6400 800 мгц, Server 2003 Enterprise (=[A16](#a16)) (А11, B1, B19 с замененным процессором).<br> | ArcGIS 9.2<br> (build 1380) | [2 мин 45.1 сек <br> (](/projects/benchmark/020.txt)±2.8[)](/projects/benchmark/020.txt) |
| 21<a id="b21"></a> | AMD Athlon 64 3200+, 2Ггц, 3Гб, swap-файл 4.5 гб, Windows XP Pro SP2 (=[A20](#a20),[B21](#b21)) | ArcGIS 9.2 (build 1324) | [2 мин 3.4 сек <br> (±2.1)](/projects/benchmark/021.txt) |
| 22<a id="b22"></a> | AMD Athlon 64 3200+, 2Ггц, 3Гб, swap-файл 4.5 гб, Windows XP Pro SP2 (=[A20](#a20),[B22](#b22)) | ArcGIS 9.2 (build 1420) | [1 мин 55.1 сек (±2.0)](/projects/benchmark/022.txt) |
| 23<a id="b20"></a> | AMD Phenom 9950 2.61 ггц (4 ядра), 4x1 гб DDR2 PC6400 800 мгц, Server 2003 Enterprise (=[A21](#a21)).<br> | ArcGIS 9.2<br> (build 1380) | [2 мин 36.0 сек](/projects/benchmark/020.txt) |
| 34 | Intel Core i7 920 8Gb Ram Windows7 Professional 64bit | ArcGIS 10 | 1 мин 28 сек - 2 мин 13 сек |
