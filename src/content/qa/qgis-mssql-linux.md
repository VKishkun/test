---
title: 'Подключение к MS SQL Server из QGIS запущенного в Linux'
ann: 'Инструкция по настройке unixODBC и QGIS для подключения к MS SQL Server'
created: 2012-08-21
authors:
  - name: 'Евгений Никулин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=7776'
forumThread: 11523
---

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Введение](#Введение)
- [2 Настройка MS SQL Server](#Настройка_MS_SQL_Server)
- [3 Установка необходимых пакетов на клиенте](#Установка_необходимых_пакетов_на_клиенте)
  - [3.1 Установка для Fedora (16+)](<#Установка_для_Fedora_(16+)>)
  - [3.2 Установка для Ubuntu (12.04+) и Debian (squeeze+)](<#Установка_для_Ubuntu_(12.04+)_и_Debian_(squeeze+)>)
- [4 Проверка соединения через FreeTDS](#Проверка_соединения_через_FreeTDS)
- [5 Регистрация FreeTDS драйвера](#Регистрация_FreeTDS_драйвера)
  - [5.1 Проверка драйвера через ODBCConfig](#Проверка_драйвера_через_ODBCConfig)
  - [5.2 Проверка драйвера в конфигурационном файле](#Проверка_драйвера_в_конфигурационном_файле)
- [6 Настройка и проверка соединения через unixODBC](#Настройка_и_проверка_соединения_через_unixODBC)
  - [6.1 Настройка соединения через ODBCConfig](#Настройка_соединения_через_ODBCConfig)
  - [6.2 Настройка соединения через конфигурационный файл](#Настройка_соединения_через_конфигурационный_файл)
  - [6.3 Проверка ODBC соединения](#Проверка_ODBC_соединения)
- [7 Создание соединения в QGIS](#Создание_соединения_в_QGIS)
- [8 Работа с использованием других ODBC драйверов](#Работа_с_использованием_других_ODBC_драйверов)
- [9 Ссылки по теме](#Ссылки_по_теме)

## <a id="Введение"></a>Введение

QGIS имеет возможность подключаться к MS SQL Server и работать с его "родными" типами Geometry и Geography. Подключение под ОС MS Windows обычно не вызывает никаких проблем, следует лишь ввести название сервера и имя БД. В ОС Linux эта операция несколько сложнее и может вызвать проблемы у многих пользователей.\
Провайдер MS SQL Server для QGIS при подключении использует модуль [QtSql](http://qt-project.org/doc/qt-4.8/qtsql.html) и один из его драйверов - [QODBC](http://qt-project.org/doc/qt-4.8/sql-driver.html#qodbc). Драйвер QODBC на Linux реализован поверх [unixODBC](http://www.unixodbc.org/). Он, в свою очередь, для работы с MS SQL Server использует библиотеку [FreeTDS](http://freetds.schemamania.org/) и odbc драйвер, написанный на её базе.\
Подключение возможно создавать в QGIS версии не ниже 1.8. Но стабильная версия содержит ошибки, проявляющиеся только в Linux сборке. Поэтому рекомендуется использовать разрабатываемую версии QGIS, датируемую не ранее 03.09.2012 (revision c322cd52).

## <a id="Настройка_MS_SQL_Server"></a>Настройка MS SQL Server

Для начала необходимо убедиться, что SQL Server принимает сетевые подключения. Для этого, в SQL Server Configuration Manager необходимо включить протокол соединения TCP/IP.

[![Msserver qgis linux1.png](/images/wiki/qgis-mssql-linux/Msserver_qgis_linux1.png)](/images/wiki/qgis-mssql-linux/Msserver_qgis_linux1.png)

В списке "SQL Server Network Configuration" выберите необходимый инстанс (в моем случае это "MSSQLSERVER"). В таблице с доступными протоколами TCP/IP должен иметь статус Enabled. Если это не так, необходимо включить его, открыв двойным щелчком форму свойств и установив свойство Enabled равным "Yes".

[![Msserver qgis linux2.png](/images/wiki/qgis-mssql-linux/Msserver_qgis_linux2.png)](/images/wiki/qgis-mssql-linux/Msserver_qgis_linux2.png)

В этой же форме, во вкладке "IP Addresses" можно проверить, стандартный ли порт (1433) выставлен для этого инстанса.

[![Msserver qgis linux3.png](/images/wiki/qgis-mssql-linux/Msserver_qgis_linux3.png)](/images/wiki/qgis-mssql-linux/Msserver_qgis_linux3.png)

Если включен брандмауэр, то необходимо добавить этот порт в список исключений.

## <a id="Установка_необходимых_пакетов_на_клиенте"></a>Установка необходимых пакетов на клиенте

Для работы будут необходимы следующие пакеты:

- qt-odbc
- freetds

### <a id="Установка_для_Fedora_(16+)"></a>Установка для Fedora (16+)

Минимально для работы и тестирования соединения необходимы:

```bash
sudo yum install qt-odbc freetds
```

Для возможности настройки в графическом режиме дополнительно понадобятся:

```bash
sudo yum install unixODBC-kde
```

### <a id="Установка_для_Ubuntu_(12.04+)_и_Debian_(squeeze+)"></a>Установка для Ubuntu (12.04+) и Debian (squeeze+)

Минимально для работы необходимы:

```bash
sudo apt-get install libqt4-sql-odbc tdsodbc
```

Для возможности настройки в графическом режиме и тестирования соединения дополнительно понадобятся:

```bash
sudo apt-get install freetds-bin unixodbc unixodbc-bin
```

## <a id="Проверка_соединения_через_FreeTDS"></a>Проверка соединения через FreeTDS

**Данный шаг необходим исключительно для тестирования, и может быть пропущен, если следующие шаги проходят без проблем.**\
Чтобы убедиться, что соединение с вашим MSSQL Server возможно, настроим и проверим соединение средствами самой библиотеки FreeTDS.\
Для этого в конфигурационный файл **/etc/freetds.conf** необходимо добавить следующее содержание:

```
[MSTEST]
host = 192.168.0.100
port = 1433
tds version = 8.0
```

IP адрес 192.168.0.100 необходимо заменить на адрес вашего MSSQL сервера.\
Запускаем утилиту tsql:

```bash
tsql -S MSTEST -U testuser -P testpass
```

*testuser* и *testpass* заменяем соответственно на логин и его пароль, присутствующий в БД.\
Запускаем любой тестовый запрос:

```
1> USE your_db_name
2> GO
1> SELECT * FROM your_table_name
2> GO
```

*your_db_name* заменяем на название БД, *your_table_name* - на название любой таблицы, имеющейся в этой БД.\
Если запрос выполнился без ошибок, то можно приступать к следующему шагу. В противном случае нужно искать проблемы с сетью и настройками.

## <a id="Регистрация_FreeTDS_драйвера"></a>Регистрация FreeTDS драйвера

Перед настройкой соединения, необходимо проверить, зарегистрирован ли FreeTDS драйвер odbc, и верно ли он называется. Это можно сделать двумя путями.

### <a id="Проверка_драйвера_через_ODBCConfig"></a>Проверка драйвера через ODBCConfig

Запускаем ODBCConfig от имени суперпользователя:

```bash
sudo ODBCConfig
```

Для Fedora 17:

```bash
sudo ODBCManageDataSourcesQ4
```

[![Mssql odbcconfig.png](/images/wiki/qgis-mssql-linux/Mssql_odbcconfig.png)](/images/wiki/qgis-mssql-linux/Mssql_odbcconfig.png)

В разделе "Advanced", на вкладке "Driver", в списке должен быть драйвер с названием FreeTDS, ссылающийся на модуль **/usr/lib/libtdsodbc.so** (для Fedora **/usr/lib/libtdsodbc.so.0**). Возможно, он присутствует в списке под именем TDS. В этом случае следует либо переименовать существующий, либо создать новый с именем FreeTDS.\
Если драйвера в списке нет, следует добавить его в список, нажав кнопку "Add...". Обязательны к заполнению поля "Name","Driver" и "Setup". Поле "Setup" для FreeTDS драйвера должно содержать ссылку на тот же файл, на который ссылается и поле "Driver".

[![Mssql odbcconfig new.png](/images/wiki/qgis-mssql-linux/Mssql_odbcconfig_new.png)](/images/wiki/qgis-mssql-linux/Mssql_odbcconfig_new.png)

### <a id="Проверка_драйвера_в_конфигурационном_файле"></a>Проверка драйвера в конфигурационном файле

Проверить наличие драйвера можно в конфигурационном файле **/etc/odbcinst.ini**.\
В файле должна присутствовать секция с названием FreeTDS и ссылкой на **/usr/lib/libtdsodbc.so** (для Fedora **/usr/lib/libtdsodbc.so.0**):

```ini
[FreeTDS]
Description = ODBC for FreeTds
Driver      = /usr/lib/libtdsodbc.so.0
Setup       = /usr/lib/libtdsodbc.so.0
```

Если секция называется TDS, то можно либо переименовать её, либо скопировать и затем переименовать в FreeTDS.

## <a id="Настройка_и_проверка_соединения_через_unixODBC"></a>Настройка и проверка соединения через unixODBC

После того как мы убедились, что драйвер зарегистрирован, можно создавать [DSN](http://en.wikipedia.org/wiki/Data_Source_Name) для нашего MSSQL Server'a.

### <a id="Настройка_соединения_через_ODBCConfig"></a>Настройка соединения через ODBCConfig

Запускаем ODBCConfig от имени непривилегированного пользователя:

```bash
ODBCConfig
```

Для Fedora 17:

```bash
ODBCManageDataSourcesQ4
```

В разделе "Data Source Names", на вкладке "User" отображается список пользовательских DSN.

[![Mssql odbcconfig user dsns.png](/images/wiki/qgis-mssql-linux/Mssql_odbcconfig_user_dsns.png)](/images/wiki/qgis-mssql-linux/Mssql_odbcconfig_user_dsns.png)

Нажимаем кнопку "Add...", выбираем FreeTDS драйвер:

[![Mssql odbcconfig select driver.png](/images/wiki/qgis-mssql-linux/Mssql_odbcconfig_select_driver.png)](/images/wiki/qgis-mssql-linux/Mssql_odbcconfig_select_driver.png)

и вводим параметры нового соединения:

[![Mssql odbcconfig new conn.png](/images/wiki/qgis-mssql-linux/Mssql_odbcconfig_new_conn.png)](/images/wiki/qgis-mssql-linux/Mssql_odbcconfig_new_conn.png)

Обязательны для заполнения поля: "Name", "Driver", "Server", "Database". IP адрес 192.168.0.100 необходимо заменить на адрес вашего MSSQL сервера, your_db_name заменяем на название реальной БД.

### <a id="Настройка_соединения_через_конфигурационный_файл"></a>Настройка соединения через конфигурационный файл

Настроить соединение можно, отредактировав конфигурационный файл *~/.odbc.ini*.\
Соединение, созданное выше, может выглядеть следующим образом:

```ini
[MSTEST_ODBC]
Description     = MSSQL test connection
Driver          = FreeTDS
Server          = 192.168.0.100
Port            = 1433
Database        = your_db_name
TDS_Version     = 8.0
Language        = us_english
TextSize        =
Domain          =
PacketSize      =
Trace           = Yes
TraceFile       = /tmp/freetds.log1
```

### <a id="Проверка_ODBC_соединения"></a>Проверка ODBC соединения

Для проверки соединения, необходимо запустить консольный sql клиент:

```bash
isql -v MSTEST_ODBC testuser testpass
```

Если параметры соединения были указанны верно, то появится приглашение для ввода sql запросов.\
Запускаем любой тестовый запрос:

```
SQL> SELECT * FROM your_table_name
```

*your_table_name* заменяем на название любой таблицы, имеющейся в БД.

## <a id="Создание_соединения_в_QGIS"></a>Создание соединения в QGIS

Для создания нового соединения с MSSSQL Server необходимо вызвать форму, нажав на панели кнопку "Add MSSQL Spatial Layer", или выбрав аналогичный пункт в меню "Layer":

[![Mssql qgis create.png](/images/wiki/qgis-mssql-linux/Mssql_qgis_create.png)](/images/wiki/qgis-mssql-linux/Mssql_qgis_create.png)

В открывшейся форме, в разделе "Connections" нажимаем кнопку "New".

[![Mssql qgis new.png](/images/wiki/qgis-mssql-linux/Mssql_qgis_new.png)](/images/wiki/qgis-mssql-linux/Mssql_qgis_new.png)

Далее требуется ввести параметры нового соединения. Соединение можно настроить двумя методами: указать ранее созданное DSN или ввести все параметры вручную.\
При указании DSN форма будет выглядеть следующим образом:

[![Mssql qgis from dsn.png](/images/wiki/qgis-mssql-linux/Mssql_qgis_from_dsn.png)](/images/wiki/qgis-mssql-linux/Mssql_qgis_from_dsn.png)

В данном случае необходимо ввести название создаваемого подключения и имя DSN (в примере указан DSN, настроенный и проверенный выше). Так же требуется указать имя пользователя и пароль.\
При создании соединения с вводом всех параметров вручную, вместо имени DSN необходимо указать адрес сервера и название БД:

[![Mssql qgis hand.png](/images/wiki/qgis-mssql-linux/Mssql_qgis_hand.png)](/images/wiki/qgis-mssql-linux/Mssql_qgis_hand.png)

Проверить соединение с базой можно, нажав кнопку "TestConnect". Если проверка не выдала ошибок, значит соединение готово к использованию.\
Добавление слоев на карту аналогично тому, как это реализовано для PostGIS провайдера.

## <a id="Работа_с_использованием_других_ODBC_драйверов"></a>Работа с использованием других ODBC драйверов

Драйвер FreeTDS в некоторых случаях не является стабильным решением. В замен него можно использовать проприетарные аналоги:

- [Microsoft® SQL Server® ODBC Driver 1.0 for Linux](http://www.microsoft.com/en-us/download/details.aspx?id=28160)

<dl><dd><b>Плюсы:</b> драйвер бесплатный</dd>
<dd><b>Минусы:</b> возможность использования только на  64х битных RedHat-based дистрибутивах</dd></dl>

- [SQL Server ODBC Driver от Easysoft](http://www.easysoft.com/products/data_access/odbc-sql-server-driver/index.html)

<dl><dd><b>Плюсы</b>: стабильная работа, есть триал версия</dd>
<dd><b>Минусы:</b> возможность использования только на старых ядрах 2.4-2.6</dd></dl>

## <a id="Ссылки_по_теме"></a>Ссылки по теме

- [HOWTO unixODBC and freetds](http://ru.gentoo-wiki.com/wiki/HOWTO_unixODBC_and_freetds)
- [ODBC connectivity using UNIX ODBC and FreeTDS](http://community.dbapool.com/articlelist.php?articles=06280701)
