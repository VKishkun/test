---
title: 'ArcIMS Tunnel'
ann: 'Настройка туннеля Putty и RDC'
forumThread: 390
---

[Загрузить PuTTY](http://www.chiark.greenend.org.uk/%7Esgtatham/putty/), настройки приведенные ниже показаны для версии 0.58

Настройка туннеля

\- Destination: **192.168.1.111:3389**

\- Source port: **3000**

![](/images/arcims-tunnel-01.gif)

Нажать «Add»

![](/images/arcims-tunnel-02.gif)

Переключится на Category: Session и ввести параметры самого соединения с сервером:

\- Host Name: **dk.seu.ru**

\- Port: **22222**

После ввода параметров туннеля и сессии их можно сохранить введя имя и нажав кнопку Save.

![](/images/arcims-tunnel-03.gif)

Соединяемся с сервером, и вводим необходимые пароли, в окошке putty появятся слова об IP адресе и т.п., через каждые 10 секунд будет ставиться звездочка, это окно нельзя закрывать, необходимо его свернуть.

![](/images/arcims-tunnel-06.gif)

Запустить Remote Desktop Connection (RDC):

**Start\\Programs\\Accessories\\Communications\\Remote Desktop Connection**

или

**Start\\Run... mstsc.exe**

Теперь можно войти на ArcIMS-сервер, через адрес **127.0.0.1:3000**

![](/images/arcims-tunnel-05.gif)

После входа в систему также необходимо ввести имя и пароль (отличные от имени и пароля для Putty).

Возможные сообщения об ошибках (для ссылок если таковые возникают):

![](/images/arcims-tunnel-08.gif)

![](/images/arcims-tunnel-10.gif)

![](/images/arcims-tunnel-09.gif)
