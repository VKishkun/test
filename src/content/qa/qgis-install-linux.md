---
title: 'Установка QGIS для Linux'
ann: 'Установка QGIS в разных дистрибутивах Linux'
created: 2008-11-03
authors:
  - name: 'Алексей Попрядухин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=7290'
forumThread: 2586
---

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Установка из дистрибутива без дополнительной настройки](#Установка_из_дистрибутива_без_дополнительной_настройки)
  - [1.1 Debian](#Debian)
  - [1.2 Ubuntu](#Ubuntu)
  - [1.3 Mandriva](#Mandriva)
  - [1.4 RedHat и подобные](#RedHat_и_подобные)
- [2 Установка из дистрибутива с дополнительной настройкой](#Установка_из_дистрибутива_с_дополнительной_настройкой)
  - [2.1 Debian](#Debian_2)
  - [2.2 Ubuntu](#Ubuntu_2)
    - [2.2.1 Установка без поддержки GRASS](#Установка_без_поддержки_GRASS)
    - [2.2.2 Установка c поддержкой GRASS](#Установка_c_поддержкой_GRASS)
  - [2.3 Fedora](#Fedora)
  - [2.4 OpenSUSE и подобные](#OpenSUSE_и_подобные)
  - [2.5 Slackware и подобные](#Slackware_и_подобные)
  - [2.6 RHEL, CentOS, Scientific Linux](#RHEL,_CentOS,_Scientific_Linux)
- [3 Установка из исходного кода](#Установка_из_исходного_кода)
  - [3.1 Ubuntu 8.04](#Ubuntu_8.04)
    - [3.1.1 Установка Qt4](#Установка_Qt4)
    - [3.1.2 Установка GRASS](#Установка_GRASS)
    - [3.1.3 Настройка ccache (Опционально)](<#Настройка_ccache_(Опционально)>)
    - [3.1.4 Подготовка среды разработки](#Подготовка_среды_разработки)
    - [3.1.5 Получение исходников QGIS](#Получение_исходников_QGIS)
    - [3.1.6 Компиляция](#Компиляция)
    - [3.1.7 Запуск QGIS](#Запуск_QGIS)
  - [3.2 Arch Linux](#Arch_Linux)

**Статья устарела, пожалуйста, дописывайте.**

Установку Quantum GIS можно произвести несколькими способами, в порядке усложнения:

1. Автоматическая установка с помощью пакетного менеджера вашего дистрибутива.
2. Автоматическая установка с дополнительной настройкой пакетного менеджера вашего дистрибутива.
3. Установка из исходного кода.

Преимущество первого способа это простота, второго - установка свежей версии и поддержка дополнительных возможностей (GRASS, Python), третьего - возможность создания бинарной версии под конфигурацию вашей системы.

Следующие действия по установке QGIS подразумевают, что у вас есть подключение к Internet и установлены соответствующие пакетные менеджеры. Если они не установлены по умолчанию (что маловероятно), то установите их.

Данная статья описывает установку QGIS версии 1.7

## <a id="Установка_из_дистрибутива_без_дополнительной_настройки"></a>Установка из дистрибутива без дополнительной настройки

Следует учитывать, что в официальных репозиториях находится, как правило, не самая последняя стабильная версия QGIS. Если вы хотите установить последнюю версию, перейдите к разделу "Установка из дистрибутива с дополнительной настройкой".

### <a id="Debian"></a>Debian

Переключитесь в root с помощью su; для этого вы должны ввести пароль root. Затем наберите:

```
apt-get install qgis
```

### <a id="Ubuntu"></a>Ubuntu

Наберите (система попросит ввести ваш пароль):

```
sudo apt-get install qgis
```

**Совет:** *Также вы можете установить QGIS через пользовательский интерфейс Ubuntu. Запустите Центр приложений Ubuntu, найдите QGIS через поисковую строку и нажмите "Установить".*

### <a id="Mandriva"></a>Mandriva

Наберите:

```
urpmi qgis-python qgis-grass
```

### <a id="RedHat_и_подобные"></a>RedHat и подобные

Переключитесь в администратора root с помощью su; для этого вы должны ввести пароль. Затем наберите:

```
yum install qgis
```

## <a id="Установка_из_дистрибутива_с_дополнительной_настройкой"></a>Установка из дистрибутива с дополнительной настройкой

### <a id="Debian_2"></a>Debian

В /etc/apt/sources.list добавьте строки в соответстви с используемоей версией:

Wheezy (7.x):

deb <http://qgis.org/debian> wheezy main deb-src <http://qgis.org/debian> wheezy main

Lenny:

<pre>deb     <a rel="nofollow" class="external free" href="http://qgis.org/debian">http://qgis.org/debian</a> lenny main
deb-src <a rel="nofollow" class="external free" href="http://qgis.org/debian">http://qgis.org/debian</a> lenny main
</pre>

Squeeze:

<pre>deb     <a rel="nofollow" class="external free" href="http://qgis.org/debian">http://qgis.org/debian</a> squeeze main
deb-src <a rel="nofollow" class="external free" href="http://qgis.org/debian">http://qgis.org/debian</a> squeeze main
</pre>

Unstable:

<pre>deb     <a rel="nofollow" class="external free" href="http://qgis.org/debian">http://qgis.org/debian</a> sid main
deb-src <a rel="nofollow" class="external free" href="http://qgis.org/debian">http://qgis.org/debian</a> sid main
</pre>

Затем наберите:

```
sudo apt-get install qgis
sudo apt-get update
```

### <a id="Ubuntu_2"></a>Ubuntu

#### <a id="Установка_без_поддержки_GRASS"></a>Установка без поддержки GRASS

В /etc/apt/sources.list добавьте:

Lucid:

<pre>deb     <a rel="nofollow" class="external free" href="http://qgis.org/debian">http://qgis.org/debian</a> lucid main
deb-src <a rel="nofollow" class="external free" href="http://qgis.org/debian">http://qgis.org/debian</a> lucid main
</pre>

Maverick:

<pre>deb     <a rel="nofollow" class="external free" href="http://qgis.org/debian">http://qgis.org/debian</a> maverick main
deb-src <a rel="nofollow" class="external free" href="http://qgis.org/debian">http://qgis.org/debian</a> maverick main
</pre>

Natty :

<pre>deb     <a rel="nofollow" class="external free" href="http://qgis.org/debian">http://qgis.org/debian</a> natty main
deb-src <a rel="nofollow" class="external free" href="http://qgis.org/debian">http://qgis.org/debian</a> natty main
</pre>

Oneiric :

<pre>deb     <a rel="nofollow" class="external free" href="http://qgis.org/debian">http://qgis.org/debian</a> oneiric main
deb-src <a rel="nofollow" class="external free" href="http://qgis.org/debian">http://qgis.org/debian</a> oneiric main
</pre>

**Совет:**  *То же самое можно проделать через Центр приложений Ubuntu -\> Редактировать -\> Источники -\> Другое ПО -\> Добавить.*

Для добавления публичного ключа репозитория наберите:

```
gpg --keyserver keyserver.ubuntu.com --recv 1F9ADD375CA44993
gpg --export --armor 1F9ADD375CA44993 | sudo apt-key add -
```

Для того, чтобы установить QGIS наберите:

```
sudo apt-get update && sudo apt-get install qgis
```

**Совет:** *Если вы также хотите установить поддержу Python наберите:*

```
sudo apt-get install python-qgis
```

#### <a id="Установка_c_поддержкой_GRASS"></a>Установка c поддержкой GRASS

Наберите:

```
sudo apt-get install python-software-properties
sudo add-apt-repository ppa:ubuntugis/ubuntugis-unstable
sudo apt-get update && sudo apt-get install qgis && sudo apt-get install qgis-plugin-grass
```

### <a id="Fedora"></a>Fedora

QGIS 1.7.3 доступна для Fedora 15 и 16. Fedora разделяет QGIS на 4 пакета: qgis, qgis-python, qgis-grass and qgis-mapserver. Если вам не нужна поддержка QGIS Mapserver, GRASS или Python, просто не устанавливайте эти пакеты.

Переключитесь в администратора root с помощью su; для этого вы должны ввести пароль. Затем наберите:

```
yum install qgis qgis-python qgis-grass qgis-mapserver
```

QGIS 1.7.4 в настоящее время находится в стадии тестирования для Fedora 15 and 16. Вы можете испытать ее набрав:

```
yum install --enablerepo=updates-testing qgis qgis-python qgis-grass qgis-mapserver
```

### <a id="OpenSUSE_и_подобные"></a>OpenSUSE и подобные

Для пакетного менеджера YaST, добавьте в него репозиторий. Находящиеся в репозитории пакеты включают поддержку GRASS и Python.

<pre><a rel="nofollow" class="external free" href="http://download.opensuse.org/repositories/Application:/Geo/">http://download.opensuse.org/repositories/Application:/Geo/</a>&#x3C;version>/
</pre>

Вернитесь к шагу 1 и повторите установку.

### <a id="Slackware_и_подобные"></a>Slackware и подобные

Пакеты QGIS 1.7.4 для Slackware 13.37 доступны на <http://qgis.gotslack.org>

### <a id="RHEL.2C_CentOS.2C_Scientific_Linux"></a><a id="RHEL,_CentOS,_Scientific_Linux"></a>RHEL, CentOS, Scientific Linux

Для установки стабильной версии QGIS используйте репозиторий <http://elgis.argeo.org/>

## <a id="Установка_из_исходного_кода"></a>Установка из исходного кода

### <a id="Ubuntu_8.04"></a>Ubuntu 8.04

Цель этого руководства - объяснение как собрать QGIS из исходников, используя только бинарные пакеты всех зависимостей. Подробное руководство на английском языке доступно в дистрибутиве программы.

Необходимые пакеты для QGIS доступны в «universe» компонентах Ubuntu. По умолчанию они не активированы, чтобы активировать их:

- Откройте для редактирования файл /etc/apt/sources.list.
- Уберите комментарии со всех строчек, начинающихся с «deb»
- Обновите локальную базу данных исходников:

```
sudo apt-get update
```

#### <a id="Установка_Qt4"></a>Установка Qt4

```
sudo apt-get install libqt4-core libqt4-dbg \
libqt4-dev libqt4-gui libqt4-qt3support libqt4-sql lsb-qt4 qt4-designer \
qt4-dev-tools qt4-doc qt4-qtconfig uim-qt gcc libapt-pkg-perl resolvconf
```

Внимание: Если вы выполните эти команды в системе, где уже установлен Qt3, то произойдет конфликт между Qt3 и Qt4. Например, qmake будет указывать на версию Qt3, а не Qt4. Пакеты Qt4 и Qt3 в Ubuntu спроектированы так, чтобы они были установлены в разных директориях. Если установлены оба этих пакета, то должно быть три исполняемых qmake:

- `/usr/bin/qmake -> /etc/alternatives/qmake`
- `/usr/bin/qmake-qt3`
- `/usr/bin/qmake-qt4`

То же самое относится и ко всем программам из Qt. Если установлена только Qt4, этот шаг можно пропустить. Перед тем как начать сборку QGIS, необходимо установить Qt4 по умолчанию. После установки при необходимости верните по умолчанию Qt3. Что бы установить Qt4 по умолчанию выполните:

```
sudo update-alternatives --config qmake
sudo update-alternatives --config uic
sudo update-alternatives --config designer
sudo update-alternatives --config assistant
sudo update-alternatives --config qtconfig
sudo update-alternatives --config moc
sudo update-alternatives --config lupdate
sudo update-alternatives --config lrelease
sudo update-alternatives --config linguist
```

После выполнения каждой из команд, будет появляться вопрос с выбором приложения соответствующего Qt4.

Установка дополнительного ПО необходимого для QGIS

```
sudo apt-get install gdal-bin libgdal1-dev libgeos-dev proj \
libgdal-doc libhdf4g-dev libhdf4g-run python-dev \
libgsl0-dev g++ libjasper-dev libtiff4-dev subversion \
libsqlite3-dev sqlite3 ccache make libpq-dev flex bison cmake txt2tags \
python-qt4 python-qt4-dev python-sip4 sip4 python-sip4-dev
```

Пользователям Debian лучше использовать libgdal-dev.

Замечание: Для привязки QGIS к python необходимы SIP \>= 4.5 и PyQt4 \>= 4.1! В некоторых GNU/Linux дистрибутивах (например Debian или SuSE), есть только SIP \< 4.5 и PyQt4 \< 4.1. Поэтому, чтобы обеспечить поддержку python, вам нужно будет собрать и установить их из исходников.

#### <a id="Установка_GRASS"></a>Установка GRASS

Если вам не нужна поддержка GRASS, можете пропустить этот раздел. Для установки выполните:

```
sudo apt-get install grass libgrass-dev libgdal1-1.4.0-grass
```

Возможно придется явно указать версию grass например llibgdal1-1.3.2-grass

#### <a id="Настройка_ccache_(Опционально)"></a>Настройка ccache (Опционально)

Чтобы увеличить скорость компиляции выполните:

```
cd /usr/local/bin
sudo ln -s /usr/bin/ccache gcc
sudo ln -s /usr/bin/ccache g++
```

#### <a id="Подготовка_среды_разработки"></a>Подготовка среды разработки

Если вся разработка ведется в $HOME/dev/\<languade\>, то создайте рабочее окружение так:

```
mkdir -p ${HOME}/dev/cpp
cd ${HOME}/dev/cpp
```

С этой директорией будут связаны все последующие инструкции.

#### <a id="Получение_исходников_QGIS"></a>Получение исходников QGIS

Исходники могут быть получены двумя способами. Используя анонимных вход, если у вас нет прав на редактирование в репозитории QGIS, либо использую доступ разработчика, если у вас есть права на внесение изменений в код.

Получить исходный код анонимно:

<pre>cd ${HOME}/dev/cpp
svn co <a rel="nofollow" class="external free" href="https://svn.osgeo.org/qgis/branches/Release-1_0_0/">https://svn.osgeo.org/qgis/branches/Release-1_0_0/</a> Release-1_0_0
</pre>

Получить исходный код как разработчик:

<pre>cd ${HOME}/dev/cpp
svn co --username &#x3C;yourusername> <a rel="nofollow" class="external free" href="https://svn.osgeo.org/qgis/branches/Release-1_0_0/">https://svn.osgeo.org/qgis/branches/Release-1_0_0/</a> Release-1_0_0
</pre>

При первом получении исходника вам предложат принять сертификат qgis.org. Нажмите 'p' чтобы принять его насовсем (при последующих запусках это сообщение повторяться не будет).

#### <a id="Компиляция"></a>Компиляция

Чтобы можно было использовать бинарные пакеты QGIS вместе с разрабатываемой (собранной из исходников) версией, разрабатываемую версию QGIS можно компилировать в директорию ~/apps, это позволит избежать конфликтов с пакетам Ubuntu. Для этого нужно сделать следующее:

```
mkdir -p ${HOME}/apps
```

Теперь мы создаем директорию сборки и запускаем ccmake:

```
cd qgis
mkdir build
cd build
ccmake ..
```

Когда вы запустите ccmake (обратите внимание ".." обязательны!), появится меню, в котором вы можете произвести настройку параметров сборки QGIS. Если у вас нет администраторских прав или вы не хотите перезаписывать ранее установленную версию QGIS (например пакетным менеджером), то установите CMAKE_INSTALL_PREFIX туда, где вы имеете права на запись (например /home/qgisuser/apps). Далее, чтобы произвести конфигурацию нажмите 'c', 'e' чтобы отклонить ошибки, которые могут появиться и 'g', чтобы с генерировать makefile'ы. Учтите, что иногда 'c' нужно нажать несколько раз перед тем как появится опция 'g'. После завершения генерации, для выхода из ccmake нажмите 'q'.

Компилируем и устанавливаем:

```
make
sudo make install
```

#### <a id="Запуск_QGIS"></a>Запуск QGIS

Теперь вы можете запустить QGIS:

```
$HOME/apps/bin/qgis
```

Если все было сделано правильно, QGIS запустится.

### <a id="Arch_Linux"></a>Arch Linux

<pre>wget <a rel="nofollow" class="external free" href="https://aur.archlinux.org/packages/qg/qgis-git/qgis-git.tar.gz">https://aur.archlinux.org/packages/qg/qgis-git/qgis-git.tar.gz</a>
tar -xvf qgis-git.tar.gz
cd qgis-git
makepkg -s
sudo pacman -U qgis-git*.tgz
cd ..
rm -r qgis-git*
</pre>

Если установлен yaourt, введите:

```
yaourt -S qgis-git
```
