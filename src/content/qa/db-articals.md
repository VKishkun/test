---
title: 'Технические рекомендации по ведению базы статей'
created: 2013-03-01
authors:
  - name: 'Илья Филиппов'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=7430'
---

База данных статей необходима для того чтобы в профиле автора отображались написанные им статьи.

Каждый раз при выпуске новостей Gis-Lab, необходимо обновлять БД статей. Данная операция осуществляется через интерфейс [phpMyAdmin](http://gis.gis-lab.info/phpmyadmin/), т.о. необходимо иметь соответствующие права.

1\. Заходим в таблицу "articles", сортируем по убыванию, чтобы увидеть последние внесенные статьи.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/db-articals/Article-base-phpmyadmin.png" class="image"><img alt="Article-base-phpmyadmin.png" src="/images/wiki/db-articals/Article-base-phpmyadmin.png" decoding="async" width="700" height="450" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/db-articals/Article-base-phpmyadmin.png" class="internal" title="Увеличить"></a></div></div></div></div>

2\. Для удобства заполнения базы можно взять письмо из новостной рассылки (в нем находятся ссылки на последние статьи которые необходимо внести в БД). Нажимаем кнопку **Insert** (вставка новой записи в таблицу) и заполняем следующие графы:

- **title_r** - русское название статьи полностью
- **url** - усеченный адрес статьи, например: /qa/scrapy.html
- **forum_discuss** - ID ветки форума
- **author_forumid1** - ID первого автора статьи (в случае, если авторов несколько, заполняются графы **author_forumid2** и **author_forumid3**. В случае, если автор не зарегистрирован на форуме, его имя и фамилия вносятся в графу author_noforum.

3\. Нажать *"GO"*. Повторить процедуру для остальных статей.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/db-articals/Article-base-insert.png" class="image"><img alt="Article-base-insert.png" src="/images/wiki/db-articals/Article-base-insert.png" decoding="async" width="700" height="735" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/db-articals/Article-base-insert.png" class="internal" title="Увеличить"></a></div></div></div></div>

Либо подготовить sql-запрос для импорта:

```
INSERT INTO `gislab`.`articles` (`id`, `title_r`, `title_e`, `wiki`, `url`, `author_noforum`, `forum_discuss`, `author_forumid1`, `author_forumid2`, `author_forumid3`, `cat_r`, `cat_e`, `tags_r`, `tags_e`, `status`) VALUES (NULL, 'Данные портала открытых данных Москвы', '', '', '/qa/data-mos.html', '', '12882', '2', '6901', '', '', '', '', '', '');
```
