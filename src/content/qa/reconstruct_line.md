---
title: 'ReconstructLine - восстановление линий по точкам в QGIS'
ann: 'Описание инструмента для создания линий по точкам в QGIS'
created: 2015-04-27
authors:
  - name: 'Дмитрий Колесов'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=6597'
forumThread: 19072
---

[ReconstructLine](http://plugins.qgis.org/plugins/reconstruct_line/) - это инструмент для интерактивного создания линейных объектов по точечным.

Вы наверняка сталкивались с инструментом, объединяющим точки в линии. Все такие инструменты работают либо последовательно, т.е. точки объединяются в линии так, как они идут в таблице, либо про атрибутам. Теперь представьте, что вам не важен порядок записей в таблице и атрибутивная информация отсутствует или бесполезна, но что вам все равно нужно объединить точки в линию.

Расширение ReconstructLine умеет восстанавливать линии по точкам, используя **только** их пространственное расположение. Расширение может работать в двух режимах, "восстанавливая" единую линию или несколько линий. Поскольку восстановление - это сложный алгоритм, ReconstructLine работает только интерактивно. Процесс восстановления может занять значительное время, если точек много.

ReconstructLine плохо подходит для облаков точек.

Реальный пример применения - у вас есть несколько треков снятых в разное время, возможно разными людьми и представляющих один и тот же линейный объект. Их все необходимо объединить в единый объект. Подобная задача часто возникает при съемке протяженных объектов - линий электропередач, трубопроводов и т.п.

<table bgcolor="Lightblue">
<tbody><tr>
<td>Создано в
</td>
<td><a href="http://nextgis.ru" rel="nofollow"><img alt="Nextgis.png" src="/images/wiki/_shared/Nextgis.png" decoding="async" width="100" height="33"></a>
</td>
<td>Веб ГИС для вашей организации по доступной цене
</td></tr></tbody></table>

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Замечания по установке](#Замечания_по_установке)
- [2 Алгоритм](#Алгоритм)
  - [2.1 Случай одной линии](#Случай_одной_линии)
  - [2.2 Случай линии с ответвлениями](#Случай_линии_с_ответвлениями)
- [3 Работа с расширением](#Работа_с_расширением)
- [4 Режим одной линии](#Режим_одной_линии)
- [5 Режим восстановления нескольких линий](#Режим_восстановления_нескольких_линий)
- [6 Контакты](#Контакты)
- [7 Ссылки по теме](#Ссылки_по_теме)

### <a id="Замечания_по_установке"></a>Замечания по установке

Расширение доступно из [официального репозитория](http://plugins.qgis.org/plugins/reconstruct_line/).

ReconstructLine находится в разработке и протестирован с QGIS 2.6 и выше. Расширение работает в Windows и Linux (Ubuntu).

Исходный код модуля доступен в ([репозитории](https://github.com/nextgis/ReconstructLine) на Github).

### <a id="Алгоритм"></a>Алгоритм

Модуль предназначен для работы с двумя типами расположения точек:

- Точки образуют единственную линию.
- Точки образуют несколько пересекающихся линий (основная линия и короткие боковые ответвления).

Для каждого из этих случаев точки обрабатываются отдельным алгоритмом. Пользователь может выбрать тот или иной алгоритм, нажав на соответсвующую точку на панели инструментов.

#### <a id="Случай_одной_линии"></a>Случай одной линии

При разработке модуля принималось во внимание то, что точки можно соединить между собой "логичным" образом, если они образуют "видимую глазами" кривую линию. В этом случае задачу можно сформулировать следующим образом:

- Дан набор точек <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle T_{1},T_{2},\dots T_{n}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>T</mi><mrow class="MJX-TeXAtom-ORD"><mn>1</mn></mrow></msub><mo>,</mo><msub><mi>T</mi><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msub><mo>,</mo><mo>…</mo><msub><mi>T</mi><mrow class="MJX-TeXAtom-ORD"><mi>n</mi></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle T&#95;{1},T&#95;{2},&#92;dots T&#95;{n}}</annotation></semantics></math></span><img src="/images/wiki/_math/327a5a69b20f9f1d9d54140b9c63f1bfe571f0d8.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:12.578ex; height:2.509ex;" alt="{\displaystyle T_{1},T_{2},\dots T_{n}}"></span>.
- Дана метрика <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle d(T_{i},T_{j})}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>d</mi><mo stretchy="false">(</mo><msub><mi>T</mi><mrow class="MJX-TeXAtom-ORD"><mi>i</mi></mrow></msub><mo>,</mo><msub><mi>T</mi><mrow class="MJX-TeXAtom-ORD"><mi>j</mi></mrow></msub><mo stretchy="false">)</mo></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle d(T&#95;{i},T&#95;{j})}</annotation></semantics></math></span><img src="/images/wiki/_math/cef1e554954c11e2584307621626c0f2d58c78ff.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -1.005ex; width:8.484ex; height:3.009ex;" alt="{\displaystyle d(T_{i},T_{j})}"></span> -- функция, которая измеряет расстояния между произвольной парой точек. Тогда потенциальной восстановленной кривой (т.е. последовательности точек <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle (T_{i_{1}},T_{i_{2}},...,T_{i_{n}})}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mo stretchy="false">(</mo><msub><mi>T</mi><mrow class="MJX-TeXAtom-ORD"><msub><mi>i</mi><mrow class="MJX-TeXAtom-ORD"><mn>1</mn></mrow></msub></mrow></msub><mo>,</mo><msub><mi>T</mi><mrow class="MJX-TeXAtom-ORD"><msub><mi>i</mi><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msub></mrow></msub><mo>,</mo><mo>.</mo><mo>.</mo><mo>.</mo><mo>,</mo><msub><mi>T</mi><mrow class="MJX-TeXAtom-ORD"><msub><mi>i</mi><mrow class="MJX-TeXAtom-ORD"><mi>n</mi></mrow></msub></mrow></msub><mo stretchy="false">)</mo></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle (T&#95;{i&#95;{1}},T&#95;{i&#95;{2}},...,T&#95;{i&#95;{n}})}</annotation></semantics></math></span><img src="/images/wiki/_math/82425f9845af2bb74222ad9f756e7032d9332c6a.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -1.005ex; width:17.113ex; height:3.009ex;" alt="{\displaystyle (T_{i_{1}},T_{i_{2}},...,T_{i_{n}})}"></span>) можно поставить в соответствие её длину, равную сумме растояний между парами точек, составляющих восстановленную кривую: <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle L=d(T_{i_{1}},T_{i_{2}})+d(T_{i_{2}},T_{i_{3}})+\dots +d(T_{i_{n-1}},T_{i_{n}})}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>L</mi><mo>=</mo><mi>d</mi><mo stretchy="false">(</mo><msub><mi>T</mi><mrow class="MJX-TeXAtom-ORD"><msub><mi>i</mi><mrow class="MJX-TeXAtom-ORD"><mn>1</mn></mrow></msub></mrow></msub><mo>,</mo><msub><mi>T</mi><mrow class="MJX-TeXAtom-ORD"><msub><mi>i</mi><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msub></mrow></msub><mo stretchy="false">)</mo><mo>+</mo><mi>d</mi><mo stretchy="false">(</mo><msub><mi>T</mi><mrow class="MJX-TeXAtom-ORD"><msub><mi>i</mi><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msub></mrow></msub><mo>,</mo><msub><mi>T</mi><mrow class="MJX-TeXAtom-ORD"><msub><mi>i</mi><mrow class="MJX-TeXAtom-ORD"><mn>3</mn></mrow></msub></mrow></msub><mo stretchy="false">)</mo><mo>+</mo><mo>⋯</mo><mo>+</mo><mi>d</mi><mo stretchy="false">(</mo><msub><mi>T</mi><mrow class="MJX-TeXAtom-ORD"><msub><mi>i</mi><mrow class="MJX-TeXAtom-ORD"><mi>n</mi><mo>−</mo><mn>1</mn></mrow></msub></mrow></msub><mo>,</mo><msub><mi>T</mi><mrow class="MJX-TeXAtom-ORD"><msub><mi>i</mi><mrow class="MJX-TeXAtom-ORD"><mi>n</mi></mrow></msub></mrow></msub><mo stretchy="false">)</mo></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle L=d(T&#95;{i&#95;{1}},T&#95;{i&#95;{2}})+d(T&#95;{i&#95;{2}},T&#95;{i&#95;{3}})+&#92;dots +d(T&#95;{i&#95;{n-1}},T&#95;{i&#95;{n}})}</annotation></semantics></math></span><img src="/images/wiki/_math/67534c026e59f371caa493b67587472b1ebf207e.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -1.005ex; width:48.008ex; height:3.009ex;" alt="{\displaystyle L=d(T_{i_{1}},T_{i_{2}})+d(T_{i_{2}},T_{i_{3}})+\dots +d(T_{i_{n-1}},T_{i_{n}})}"></span>.
- Требуется найти среди всех комбинаций <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle (T_{i_{1}},T_{i_{2}},...,T_{i_{n}})}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mo stretchy="false">(</mo><msub><mi>T</mi><mrow class="MJX-TeXAtom-ORD"><msub><mi>i</mi><mrow class="MJX-TeXAtom-ORD"><mn>1</mn></mrow></msub></mrow></msub><mo>,</mo><msub><mi>T</mi><mrow class="MJX-TeXAtom-ORD"><msub><mi>i</mi><mrow class="MJX-TeXAtom-ORD"><mn>2</mn></mrow></msub></mrow></msub><mo>,</mo><mo>.</mo><mo>.</mo><mo>.</mo><mo>,</mo><msub><mi>T</mi><mrow class="MJX-TeXAtom-ORD"><msub><mi>i</mi><mrow class="MJX-TeXAtom-ORD"><mi>n</mi></mrow></msub></mrow></msub><mo stretchy="false">)</mo></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle (T&#95;{i&#95;{1}},T&#95;{i&#95;{2}},...,T&#95;{i&#95;{n}})}</annotation></semantics></math></span><img src="/images/wiki/_math/82425f9845af2bb74222ad9f756e7032d9332c6a.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -1.005ex; width:17.113ex; height:3.009ex;" alt="{\displaystyle (T_{i_{1}},T_{i_{2}},...,T_{i_{n}})}"></span> такую комбинацию, для которой ее длина L будет минимальной.

Нужно заметить, что требование того, что восстановленная кривая должна иметь минимальную длину из всех возможных комбинаций точек -- чисто эвристическое допущение, которое, тем не менее, хорошо согласуется с реальным положением дел. (Чтобы убедиться в этом достаточно нарисовать кривую, измерить ее длину, затем "перепутать" в ней пару или несколько пар точек и измерить длину новой кривой).

Приведенная выше формулировка задачи представляет собой хорошо известную задачу поиска Гамильтонова пути. Также хорошо известно, что эта задача уже при небольшом числе точек не может быть решена "в лоб" простым перебором вариантов, поскольку их число взрыовобразно растет. Так, например, для пяти точек будет всего 60 (т.е. 5!/2) возможных комбинаций, для десяти точек -- уже почти два миллиона, а, например, для тридцати -- количество комбинаций описывется числом, состоящим из 34-х цифр.

Поэтому алгоритмы построения Гамильтонова пути, используемые на практике, представляют собой субоптимальные алгоритмы, которые позволяют найти хорошее решение за приемлемое время, но не гарантируют того, что оно будет лучшим из всех возможных. В данном модуле в качестве основного алгорима использовались [самоорганизующиеся карты Кохонена](https://ru.wikipedia.org/wiki/%D0%A1%D0%B0%D0%BC%D0%BE%D0%BE%D1%80%D0%B3%D0%B0%D0%BD%D0%B8%D0%B7%D1%83%D1%8E%D1%89%D0%B0%D1%8F%D1%81%D1%8F_%D0%BA%D0%B0%D1%80%D1%82%D0%B0_%D0%9A%D0%BE%D1%85%D0%BE%D0%BD%D0%B5%D0%BD%D0%B0). Поскольку перед нами стоит задача восстановления линии, то и архитектура сети была выбрана линейной. Обученная сеть упорядочивает точки и в целом обеспечивает неплохой результат работы. Но в некоторых случаях "неудачного" расположения входных точек с одним узлом сети оказываются связаны несколько точек, их упорядоченность может оказаться нарушенной. Для того, чтобы отследить подобные случаи, в модуле используется постобработка: в упорядоченном картой Кохонена наборе точек производятся попарные перестановки соседних точек и измеряется совокупная длина линии. В итоге линия наименьшей длины возвращается в качестве результата алгоритма.

#### <a id="Случай_линии_с_ответвлениями"></a>Случай линии с ответвлениями

Бывает так, что точки образуют основную (длинную) линию, от которой отходят короткие боковые ходы. В этом случае предположение о том, что конечная линия должна представлять собой линию минимальной длины (Гамильтонов путь) не верно. Зато данный случах хорошо "ложится" на [задачу о нахождении минимального остовного дерева](https://ru.wikipedia.org/wiki/%D0%9C%D0%B8%D0%BD%D0%B8%D0%BC%D0%B0%D0%BB%D1%8C%D0%BD%D0%BE%D0%B5_%D0%BE%D1%81%D1%82%D0%BE%D0%B2%D0%BD%D0%BE%D0%B5_%D0%B4%D0%B5%D1%80%D0%B5%D0%B2%D0%BE).

В плагине реализуется классический [алгоритм Прима](https://ru.wikipedia.org/wiki/%D0%90%D0%BB%D0%B3%D0%BE%D1%80%D0%B8%D1%82%D0%BC_%D0%9F%D1%80%D0%B8%D0%BC%D0%B0), предназначенный для решения этой задачи. В отличие от предыдущего случая, строится не одна итоговая линия, а множество сегментов между соседними точками. В случае необходимости объединить сегменты в одну линию, пользователь может воспользоваться стандартным иструментом QGIS объединения геометрий.

### <a id="Работа_с_расширением"></a>Работа с расширением

### <a id="Режим_одной_линии"></a>Режим одной линии

После установки расширения появится новая панель инструментов с двумя кнопками: "копировать точки" и "вставить линию".

[![Reconstructline-05.png](/images/wiki/reconstruct_line/Reconstructline-05.png)](/images/wiki/reconstruct_line/Reconstructline-05.png)

Предположим, что исходный набор точек выглядит следующим образом (обратите внимание на нумерацию, она отражает последовательность точек в таблице):

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/reconstruct_line/Reconstructline-02.png" class="image"><img alt="" src="/images/wiki/reconstruct_line/Reconstructline-02.png" decoding="async" width="600" height="376" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/reconstruct_line/Reconstructline-02.png" class="internal" title="Увеличить"></a></div>Исходные точки</div></div></div>

Что будет, если просто соединить их в линию (например с помощью расширения Points2One):

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/reconstruct_line/Reconstructline-03.png" class="image"><img alt="" src="/images/wiki/reconstruct_line/Reconstructline-03.png" decoding="async" width="600" height="376" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/reconstruct_line/Reconstructline-03.png" class="internal" title="Увеличить"></a></div>Последовательное объединение точек в линию</div></div></div>

Для объединения с помощью ReconstructLine:

1\. Инструментом выделения выделите нужные точки, нажмите на кнопку "Копировать точки" в панели инструментов ReconstructLine

2\. Вставьте линию в линейный слой (если слоя нет - создайте новый или добавьте существующий). Выберите слой в списке слоёв, начните редактирование и нажмите на кнопку "Вставить линию" в панели инструментов ReconstructLine

Результат должен выглядеть более логично:

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/reconstruct_line/Reconstructline-04.png" class="image"><img alt="" src="/images/wiki/reconstruct_line/Reconstructline-04.png" decoding="async" width="600" height="385" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/reconstruct_line/Reconstructline-04.png" class="internal" title="Увеличить"></a></div>Объединение точек в линию с помощью ReconstructLine</div></div></div>

### <a id="Режим_восстановления_нескольких_линий"></a>Режим восстановления нескольких линий

Используя инструмент "вставить линии" можно попытаться реконструировать несколько линий в исходных данных. Особенностью работы данного алгоритма является то, что создается не одна, а много линий, по количеству сегментов соединяющих точки.

Для примера рассмотрим следующий набор данных:

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/reconstruct_line/Reconstructline-06.png" class="image"><img alt="" src="/images/wiki/reconstruct_line/Reconstructline-06.png" decoding="async" width="600" height="407" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/reconstruct_line/Reconstructline-06.png" class="internal" title="Увеличить"></a></div>Точки и реальные линейная сеть их объединяющая (проверочные данные)</div></div></div>

Используя алгоритм восстановления линий можно достичь следующего результата:

<div class="thumb tnone"><div class="thumbinner" style="width:602px;"><a href="/images/wiki/reconstruct_line/Reconstructline-07.png" class="image"><img alt="" src="/images/wiki/reconstruct_line/Reconstructline-07.png" decoding="async" width="600" height="407" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/reconstruct_line/Reconstructline-07.png" class="internal" title="Увеличить"></a></div>То же, что и выше, но красным цветом показана сеть восстановленная по точкам</div></div></div>

Как можно видеть, автоматический алгоритм лишь в нескольких местах (синие фрагменты) не смог восстановить ожидаемую сеть.

### <a id="Контакты"></a>Контакты

Если вы нашли ошибку или у вас есть предложения по улучшению расширения — воспользуйтесь [багтрекером](https://github.com/nextgis/ReconstructLine/issues). Кроме того, вопросы по использованию расширения можно задать авторам [напрямую](http://nextgis.ru/contact/).

### <a id="Ссылки_по_теме"></a>Ссылки по теме

- [Установка модулей расширения в QGIS](/qa/qgis-install-plugin/)
- [Документация по QGIS](/docs/qgis/)
