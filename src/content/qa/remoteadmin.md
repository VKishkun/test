---
title: 'Удаленное администрирование'
ann: 'Описание настройки системы по удаленному доступу и администрированию.'
related:
  - title: 'Ссылка на дополнительный источник информации внутренняя'
    href: '/qa/modislandprod/'
  - title: 'Ссылка на дополнительный источник информации внешняя'
    href: 'http://lpdaac.usgs.gov/landdaac/tools/modis/about.asp'
---

Описание того, что надо установить, чтобы можно было посмотреть, что происходит на компьютере другого человека. В отличие от Remote Desktop, вы оставляете за собой возможность наблюдать, что происходит на вашем компьютере и имеете таким образом возможность прервать связь когда это необходимо.

**<img src="/images/1.gif" alt="1" width="33" height="41" align="left"><a id="01"></a>Брандмауэр Windows**

Брандмауэр Windows на время администрирования должен быть выключен:

Start\\Settings\\Control panel\\Windows Firewall\
или если Windows русифицирован\
Старт\\Настройки\\Панель управления\\Брандмауэр Windows.

**<img src="/images/2.gif" alt="2" width="33" height="41" align="left"><a id="01"></a>Hamachi**

Загрузить Hamachi, регистрироваться при загрузке не обязательно [\>\>\>](https://secure.logmein.com/products/hamachi/download.asp)

На странице необходимо принять соглашение об использовании и нажать на кнопку Go to Download.

![hamachi](/images/remoteadmin-01.gif)

После появления страницы с выбором операционной системы, необходимо выбрать язык - English и Windows или другую операционную систему, если вы ее используете.

![hamachi](/images/remoteadmin-02.gif)

Установить программу.

После установки - нажать на крайнюю левую кнопку Power On <img src="/images/remoteadmin-10.gif" alt="hamachi" width="29" height="28">. Hamachi соединится с защищенным сервером и вы получите уникальный ip туннеля вида 5.X.X.X (этот адрес должен появиться в заголовке окна Hamachi).

![hamachi](/images/remoteadmin-08.gif)

Подключиться к сети - нажать на кнопку Create or Join Network, Join an existing network ![hamachi](/images/remoteadmin-11.gif)(присоединиться к существующей сети). Имя сети: gis-lab, пароль: terra.

![hamachi](/images/remoteadmin-04.gif)

После успешного соединения, в Hamachi появится список участников сети с их адресами и названиями.

![hamachi](/images/remoteadmin-03.gif)

Далее необходимо убедиться, что и вы и человек, подключающийся к вашему компьютеру видны в списке сети Hamachi и вы можете пинговать друг друга (правой кнопкой мыши на имя - ping). Ping должен "проходить", то есть в открывшемся окне не должно быть сообщений Connection failed, а должны быть результаты включающие ip, время за которое был отправлен пакет и т.д.

![hamachi](/images/remoteadmin-09.gif)

Если Ping не "проходит", то скорее всего не был выключен брандмауэр Windows у одной из сторон (см. пункт 1).

**<img src="/images/3.gif" alt="3" width="33" height="41" align="left"><a id="02"></a>UltraVNC**

Загрузить UltraVNC [\>\>\>](http://sourceforge.net/projects/ultravnc/)

Установить UltraVNC.

В пункте Additional Tasks все галочки должны быть сняты (дополнительные службы не нужны).

![UltraVnc](/images/remoteadmin-05.gif)

Запустить UltraVNC сервер (Пуск\\Программы\\UltraVnc\\UltraVnc server), в трее (область Windows справа внизу, там же где находятся часы) должна появится иконка UltraVNC (черный глаз на синем фоне).

![UltraVnc](/images/remoteadmin-06.gif)

В процессе установки

Щелкнуть правой кнопкой мыши по этой иконке и выбрать Admin Properties. В области Authentification задать пароль. Сообщить это пароль человеку, который подключается к вашему компьютеру.

![UltraVnc](/images/remoteadmin-07.gif)

**<img src="/images/3.gif" alt="3" width="33" height="41" align="left"><a id="02"></a>Завершение работы**

После завершения работы необходимо:

1. Закрыть UltraVNC
2. Закрыть Hamachi
3. Переключить брандмауэр (Windows Firewall) в режим "Включено" (On).
