---
title: 'Конвертация значений координат в формате DDMMSS в формат DD.DDDD'
ann: 'Как переводить координаты из одного числового формата в другой'
created: 2002-03-01
authors:
  - name: 'Максим Дубинин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2'
forumThread: 1231
---

Географические координаты одной и тоже точки могут быть выражены в разных форматах. В зависимости от того, представлены минуты и секунды как значения от 0 до 60 или от 0 до 100 (десятичные доли).

Формат координат обычно записывают следующим образом: DD - градусы, MM - минуты, SS - секунды, если минуты и секунды представлены как десятичные доли, то пишут просто DD.DDDD. Например:

DD MM SS: 50° 40' 45'' в.д., 40 50' 30'' с.ш. - Градусы, минуты, секунды

DD MM.MM: 50° 40.75' в.д., 40 50.5' с.ш. - Градусы, десятичные минуты

DD.DDDDD: 50.67916 в.д., 40.841666 с.ш. - Десятичные градусы.

Многие программы не понимают координаты выраженные в форме, допускающем пробелы, такие как DD MM SS или DD MM.MM. Для нормальной работы, координаты рекомендуется хранить в форме DD.DDDDD.

Существует много способов осуществить данную конвертацию рассмотрим 3 основных (в порядке эффективности).

## <a id="Правильно_настроить_GPS"></a>Правильно настроить GPS

Для того, чтобы не иметь проблем с переводом координат, проще всего сразу настроить GPS так, чтобы он отображал значения координат в формате **DD.DDDDD**. Однако, это может быть не удобно для тех, кто ориентируется в поле по топокартам с нанесенной координатной сеткой, где координаты подписаны в другом числовом формате. С другой стороны в этом случае, рекомендуется и саму координатную сетку подписывать в этом формате.

Подробнее про настройку GPS можно прочитать в [специальной статье](/qa/gps/).

## <a id="Использовать_специальный_скрипт"></a>Использовать специальный скрипт

Если вы работаете в Arcview GIS, вы можете воспользоваться специальным скриптом, который осуществит пересчет за вас.

