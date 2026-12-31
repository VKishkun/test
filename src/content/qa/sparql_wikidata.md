---
title: 'SPARQL на примерах Wikidata'
created: 2016-11-07
authors:
  - name: 'd1g'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=18979'
forumThread: 21683
---

SPARQL — это язык запросов к данным, основанных на модели "субъект-предикат-объект" (примечание: "объект" часто заменяется на "значение", особенно в случае количественных предикатов) (в терминах Wikidata элемент-[свойство-значения](https://www.wikidata.org/wiki/Help:Statements/ru), item-property-values). Wikidata — открытый проект, потенциально интересный в гео-проектах и доступный в виде публичной SPARQL-точки

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Инструментарий запросов](#Инструментарий_запросов)
  - [1.1 query.wikidata.org](#query.wikidata.org)
- [2 Wikidata](#Wikidata)
  - [2.1 Свойства Wikidata](#Свойства_Wikidata)
  - [2.2 Географические свойства в Wikidata](#Географические_свойства_в_Wikidata)
  - [2.3 Российские свойства в Wikidata](#Российские_свойства_в_Wikidata)
  - [2.4 Географические элементы в Wikidata](#Географические_элементы_в_Wikidata)
- [3 Wikidata Blazegraph](#Wikidata_Blazegraph)
- [4 Элементы SPARQL-запросов](#Элементы_SPARQL-запросов)
  - [4.1 Города в России с телефонными кодами](#Города_в_России_с_телефонными_кодами)
  - [4.2 Объекты-побратимы всех российских объектов и их страны](#Объекты-побратимы_всех_российских_объектов_и_их_страны)
  - [4.3 Существующие страны и их столицы](#Существующие_страны_и_их_столицы)
  - [4.4 Города примерно с таким же населением, как Пермь](#Города_примерно_с_таким_же_населением,_как_Пермь)
  - [4.5 Ранжирование городов по населению](#Ранжирование_городов_по_населению)
  - [4.6 Бывшие столицы государств](#Бывшие_столицы_государств)
  - [4.7 Города, которые соединяются Транссибирской магистралью или Трансмонгольской железной дорогой](#Города,_которые_соединяются_Транссибирской_магистралью_или_Трансмонгольской_железной_дорогой)
- [5 Wikidata-префиксы](#Wikidata-префиксы)
  - [5.1 Квалификаторы (qualifier)](<#Квалификаторы_(qualifier)>)
  - [5.2 Ранг (rank)](<#Ранг_(rank)>)
- [6 Примеры запросов](#Примеры_запросов)
- [7 Альтернативы SPARQL у Wikidata](#Альтернативы_SPARQL_у_Wikidata)
- [8 Источники](#Источники)
- [9 Внешние ссылки](#Внешние_ссылки)

## <a id="Инструментарий_запросов"></a>Инструментарий запросов

Запросы к Wikidata можно составлять с помощью различных SPARQL-клиентов. Ключевая особенность Wikidata — это общедоступная и публичная точка доступа SPARQL, включающая в том числе простой [веб-интерфейс](https://query.wikidata.org).

### <a id="query.wikidata.org"></a>query.wikidata.org

У сервиса query.wikidata.org есть целое руководство на английском языке <https://www.mediawiki.org/wiki/Wikidata_query_service/User_Manual> и репозиторий для разработчиков <https://github.com/wikimedia/wikidata-query-rdf>.

Обратите внимание, что результаты запросов можно скачать в формате CSV — хорошее подспорье для более серьёзной работы при помощи других инструментов.

В таблице результатов (в нижней части экрана) можно отфильтровать результаты, используя поиск по всем полям сразу (например, можно попробовать найти "Moscow").

## <a id="Wikidata"></a>Wikidata

Для помощи по терминологии и модели Wikidata можно посмотреть сюда: [Викиданные:Глоссарий](https://www.wikidata.org/wiki/Wikidata:Glossary/ru).

Структуру *элемента* (item) и *свойства* (property) можно найти на англоязычной странице [Wikibase/DataModel/Primer](https://www.mediawiki.org/wiki/Wikibase/DataModel/Primer).

- *Множественные значения*
- *Отсутствующие значения* (известно, что значения не может быть) эквивалентны тегам ключ=no из OpenStreetMap - описаны на странице *[Help:Утверждения](https://www.wikidata.org/wiki/Help:Statements/ru)*
- *Значение не определено* (известно, что значение есть, но не известно какое) - описаны на той же странице

[Диаграмма русскоязычной терминологии утверждений в Викиданных](https://commons.wikimedia.org/wiki/File:Wikidata_statement_ru.svg)

### <a id="Свойства_Wikidata"></a>Свойства Wikidata

Полный перечень свойств: [Wikidata:List_of_properties](https://www.wikidata.org/wiki/Wikidata:List_of_properties)

Отчёт количества использований каждого свойства - [Wikidata:Database_reports/List_of_properties/all](https://www.wikidata.org/wiki/Wikidata:Database_reports/List_of_properties/all)

- дата прекращения существования - <https://www.wikidata.org/wiki/Property:P576>
- дата окончания - <https://www.wikidata.org/wiki/Property:P582>

### <a id="Географические_свойства_в_Wikidata"></a>Географические свойства в Wikidata

Полный перечень: [Wikidata:List_of_properties/Geographical_feature](https://www.wikidata.org/wiki/Special:MyLanguage/Wikidata:List_of_properties/Geographical_feature)

<dl><dd>Принадлежность стране - <a rel="nofollow" class="external free" href="https://www.wikidata.org/wiki/Property:P17">https://www.wikidata.org/wiki/Property:P17</a></dd>
<dd>Принадлежность админ делению - <a rel="nofollow" class="external free" href="https://www.wikidata.org/wiki/Property:P131">https://www.wikidata.org/wiki/Property:P131</a></dd>
<dd>Координаты (точка) - <a rel="nofollow" class="external free" href="https://www.wikidata.org/wiki/Property:P625">https://www.wikidata.org/wiki/Property:P625</a> (при выборке этого свойства появляется возможность представить результаты на карте в нижней части экрана)</dd></dl>

<dl><dd>Численность населения - <a rel="nofollow" class="external free" href="https://www.wikidata.org/wiki/Property:P1082">https://www.wikidata.org/wiki/Property:P1082</a></dd></dl>

<dl><dd>ID отношения из OpenStreetMap - <a rel="nofollow" class="external free" href="https://www.wikidata.org/wiki/Property:P402">https://www.wikidata.org/wiki/Property:P402</a></dd>
<dd>Столица - <a rel="nofollow" class="external free" href="https://www.wikidata.org/wiki/Property:P36">https://www.wikidata.org/wiki/Property:P36</a></dd>
<dd>Город-побратим - <a rel="nofollow" class="external free" href="https://www.wikidata.org/wiki/Property:P190">https://www.wikidata.org/wiki/Property:P190</a></dd></dl>

<dl><dd>Относительная высота <a rel="nofollow" class="external free" href="https://www.wikidata.org/wiki/Property:P2660">https://www.wikidata.org/wiki/Property:P2660</a></dd>
<dd>Официальный язык - <a rel="nofollow" class="external free" href="https://www.wikidata.org/wiki/Property:P37">https://www.wikidata.org/wiki/Property:P37</a></dd></dl>

### <a id="Российские_свойства_в_Wikidata"></a>Российские свойства в Wikidata

- код ОКАТО <https://www.wikidata.org/wiki/Property:P721>
- код ОКТМО <https://www.wikidata.org/wiki/Property:P764>
- Портал «Герои страны» ID <https://www.wikidata.org/wiki/Property:P2943>

### <a id="Географические_элементы_в_Wikidata"></a>Географические элементы в Wikidata

- континент - <https://www.wikidata.org/wiki/Q5107>
- суверенное государство - <https://www.wikidata.org/wiki/Q3624078>
- историческое государство - <https://www.wikidata.org/wiki/Q3024240>
- город - <https://www.wikidata.org/wiki/Q515>

- Северный полюс - <https://www.wikidata.org/wiki/Q934>
- Южный полюс - <https://www.wikidata.org/wiki/Q933>

- гора - <https://www.wikidata.org/wiki/Q8502>

## <a id="Wikidata_Blazegraph"></a>Wikidata Blazegraph

Blazegraph — расширение от Wikidata к [Blazegraph](https://www.blazegraph.com/), чтобы сделать запросы к Wikibase более эффективными. Имеет лицензию GPLv2.

- Функция [geof:distance](https://github.com/wikimedia/wikidata-query-rdf/blob/master/blazegraph/src/main/java/org/wikidata/query/rdf/blazegraph/constraints/WikibaseDistanceBOp.java) возвращает минимальное расстояние между двумя точками.

## <a id="Элементы_SPARQL-запросов"></a>Элементы SPARQL-запросов

Т.к. исходные данные представляют граф (элемент-свойство-значения) и его модификации (в Wikidata: квалификаторы, ссылки и др.), то большинство SPARQL-запросов строятся вокруг поиска *паттернов в графе*<sup id="cite_ref-1" class="reference"><a href="#cite_note-1">&#91;1&#93;</a></sup>, зачастую нескольких.

### <a id="Города_в_России_с_телефонными_кодами"></a>Города в России с телефонными кодами

Самый простой пример.

- 1 строка: SELECT запросы<sup id="cite_ref-2" class="reference"><a href="#cite_note-2">&#91;2&#93;</a></sup> выбирают данные или их часть
- 2 строка: выбираем субъекты (?item), у которых явно указано, что они в стране - *Россия* (Q159)
- 3 строка: выбираем субъекты (?item), у которых явно указано, что они суть - *города* (Q515)
- 4-6 строка: т.к. значения предиката "ID отношения из OpenStreetMap" P402 могут быть просто не заполнены у отдельных объектов, такие объекты будут исключены из результатов. Это не совсем интуитивно понятно для людей, привыкших к SQL-запросам (где NULL-значения возвращаются в большинстве случаев). В SPARQL *необязательные значения*<sup id="cite_ref-3" class="reference"><a href="#cite_note-3">&#91;3&#93;</a></sup> нужно включать в результаты вручную.
- 7 строка: выбираем все возможные субъекты и объекты у предиката P473 (код города). Примечание о части "?localdialingcode": в Wikidata у [Москвы](https://www.wikidata.org/wiki/Q649) указано сразу два объекта "495" и "499" у предиката P473, поэтому вернутся 2 результата, а не один. В SQL пришлось бы писать JOIN на ровном месте, а в SPARQL его нет вообще.

[Открыть на query.wikidata.org](http://tinyurl.com/qdwezf5)

```sql
SELECT ?item ?relationid ?itemLabel ?countrydialingcode ?localdialingcode WHERE {
  ?item wdt:P17 wd:Q159.
  ?item wdt:P31 wd:Q515.
  OPTIONAL {
    ?item wdt:P402 ?relationid.
  }
  ?item wdt:P473 ?localdialingcode.
  wd:Q159 wdt:P474 ?countrydialingcode.
  SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
}
```

### <a id="Объекты-побратимы_всех_российских_объектов_и_их_страны"></a>Объекты-побратимы всех российских объектов и их страны

Этот пример призван показать всю простоту JOIN-ов в SPARQL.

Для подходящего *первичного ключа* (в реляционных терминах) было достаточно найти только сам предикат (город-побратим).

Более того, в отличие от реляционных подходов, мы избавлены от вопросов: "в какой именно таблице хранятся города", "в какой таблице хранится информация о побратимстве". Сложность отличий нормальных форм не сбрасывается сразу на пользователя на уровне языка запросов. Необходимость в тщательном дизайне баз данных (таблиц и отношений) тоже уменьшается (по сравнению с табличным подходом и SQL).

Составители SPARQL-запросов просто исследуют данные запросами, а не думают постоянно, где именно эти данные расположены и как именно они связаны между собой.

- Строка 2: [Академический район](https://www.wikidata.org/wiki/Q2366010) будет выбран как находящийся в России.
- Строка 4: [Мелитополь](https://www.wikidata.org/wiki/Q33349) (Украина) будет выбран как побратим Академического района.
- Строка 7: Исключаем исторические страны у городов-побратимов в результатах

[Открыть на query.wikidata.org](https://query.wikidata.org/#SELECT%20DISTINCT%20%3FwikidataCity%20%3FrussianPlace%20%3Fcountry%20WHERE%20%7B%0A%20%20%3FrussianPlace%20wdt%3AP17%20wd%3AQ159%20.%0A%20%20%0A%20%20%3FrussianPlace%20wdt%3AP190%20%3FwikidataCity%20.%0A%20%20%3FwikidataCity%20wdt%3AP17%20%3Fcountry%20.%0A%20%20%0A%20%20FILTER%20NOT%20EXISTS%20%7B%3Fcountry%20wdt%3AP31%20wd%3AQ3024240%7D%0A%7D%0AORDER%20BY%20%3FrussianPlace%20%3Fcountry)

```sql
SELECT DISTINCT ?wikidataCity ?russianPlace ?country WHERE {
  ?russianPlace wdt:P17 wd:Q159 .

  ?russianPlace wdt:P190 ?wikidataCity .
  ?wikidataCity wdt:P17 ?country .

  FILTER NOT EXISTS {?country wdt:P31 wd:Q3024240}
}
ORDER BY ?russianPlace ?country
```

### <a id="Существующие_страны_и_их_столицы"></a>Существующие страны и их столицы

В отличие от OpenStreetMap, Wikidata не ограничен "существующими прямо сейчас" объектами. Это можно использовать как хороший пример исключения из результатов.

- 5 строка: исключаем<sup id="cite_ref-4" class="reference"><a href="#cite_note-4">&#91;4&#93;</a></sup> те страны, которые - исторические
- 10 строка: результаты упорядочены<sup id="cite_ref-5" class="reference"><a href="#cite_note-5">&#91;5&#93;</a></sup> по названиям на русском или английском языках.

[Открыть на query.wikidata.org](https://query.wikidata.org/#SELECT%20DISTINCT%20%3Fcountry%20%3FcountryLabel%20%3Fcapital%20%3FcapitalLabel%0AWHERE%0A%7B%0A%20%20%3Fcountry%20wdt%3AP31%20wd%3AQ3624078%20.%0A%20%20FILTER%20NOT%20EXISTS%20%7B%3Fcountry%20wdt%3AP31%20wd%3AQ3024240%7D%0A%20%20OPTIONAL%20%7B%20%3Fcountry%20wdt%3AP36%20%3Fcapital%20%7D%20.%0A%0A%20%20SERVICE%20wikibase%3Alabel%20%7B%20bd%3AserviceParam%20wikibase%3Alanguage%20%22ru%22%2C%20%22en%22%20%7D%0A%7D%0AORDER%20BY%20%3FcountryLabel)

```sql
SELECT DISTINCT ?country ?countryLabel ?capital ?capitalLabel
WHERE
{
  ?country wdt:P31 wd:Q3624078 .
  FILTER NOT EXISTS {?country wdt:P31 wd:Q3024240}
  OPTIONAL { ?country wdt:P36 ?capital } .

  SERVICE wikibase:label { bd:serviceParam wikibase:language "ru", "en" }
}
ORDER BY ?countryLabel
```

### <a id="Города_примерно_с_таким_же_населением,_как_Пермь"></a>Города примерно с таким же населением, как Пермь

Города, отличающиеся от [Перми](https://www.wikidata.org/wiki/Q915) менее чем на 1000 человек по численности населения.

- 6 строка: abs<sup id="cite_ref-6" class="reference"><a href="#cite_note-6">&#91;6&#93;</a></sup> это одна из множества возможных *функций на числах* в *тестовых выражениях* и *фильтрах*<sup id="cite_ref-7" class="reference"><a href="#cite_note-7">&#91;7&#93;</a></sup>

[Открыть на query.wikidata.org](https://query.wikidata.org/#%23defaultView%3AMap%0ASELECT%20DISTINCT%20%3Fcity%20%3FcityLabel%20%3Fpopulatie2%20%3Fcoor%20WHERE%20%7B%0A%20%20wd%3AQ915%20wdt%3AP1082%20%3Fpopulatie%20.%0A%20%20%3Fcity%20wdt%3AP1082%20%3Fpopulatie2%20.%0A%20%20%3Fcity%20wdt%3AP625%20%3Fcoor%20.%0A%20%20FILTER%20%28abs%28%3Fpopulatie%20-%20%3Fpopulatie2%29%20%3C%201000%29%0A%20%20SERVICE%20wikibase%3Alabel%20%7B%20bd%3AserviceParam%20wikibase%3Alanguage%20%22ru%2Cen%22%20%7D%0A%7D)

```sql
#defaultView:Map
SELECT DISTINCT ?city ?cityLabel ?populatie2 ?coor WHERE {
  wd:Q915 wdt:P1082 ?populatie .
  ?city wdt:P1082 ?populatie2 .
  ?city wdt:P625 ?coor .
  FILTER (abs(?populatie - ?populatie2) < 1000)
  SERVICE wikibase:label { bd:serviceParam wikibase:language "ru,en" }
}
```

### <a id="Ранжирование_городов_по_населению"></a>Ранжирование городов по населению

- Строка 10-17: BIND-конструкция<sup id="cite_ref-8" class="reference"><a href="#cite_note-8">&#91;8&#93;</a></sup> позволяет создать переменную и присвоить ей значение. В данном примере мы использовали другую переменную (?population), чтобы создать новую (?layer)
- Строка 11: первый из 5 вложенных в "хвостовую часть" IF (условие, значение при истине, значение при не истине)

[Открыть на query.wikidata.org](https://query.wikidata.org/#%23defaultView%3AMap%0ASELECT%20DISTINCT%20%3Fcity%20%3FcityLabel%20%3Fpopulation%20%3Flayer%20%3Fcoordinates%20WHERE%20%7B%0A%20%20%3Fcity%20wdt%3AP17%20wd%3AQ159.%0A%20%20%3Fcity%20wdt%3AP31%20wd%3AQ515.%0A%0A%20%20OPTIONAL%20%7B%20%3Fcity%20wdt%3AP1082%20%3Fpopulation.%20%7D%0A%20%20%0A%20%20%3Fcity%20wdt%3AP625%20%3Fcoordinates.%0A%20%20%0A%20%20BIND%28%0A%20%20%20%20IF%28%3Fpopulation%20%3C%20500%2C%20%22500%22%2C%0A%20%20%20%20IF%28%3Fpopulation%20%3C%2010000%2C%20%2210K%22%2C%0A%20%20%20%20IF%28%3Fpopulation%20%3C%20100000%2C%20%22100K%22%2C%0A%20%20%20%20IF%28%3Fpopulation%20%3C%201000000%2C%20%221M%22%2C%0A%20%20%20%20IF%28%3Fpopulation%20%3C%2010000000%2C%20%2210M%22%2C%0A%20%20%20%20%22%3E20M%22%29%29%29%29%29%0A%20%20%20%20AS%20%3Flayer%29.%0A%0A%20%20SERVICE%20wikibase%3Alabel%20%7B%20bd%3AserviceParam%20wikibase%3Alanguage%20%22ru%2Cen%22%20%7D%0A%7D%0AORDER%20BY%20%0ADESC%28%3Fpopulation%29)

```sql
#defaultView:Map
SELECT DISTINCT ?city ?cityLabel ?population ?layer ?coordinates WHERE {
  ?city wdt:P17 wd:Q159.
  ?city wdt:P31 wd:Q515.

  OPTIONAL { ?city wdt:P1082 ?population. }

  ?city wdt:P625 ?coordinates.

  BIND(
    IF(?population < 500, "500",
    IF(?population < 10000, "10K",
    IF(?population < 100000, "100K",
    IF(?population < 1000000, "1M",
    IF(?population < 10000000, "10M",
    ">20M")))))
    AS ?layer).

  SERVICE wikibase:label { bd:serviceParam wikibase:language "ru,en" }
}
ORDER BY
DESC(?population)
```

### <a id="Бывшие_столицы_государств"></a>Бывшие столицы государств

[Открыть на query.wikidata.org](https://query.wikidata.org/#%23defaultView%3AMap%0ASELECT%20DISTINCT%20%3Fcountry%20%3FcountryLabel%20%3Fcapital%20%3FcapitalLabel%20%3Fcoordinates%20%3Fended%0AWHERE%0A%7B%0A%20%20%3Fcountry%20p%3AP36%20%3Fstat.%0A%20%20%3Fstat%20ps%3AP36%20%3Fcapital.%0A%20%20%3Fcapital%20wdt%3AP625%20%3Fcoordinates.%0A%20%20OPTIONAL%20%7B%0A%20%20%20%20%3Fcountry%20wdt%3AP582%7Cwdt%3AP576%20%3Fended.%0A%20%20%7D%0A%20%20OPTIONAL%20%7B%0A%20%20%20%20%3Fcapital%20wdt%3AP582%7Cwdt%3AP576%20%3Fended.%0A%20%20%7D%0A%20%20OPTIONAL%20%7B%0A%20%20%20%20%3Fstat%20pq%3AP582%20%3Fended.%0A%20%20%7D%0A%20%20FILTER%28BOUND%28%3Fended%29%29.%0A%20%20SERVICE%20wikibase%3Alabel%20%7B%20bd%3AserviceParam%20wikibase%3Alanguage%20%22ru%2Cen%22.%20%7D%0A%7D)

```sql
#defaultView:Map
SELECT DISTINCT ?country ?countryLabel ?capital ?capitalLabel ?coordinates ?ended
WHERE
{
  ?country p:P36 ?stat.
  ?stat ps:P36 ?capital.
  ?capital wdt:P625 ?coordinates.
  OPTIONAL {
    ?country wdt:P582|wdt:P576 ?ended.
  }
  OPTIONAL {
    ?capital wdt:P582|wdt:P576 ?ended.
  }
  OPTIONAL {
    ?stat pq:P582 ?ended.
  }
  FILTER(BOUND(?ended)).
  SERVICE wikibase:label { bd:serviceParam wikibase:language "ru,en". }
}
```

### <a id="Города,_которые_соединяются_Транссибирской_магистралью_или_Трансмонгольской_железной_дорогой"></a>Города, которые соединяются Транссибирской магистралью или Трансмонгольской железной дорогой

- 5 строка: конструкция VALUES<sup id="cite_ref-9" class="reference"><a href="#cite_note-9">&#91;9&#93;</a></sup> используется чтобы вручную указать значения у отдельных элементов

[Открыть на query.wikidata.org](https://query.wikidata.org/#%23defaultView%3AMap%0ASELECT%20%3Fcity%20%3FcityLabel%20%3Fcoordinates%0AWHERE%0A%7B%0A%20%20%20VALUES%20%3Fhighway%20%7B%20wd%3AQ559037%20wd%3AQ58767%20%7D%20%0A%20%20%20%3Fhighway%20wdt%3AP2789%20%3Fcity%20.%0A%20%20%20%20%3Fcity%20wdt%3AP625%20%3Fcoordinates%20.%0A%20%20%20SERVICE%20wikibase%3Alabel%20%7B%20bd%3AserviceParam%20wikibase%3Alanguage%20%22ru%2Cen%22.%20%7D%0A%7D)

```sql
#defaultView:Map
SELECT ?city ?cityLabel ?coordinates
WHERE
{
   VALUES ?highway { wd:Q559037 wd:Q58767 }
   ?highway wdt:P2789 ?city .
    ?city wdt:P625 ?coordinates .
   SERVICE wikibase:label { bd:serviceParam wikibase:language "ru,en". }
}
```

## <a id="Wikidata-префиксы"></a>Wikidata-префиксы

[Полный список префиксов](https://www.mediawiki.org/wiki/Wikibase/Indexing/RDF_Dump_Format#Full_list_of_prefixes).

### <a id="Квалификаторы_(qualifier)"></a>Квалификаторы (qualifier)

Если открыть [Пермь](https://www.wikidata.org/wiki/Q915), то там указанно множество значений у численности населения (P1082), причём все значения — одного ранга (нормальный).

У некоторых из значений численности населения указаны [квалификаторы](https://www.wikidata.org/wiki/Help:Qualifiers/ru) (qualifier) P585 (момент времени) и P459 (метод определения).

- 2 строка: будут выбраны все 43 высказывания у элемента Q915 и свойства P1082
- 3 строка: выбираем их значения
- 4-5 строка: выбираем нужные квалификаторы.

[Открыть на query.wikidata.org](https://query.wikidata.org/#SELECT%20%3Fvalue%20%3Fqualifier%20%3Fwikidataid%20WHERE%20%7B%0A%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20wd%3AQ915%20p%3AP1082%20%3Fstatements%20%20%20%20%20%20%20%20%20%20%20.%0A%20%20%20%20%20%20%20%20%20%20%20%20%3Fstatements%20ps%3AP1082%20%3Fvalue%20%20%20%20%20%20.%0A%20%20%20%20%20%20%20%20%20%20%20%20%3Fstatements%20pq%3AP585%20%20%3Fqualifier%20%20.%0A%20OPTIONAL%20%7B%20%3Fstatements%20pq%3AP459%20%20%3Fwikidataid%20.%20%7D%0A%7D)

```sql
SELECT ?val ?qualifier ?wikidataid WHERE {
                 wd:Q915 p:P1082 ?statements           .
            ?statements ps:P1082 ?val      .
            ?statements pq:P585  ?qualifier  .
 OPTIONAL { ?statements pq:P459  ?wikidataid . }
}
```

### <a id="Ранг_(rank)"></a>Ранг (rank)

Показать все страны, относящиеся (и относившиеся ранее) к Перми, и их [ранги](https://www.wikidata.org/wiki/Help:Ranking/ru).

[Открыть на query.wikidata.org](https://query.wikidata.org/#SELECT%20DISTINCT%20%3FdoLabel%20%3Fdo%20%3Frank%20WHERE%20%7B%0A%23%20%20VALUES%20%3Frank%20%7B%20wikibase%3ADeprecatedRank%20wikibase%3ANormalRank%20wikibase%3APreferredRank%20%7D%0A%20%20%20%20wd%3AQ915%20%20%20%20%20%20%20p%3AP17%20%3Fvalue.%0A%20%20%20%20%3Fvalue%20%20%20%20%20%20%20ps%3AP17%20%3Fdo%20.%0A%20%20%20%20%3Fvalue%20wikibase%3Arank%20%3Frank%20.%0A%20%20%0A%20%20%20SERVICE%20wikibase%3Alabel%20%7B%0A%20%20%20%20%20bd%3AserviceParam%20wikibase%3Alanguage%20%22ru%22%20.%0A%20%20%20%7D%0A%7D)

```sql
SELECT DISTINCT ?doLabel ?do ?rank WHERE {
#  VALUES ?rank { wikibase:DeprecatedRank wikibase:NormalRank wikibase:PreferredRank }
    wd:Q915       p:P17 ?value.
    ?value       ps:P17 ?do .
    ?value wikibase:rank ?rank .

   SERVICE wikibase:label {
     bd:serviceParam wikibase:language "ru" .
   }
}
```

## <a id="Примеры_запросов"></a>Примеры запросов

Часть [примеров](https://www.wikidata.org/wiki/Wikidata:SPARQL_query_service/queries/examples):

- [Все континенты из Wikidata, отсортированные по убыванию их Wikidata идентификатора](https://query.wikidata.org/#SELECT%20%3Fcontinent%20%3FcontinentLabel%0AWHERE%0A%7B%0A%20%20%3Fcontinent%20wdt%3AP31%20wd%3AQ5107.%0A%20%20SERVICE%20wikibase%3Alabel%20%7B%20bd%3AserviceParam%20wikibase%3Alanguage%20%22ru%22.%20%7D%0A%7D%0AORDER%20BY%20xsd%3Ainteger%28SUBSTR%28STR%28%3Fcontinent%29%2CSTRLEN%28%22http%3A%2F%2Fwww.wikidata.org%2Fentity%2FQ%22%29%2B1%29%29)
- [Объекты в более чем 3000 км от южного полюса, но всё ещё относящиеся к Антарктике](https://query.wikidata.org/#%23defaultView%3AMap%0ASELECT%20%3Fplace%20%3FplaceLabel%20%3Flocation%20WHERE%20%7B%0A%20%20wd%3AQ933%20wdt%3AP625%20%3FsouthPole.%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%23%20coordinates%20of%20south%20pole%0A%20%20%3Fplace%20wdt%3AP30%20wd%3AQ51%3B%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%20%23%20continent%3A%20antarctica%0A%20%20%20%20%20%20%20%20%20wdt%3AP625%20%3Flocation.%0A%20%20FILTER%28geof%3Adistance%28%3Flocation%2C%20%3FsouthPole%29%20%3E%203000%29.%20%23%20over%203000%3Fkm%20away%20from%20south%20pole%0A%20%20SERVICE%20wikibase%3Alabel%20%7B%20bd%3AserviceParam%20wikibase%3Alanguage%20%22ru%22.%20%7D%0A%7D)
- [Страны по убыванию населения](https://query.wikidata.org/#SELECT%20DISTINCT%20%3FcountryLabel%20%3Fpopulation%0A%7B%0A%20%20%3Fcountry%20wdt%3AP31%20wd%3AQ6256%20%3B%0A%20%20%20%20%20%20%20%20%20%20%20wdt%3AP1082%20%3Fpopulation%20.%0A%20%20SERVICE%20wikibase%3Alabel%20%7B%20bd%3AserviceParam%20wikibase%3Alanguage%20%22ru%22%20%7D%0A%7D%0AGROUP%20BY%20%3Fpopulation%20%3FcountryLabel%0AORDER%20BY%20DESC%28%3Fpopulation%29)
- [Самый населённый город в каждой стране](https://query.wikidata.org/#%23defaultView%3AMap%0ASELECT%20DISTINCT%20%3Fcity%20%3FcityLabel%20%3Fpopulation%20%3Fcountry%20%3FcountryLabel%20%3Floc%20WHERE%20%7B%0A%09%7B%0A%09%09SELECT%20%28MAX%28%3Fpopulation%29%20AS%20%3Fpopulation%29%20%3Fcountry%20WHERE%20%7B%0A%09%09%09%3Fcity%20wdt%3AP31%2Fwdt%3AP279%2a%20wd%3AQ515%20.%0A%09%09%09%3Fcity%20wdt%3AP1082%20%3Fpopulation%20.%0A%09%09%09%3Fcity%20wdt%3AP17%20%3Fcountry%20.%0A%09%09%7D%0A%09%09GROUP%20BY%20%3Fcountry%0A%09%09ORDER%20BY%20DESC%28%3Fpopulation%29%0A%09%7D%0A%09%3Fcity%20wdt%3AP31%2Fwdt%3AP279%2a%20wd%3AQ515%20.%0A%09%3Fcity%20wdt%3AP1082%20%3Fpopulation%20.%0A%09%3Fcity%20wdt%3AP17%20%3Fcountry%20.%0A%09%3Fcity%20wdt%3AP625%20%3Floc%20.%0A%09SERVICE%20wikibase%3Alabel%20%7B%0A%09%09bd%3AserviceParam%20wikibase%3Alanguage%20%22ru%22%20.%0A%09%7D%0A%7D)
- [Количество записей о людях в Викиданных на каждый миллион населения в данной стране](https://query.wikidata.org/#SELECT%0A%09%3Fcountry%20%3FcountryLabel%0A%09%3FwikiPersons%0A%09%3Fpopulation%0A%09%28ROUND%28%3FwikiPersons%2F%3Fpopulation%2a1000000%29%20AS%20%3FwikiPersonsPerM%29%0AWHERE%0A%7B%0A%09%7B%20SELECT%20%3Fcountry%20%28count%28%2a%29%20as%20%3FwikiPersons%29%20WHERE%20%7B%0A%09%09%7BSELECT%20DISTINCT%20%3Fperson%20%3Fcountry%20WHERE%20%7B%0A%09%09%09%3Fcountry%20wdt%3AP31%20wd%3AQ185441%20.%0A%09%09%09%23%20BIND%28%20wd%3AQ30%20AS%20%3Fcountry%20%29%20%23%20use%20instead%20of%20previous%20line%20to%20check%20individual%20countries%0A%09%09%09%3Fperson%20wdt%3AP31%20wd%3AQ5%20.%0A%09%09%09%3Fperson%20wdt%3AP27%20%3Fcountry%20.%0A%09%09%09FILTER%20NOT%20EXISTS%7B%20%3Fperson%20wdt%3AP570%20%3Fdate%20%7D%20%23%20only%20count%20living%20people%0A%09%09%7D%20%7D%0A%09%7D%20GROUP%20BY%20%3Fcountry%20%20%7D%0A%09%3Fcountry%20wdt%3AP1082%20%3Fpopulation%0A%09SERVICE%20wikibase%3Alabel%20%7B%20bd%3AserviceParam%20wikibase%3Alanguage%20%22ru%22%20%7D%0A%7D%0AORDER%20BY%20DESC%28%3FwikiPersonsPerM%29)

Более сложные примеры: <https://bitbucket.org/sulab/wikidatasparqlexamples>

## <a id="Альтернативы_SPARQL_у_Wikidata"></a>Альтернативы SPARQL у Wikidata

Нужно отметить, что SPARQL подразумевает только запросы на чтение. Часть языка на обновление, добавление и удаление данных — [SPARQL 1.1 Update](https://www.w3.org/TR/2013/REC-sparql11-update-20130321/) — в данной статье не рассматривалась.

Для доступа на запись вам необходимо ознакомиться с короткой [процедурой регистрации ботов](https://www.wikidata.org/wiki/Wikidata:Bots) и [отправить заявку участника-ботовода](https://www.wikidata.org/wiki/Wikidata:Requests_for_permissions/Bot).

1. [wikidata-cli](https://www.npmjs.com/package/wikidata-cli)
2. [wikidata-sdk](https://github.com/maxlath/wikidata-sdk)
3. Wikidata API. Заявления у Q915: [в JSON](https://www.wikidata.org/w/api.php?action=wbgetentities&amp;format=json&amp;ids=Q915) или [в XML](https://www.wikidata.org/w/api.php?action=wbgetentities&amp;format=xml&amp;ids=Q915)
4. [pywikidata](https://github.com/jcreus/pywikidata) - проект для доступа и на чтение и запись к элементам Wikidata. [руководство по созданию ботов](https://www.wikidata.org/wiki/Wikidata:Creating_a_bot) и [примеры скриптов миграции данных из Википедии и Wikidata](https://www.mediawiki.org/wiki/Manual:Pywikibot/Scripts#Wikidata).

## <a id="Источники"></a>Источники

<div class="mw-references-wrap"><ol class="references">
<li id="cite_note-1"><span class="mw-cite-backlink"><a href="#cite_ref-1">↑</a></span> <span class="reference-text"><a rel="nofollow" class="external free" href="https://www.w3.org/TR/sparql11-query/#GraphPattern">https://www.w3.org/TR/sparql11-query/#GraphPattern</a></span>
</li>
<li id="cite_note-2"><span class="mw-cite-backlink"><a href="#cite_ref-2">↑</a></span> <span class="reference-text"><a rel="nofollow" class="external free" href="https://www.w3.org/TR/sparql11-query/#QueryForms">https://www.w3.org/TR/sparql11-query/#QueryForms</a></span>
</li>
<li id="cite_note-3"><span class="mw-cite-backlink"><a href="#cite_ref-3">↑</a></span> <span class="reference-text"><a rel="nofollow" class="external free" href="https://www.w3.org/TR/sparql11-query/#optionals">https://www.w3.org/TR/sparql11-query/#optionals</a></span>
</li>
<li id="cite_note-4"><span class="mw-cite-backlink"><a href="#cite_ref-4">↑</a></span> <span class="reference-text"><a rel="nofollow" class="external free" href="https://www.w3.org/TR/sparql11-query/#negation">https://www.w3.org/TR/sparql11-query/#negation</a></span>
</li>
<li id="cite_note-5"><span class="mw-cite-backlink"><a href="#cite_ref-5">↑</a></span> <span class="reference-text"><a rel="nofollow" class="external free" href="https://www.w3.org/TR/sparql11-query/#solutionModifiers">https://www.w3.org/TR/sparql11-query/#solutionModifiers</a></span>
</li>
<li id="cite_note-6"><span class="mw-cite-backlink"><a href="#cite_ref-6">↑</a></span> <span class="reference-text"><a rel="nofollow" class="external free" href="https://www.w3.org/TR/sparql11-query/#func-abs">https://www.w3.org/TR/sparql11-query/#func-abs</a></span>
</li>
<li id="cite_note-7"><span class="mw-cite-backlink"><a href="#cite_ref-7">↑</a></span> <span class="reference-text"><a rel="nofollow" class="external free" href="https://www.w3.org/TR/sparql11-query/#expressions">https://www.w3.org/TR/sparql11-query/#expressions</a></span>
</li>
<li id="cite_note-8"><span class="mw-cite-backlink"><a href="#cite_ref-8">↑</a></span> <span class="reference-text"><a rel="nofollow" class="external free" href="https://www.w3.org/TR/sparql11-query/#assignment">https://www.w3.org/TR/sparql11-query/#assignment</a></span>
</li>
<li id="cite_note-9"><span class="mw-cite-backlink"><a href="#cite_ref-9">↑</a></span> <span class="reference-text"><a rel="nofollow" class="external free" href="https://www.w3.org/TR/sparql11-query/#inline-data">https://www.w3.org/TR/sparql11-query/#inline-data</a></span>
</li>
</ol></div>

## <a id="Внешние_ссылки"></a>Внешние ссылки

- [Справочный портал Wikidata](https://www.wikidata.org/wiki/Help:Contents/ru)
- [Обучающие материалы OpenLink Software о SPARQL](https://virtuoso.openlinksw.com/tutorials/sparql/) - части [10](https://virtuoso.openlinksw.com/tutorials/sparql/SPARQL_Tutorials_Part_10/SPARQL_Tutorials_Part_10.html) и [11](https://virtuoso.openlinksw.com/tutorials/sparql/SPARQL_Tutorials_Part_11/SPARQL_Tutorials_Part_11.html) покрывают основы GeoSPARQL
