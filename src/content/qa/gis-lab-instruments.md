---
title: 'Инструменты'
created: 2013-01-28
authors:
  - name: 'Максим Дубинин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2'
---

## <a id="Списки_рассылки"></a>Списки рассылки

На сервере: /usr/local/minimalist

Создание:

1. Создать папку
2. Скопировать файлы из другой рассылки
3. Отредактировать config и list
4. Создать алиас

```
/usr/local/etc/exim/aliases
pico gis-lab.info
```

например

```
coord:      "|/usr/local/bin/minimalist.pl coord"
coord-owner:                sim@gis-lab.info
```