Для начала работы в Arcview должна быть создана или загружена таблица в формате DBF (создать такую таблицу можно, например, в Excel'e). Таблица в которой записаны исходные значения **ДОЛЖНА** быть открыта для записи **Table\\Start editing**.

В этой таблице должно присутствовать 2 столбца (общее количество может быть больше) в которых должны быть записаны значения координат в формате **DDMMSS** то есть пробелов между цифрами быть не должно, например 505050.3214

В процессе работы скрипт попросит указать название столбца в котором записаны значения широты и столбца в котором записаны значения долготы. Затем попросит ввести название для результирующих столбцов. После этого скрипт выполнит преобразование и запишет в новые столбцы с названиями которые вы вводили значения координат в формате **DD.DDDDD**.

[Загрузить](/programs/scripts/dmstodd2.ave) скрипт (о том как [загрузить и выполнить скрипт в Arcview](/qa/addscript/)).

## <a id="Пересчитать_значения_координат_самому_в_Excel"></a>Пересчитать значения координат самому в Excel

Формула для пересчета из dd mm ss в dd.ddddd:

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle DDD=DD+{\frac {MM}{60}}+{\frac {SS}{3600}}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>D</mi><mi>D</mi><mi>D</mi><mo>=</mo><mi>D</mi><mi>D</mi><mo>+</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><mi>M</mi><mi>M</mi></mrow><mn>60</mn></mfrac></mrow><mo>+</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><mi>S</mi><mi>S</mi></mrow><mn>3600</mn></mfrac></mrow></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle DDD=DD+{&#92;frac {MM}{60}}+{&#92;frac {SS}{3600}}}</annotation></semantics></math></span><img src="/images/wiki/_math/f981df355ae63f5045da9596502326ea38638612.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -1.838ex; width:29.607ex; height:5.343ex;" alt="{\displaystyle DDD=DD+{\frac {MM}{60}}+{\frac {SS}{3600}}}"></span>

Формула для пересчета из dd mm.mmmm в dd.ddddd:

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle DDD=DD+{\frac {MM.MMMM}{60}}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>D</mi><mi>D</mi><mi>D</mi><mo>=</mo><mi>D</mi><mi>D</mi><mo>+</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><mi>M</mi><mi>M</mi><mo>.</mo><mi>M</mi><mi>M</mi><mi>M</mi><mi>M</mi></mrow><mn>60</mn></mfrac></mrow></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle DDD=DD+{&#92;frac {MM.MMMM}{60}}}</annotation></semantics></math></span><img src="/images/wiki/_math/ad6d0a80448182905d6b193abf3f9d7c1a00936f.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -1.838ex; width:32.083ex; height:5.176ex;" alt="{\displaystyle DDD=DD+{\frac {MM.MMMM}{60}}}"></span>

Формула для пересчета из dd.ddddd в dd mm ss:

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle DD=TRUNC(DDD)}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>D</mi><mi>D</mi><mo>=</mo><mi>T</mi><mi>R</mi><mi>U</mi><mi>N</mi><mi>C</mi><mo stretchy="false">(</mo><mi>D</mi><mi>D</mi><mi>D</mi><mo stretchy="false">)</mo></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle DD=TRUNC(DDD)}</annotation></semantics></math></span><img src="/images/wiki/_math/f549eb6c0510f60be2f9c0d2b299bc4557344938.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.838ex; width:23.542ex; height:2.843ex;" alt="{\displaystyle DD=TRUNC(DDD)}"></span>

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle MM=TRUNC((DDD-DD)*60)}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>M</mi><mi>M</mi><mo>=</mo><mi>T</mi><mi>R</mi><mi>U</mi><mi>N</mi><mi>C</mi><mo stretchy="false">(</mo><mo stretchy="false">(</mo><mi>D</mi><mi>D</mi><mi>D</mi><mo>−</mo><mi>D</mi><mi>D</mi><mo stretchy="false">)</mo><mo>∗</mo><mn>60</mn><mo stretchy="false">)</mo></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle MM=TRUNC((DDD-DD)&#42;60)}</annotation></semantics></math></span><img src="/images/wiki/_math/877b48ee9234648023cf9e39e4cdbf54a45da2b1.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.838ex; width:37.596ex; height:2.843ex;" alt="{\displaystyle MM=TRUNC((DDD-DD)*60)}"></span>

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle SS=((DDD-DD)*60-MM)*60}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>S</mi><mi>S</mi><mo>=</mo><mo stretchy="false">(</mo><mo stretchy="false">(</mo><mi>D</mi><mi>D</mi><mi>D</mi><mo>−</mo><mi>D</mi><mi>D</mi><mo stretchy="false">)</mo><mo>∗</mo><mn>60</mn><mo>−</mo><mi>M</mi><mi>M</mi><mo stretchy="false">)</mo><mo>∗</mo><mn>60</mn></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle SS=((DDD-DD)&#42;60-MM)&#42;60}</annotation></semantics></math></span><img src="/images/wiki/_math/7286b05729206713e18a7d6bebc97717c4589765.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.838ex; width:38.941ex; height:2.843ex;" alt="{\displaystyle SS=((DDD-DD)*60-MM)*60}"></span>

где `DDD` — координаты в формате `DD.DDDD`, `DD` — градусы, `MM` (`MM.MMMM`) — минуты, `SS` — секунды

Если лень вводить формулы и создавать таблицу, можно [загрузить готовую](/other/table.zip). Дальше потребуется только ввести свои координаты и скопировав столбцы с результатом вставить их в новую таблицу или текстовый файл, который можно будет потом импортировать в ГИС.

Чтобы еще больше облегчить пересчет координат в Excel можно использовать надстройку подключаемую к Excel. После ее подключения, в Excel добавляются несколько формул, позволяющих конвертировать значения из DDMMSS (в разных форматах в десятичные градусы). [Скачать надстройку](/other/ddmmss-excel.zip). Описание подключения и использования надстройки внутри архива.

- ГРД\_\_ГГ_ММСС - перевод градусов, введенных в 1 ячейку в виде ГГ,ММСС
- ГРД\_\_ГГММ_СС - перевод градусов, введенных в 1 ячейку в виде ГГММ,СС
- ГРД\_\_ГГ_ММ_СС - перевод градусов, введенных в 3 ячейки в виде ГГ ММ СС
