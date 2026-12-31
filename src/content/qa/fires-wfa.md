---
title: 'Описание и получение данных World Fire Atlas'
ann: 'Описание и данные из еще одного источника данных о возгораниях'
created: 2012-09-21
authors:
  - name: 'Максим Дубинин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2'
forumThread: 11705
---

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 О данных](#О_данных)
  - [1.1 Формат исходных данных](#Формат_исходных_данных)
  - [1.2 Алгоритм](#Алгоритм)
  - [1.3 Цитирование](#Цитирование)
- [2 Получение данных](#Получение_данных)
- [3 Повторное получение и предобработка](#Повторное_получение_и_предобработка)

## <a id="О_данных"></a>О данных

Мировой Атлас Пожаров ([World Fire Atlas](http://due.esrin.esa.int/wfa/)) - еще один источник глобальных данных о температурных аномалиях с большой долей вероятности указывающих на идущие пожары.

Данные для WFA получаются с камер дистанционного зондирования ATSR-2 (ERS-2, 1995 - 2011) и AATSR (Envisat, 2003-настоящее время).

Данные доступны с июня 1995 года, с начала работы миссии ERS-2 и по сегодняшний день.

### <a id="Формат_исходных_данных"></a>Формат исходных данных

Исходные данные распространяются в текстовом формате, со строками фиксированной ширины (длина строки 66 символов).

Каждая запись соответствует детектированному возгоранию, для каждой записи доступны следующие атрибуты:

| Поле | Формат | Описание |
| --- | --- | --- |
| Date | YYYYMMDD | Год месяц день |
| Orbit | 9999 | Номер орбиты |
| Time | SS.MMM | Секунды, милисекунды |
| Latitude | s999.999 | (s : знак) |
| Longitude | s999.999 | (s : знак) |

Данные находятся в системе координат широта/долгота, WGS84.

### <a id="Алгоритм"></a>Алгоритм

Для детектирования пожаров используются ночные данные, второй канал ATSR 3700 нм, разрешение 1 км.

Определение пожаров производится по простому порогу:

- Алгоритм 1: Возгорание, если: значение в 3.7мкм канале \> 312 Кельвин (сатурация)
- Алгоритм 2: Возгорание, если: значение в 3.7мкм канале \> 308 Кельвин

Уверенность детектирования является функцией температуры горения и может быть определена следующим образом: от 0.1 га при температуре 600K до 0.01 га при температуре 800K (при фоновой температуре 300K).

Пользователь данных должен учитывать ограничения алгоритма, связанные с облачностью, влиянием атмосферы и двунаправленности излучения. Температура пожара и его распространение при обработке не учитываются.

Преимущества ATSR:

- Так как используются ночные данные, на данные не влияют солнечные блики.
- Нет ложных срабатываний (ошибка производителя = 0) при использование алгоритма 1: высокая надежности (и консервативность) данных.
- Анализируются только квази-надирные пиксели: меньше проблем с размером пикселя и двунаправленностью отражения.
- Отсутствие дрейфа орбиты ERS - можно производить межгодовые сравнения.
- Высокая радиометрическая чувствительность позволяет детектировать даже небольшие пожары.

Известные недостатки:

- Ложное детектирование теплых поверхностей (алгоритм #2).
- Глобальная недооценка количества возгораний (детектируются только ночные пожары).

### <a id="Цитирование"></a>Цитирование

При использовании данных необходимо ссылаться на них следующим образом:

```
 Data from ATSR-WFA, from the Data User Element of the European Space Agency.
```

Если вы используете данные для публикации, необходимо сослаться на следующую статью:

<pre> Arino O., S. Casadio and D. Serpe, Global night-time fire season timing and fire count trends using the ATSR instrument series. Remote Sensing of Environment. (<a rel="nofollow" class="external text" href="http://due.esrin.esa.int/wfa/Fire_trends_ATSR_WFA_RSE2011.pdf">скачать</a>)
</pre>

## <a id="Получение_данных"></a>Получение данных

Оригинальные данные можно получить на [официальном сайте проекта](http://due.esrin.esa.int/wfa/). Они разбиты по годам, месяцам и версии алгоритма (1,2). Данные в первоисточнике появляются со значительным запаздыванием, до нескольких месяцев. Данные в этой таблице будут автоматически обновляться один раз в месяц.

Мы обработали данные, объединили их по годам и перевели в формат ESRI Shape и CSV+CSVT. Все данные можно скачать по ссылкам в этой таблице:

<table class="wikitable">
<tbody><tr>
<th></th>
<th>Алгоритм 1</th>
<th></th>
<th>Алгоритм 2
</th></tr>
<tr>
<td>Год</td>
<td>CSV</td>
<td>SHP</td>
<td>CSV</td>
<td>SHP
</td></tr>
<tr>
<td>1995</td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg1/csv/1995_csv_alg1.7z">алгоритм1</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg1/shp/1995_shp_alg1.7z">алгоритм1</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg2/csv/1995_csv_alg2.7z">алгоритм2</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg2/shp/1995_shp_alg2.7z">алгоритм2</a>
</td></tr>
<tr>
<td>1996</td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg1/csv/1996_csv_alg1.7z">алгоритм1</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg1/shp/1996_shp_alg1.7z">алгоритм1</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg2/csv/1996_csv_alg2.7z">алгоритм2</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg2/shp/1996_shp_alg2.7z">алгоритм2</a>
</td></tr>
<tr>
<td>1997</td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg1/csv/1997_csv_alg1.7z">алгоритм1</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg1/shp/1997_shp_alg1.7z">алгоритм1</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg2/csv/1997_csv_alg2.7z">алгоритм2</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg2/shp/1997_shp_alg2.7z">алгоритм2</a>
</td></tr>
<tr>
<td>1998</td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg1/csv/1998_csv_alg1.7z">алгоритм1</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg1/shp/1998_shp_alg1.7z">алгоритм1</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg2/csv/1998_csv_alg2.7z">алгоритм2</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg2/shp/1998_shp_alg2.7z">алгоритм2</a>
</td></tr>
<tr>
<td>1999</td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg1/csv/1999_csv_alg1.7z">алгоритм1</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg1/shp/1999_shp_alg1.7z">алгоритм1</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg2/csv/1999_csv_alg2.7z">алгоритм2</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg2/shp/1999_shp_alg2.7z">алгоритм2</a>
</td></tr>
<tr>
<td>2000</td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg1/csv/2000_csv_alg1.7z">алгоритм1</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg1/shp/2000_shp_alg1.7z">алгоритм1</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg2/csv/2000_csv_alg2.7z">алгоритм2</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg2/shp/2000_shp_alg2.7z">алгоритм2</a>
</td></tr>
<tr>
<td>2001</td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg1/csv/2001_csv_alg1.7z">алгоритм1</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg1/shp/2001_shp_alg1.7z">алгоритм1</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg2/csv/2001_csv_alg2.7z">алгоритм2</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg2/shp/2001_shp_alg2.7z">алгоритм2</a>
</td></tr>
<tr>
<td>2002</td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg1/csv/2002_csv_alg1.7z">алгоритм1</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg1/shp/2002_shp_alg1.7z">алгоритм1</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg2/csv/2002_csv_alg2.7z">алгоритм2</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg2/shp/2002_shp_alg2.7z">алгоритм2</a>
</td></tr>
<tr>
<td>2003</td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg1/csv/2003_csv_alg1.7z">алгоритм1</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg1/shp/2003_shp_alg1.7z">алгоритм1</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg2/csv/2003_csv_alg2.7z">алгоритм2</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg2/shp/2003_shp_alg2.7z">алгоритм2</a>
</td></tr>
<tr>
<td>2004</td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg1/csv/2004_csv_alg1.7z">алгоритм1</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg1/shp/2004_shp_alg1.7z">алгоритм1</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg2/csv/2004_csv_alg2.7z">алгоритм2</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg2/shp/2004_shp_alg2.7z">алгоритм2</a>
</td></tr>
<tr>
<td>2005</td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg1/csv/2005_csv_alg1.7z">алгоритм1</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg1/shp/2005_shp_alg1.7z">алгоритм1</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg2/csv/2005_csv_alg2.7z">алгоритм2</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg2/shp/2005_shp_alg2.7z">алгоритм2</a>
</td></tr>
<tr>
<td>2006</td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg1/csv/2006_csv_alg1.7z">алгоритм1</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg1/shp/2006_shp_alg1.7z">алгоритм1</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg2/csv/2006_csv_alg2.7z">алгоритм2</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg2/shp/2006_shp_alg2.7z">алгоритм2</a>
</td></tr>
<tr>
<td>2007</td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg1/csv/2007_csv_alg1.7z">алгоритм1</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg1/shp/2007_shp_alg1.7z">алгоритм1</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg2/csv/2007_csv_alg2.7z">алгоритм2</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg2/shp/2007_shp_alg2.7z">алгоритм2</a>
</td></tr>
<tr>
<td>2008</td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg1/csv/2008_csv_alg1.7z">алгоритм1</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg1/shp/2008_shp_alg1.7z">алгоритм1</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg2/csv/2008_csv_alg2.7z">алгоритм2</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg2/shp/2008_shp_alg2.7z">алгоритм2</a>
</td></tr>
<tr>
<td>2009</td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg1/csv/2009_csv_alg1.7z">алгоритм1</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg1/shp/2009_shp_alg1.7z">алгоритм1</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg2/csv/2009_csv_alg2.7z">алгоритм2</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg2/shp/2009_shp_alg2.7z">алгоритм2</a>
</td></tr>
<tr>
<td>2010</td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg1/csv/2010_csv_alg1.7z">алгоритм1</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg1/shp/2010_shp_alg1.7z">алгоритм1</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg2/csv/2010_csv_alg2.7z">алгоритм2</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg2/shp/2010_shp_alg2.7z">алгоритм2</a>
</td></tr>
<tr>
<td>2011</td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg1/csv/2011_csv_alg1.7z">алгоритм1</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg1/shp/2011_shp_alg1.7z">алгоритм1</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg2/csv/2011_csv_alg2.7z">алгоритм2</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg2/shp/2011_shp_alg2.7z">алгоритм2</a>
</td></tr>
<tr>
<td>2012</td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg1/csv/2012_csv_alg1.7z">алгоритм1</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg1/shp/2012_shp_alg1.7z">алгоритм1</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg2/csv/2012_csv_alg2.7z">алгоритм2</a></td>
<td><a rel="nofollow" class="external text" href="/data/fires-wfa/alg2/shp/2012_shp_alg2.7z">алгоритм2</a>
</td></tr></tbody></table>

## <a id="Повторное_получение_и_предобработка"></a>Повторное получение и предобработка

Повторить процедуру получения и обработки данных до состояния представленного на этой странице можно с помощью программы на Python ([скачать](/data/fires-wfa/get_wfa.py.zip)).

Запуск программы:

```
python get_wfa.py yearstart yearend
```

где, yearstart - год начала диапазона, yearend - год окончания. Если год начала равен году окончания, то будет скачан и обработан только один указанный год.

Например:

Скачать и обработать все данные за 2000 год:

```
python get_wfa.py 2000 2000
```

Скачать и обработать все данные за период с 1998 по 2012 год:

```
python get_wfa.py 1998 2012
```
