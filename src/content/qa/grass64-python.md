---
title: 'Создание скрипта на Python для ГИС GRASS'
ann: 'Как сделать новый модуль для GRASS'
created: 2011-04-25
authors:
  - name: 'Дмитрий Колесов'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=6597'
  - name: 'Максим Дубинин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2'
forumThread: 7716
---

В статье рассматривается пример того, как можно расширить функциональность ГИС GRASS под нужды пользователя. В качестве примера возьмем задачу создания скрипта, вычисляющего раcстояние Джеффриса-Мацуситы - меры, оценивающей степень различия классов. В качестве языка реализации был выбран язык Python, который в настоящее время становится одним из основных языков обработки геоданных.

Цель данной статьи состоит не в том, чтобы объяснить, как работает расстояние реализуемое этим конкретным скриптом, а в том, чтобы показать основные моменты, возникающие при создании собственного расширения: как производится передача параметров скрипту, как выполнить вызов внешних модулей и как получить результаты их работы.

В данной статье рассматривается подход, применимый к ГИС GRASS текущей стабильной версии 6.4. Начиная с версии GRASS GIS 7.0, которая в данный момент находится в стадии тестирования, все используемые системой скрипты, будут переведены на язык Python, соответственно, описанный ниже подход останется в силе и для последующих версий. Однако, следует оговориться, что версия GRASS GIS 7.0 предоставляет гораздо более широкие возможности для программирования расширений на языке Python, чем текущая версия, но эти возможности в данной статье не рассматриваются.

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Общий обзор](#Общий_обзор)
  - [1.1 Вызов скрипта](#Вызов_скрипта)
    - [1.1.1 Формулы расчетов](#Формулы_расчетов)
  - [1.2 Основные моменты реализации](#Основные_моменты_реализации)
- [2 Реализация](#Реализация)
  - [2.1 Определение параметров, передаваемых модулю](#Определение_параметров,_передаваемых_модулю)
  - [2.2 Вызов модулей GRASS GIS из программы на Python](#Вызов_модулей_GRASS_GIS_из_программы_на_Python)
  - [2.3 Результаты](#Результаты)

## <a id="Общий_обзор"></a>Общий обзор

### <a id="Вызов_скрипта"></a>Вызов скрипта

Сначала кратко пробежимся по основным моментам, а во втором разделе расмотрим реализацию более детально.

Начнём с того, что определимся с входными и выходными данными. Как представляется, от нашего скрипта логично потребовать того, что он будет принимать на входе:

- список изображений (растров), из которых будут извлекаться значения яркостей пикселей для последующей классификации;
- растр, в котором хранятся маски объектов различных классов;
- два числа - номера тех категорий (классов), для которых нужно рассчитать расстояние.

Также логично потребовать от скрипта, чтобы он выдавал на выходе число - значение расстояния Джефриса-Мацуситы для заданных классов.

Таким образом, запуск скрипта будет выглядеть так:

```
GRASS> i.jmdist base=A2000.092.1,A2000.092.2,A2000.104.1,A2000.104.2 cover=class cats=1,2
```

где i.jmdist - название скрипта, base - параметр, в котором передается список анализируемых растров, cover - название растра масок, cats - список категорий.

#### <a id="Формулы_расчетов"></a>Формулы расчетов

В качестве справки в данном подразделе приводятся формулы, по которым производятся вычисления.

Расстояние будет рассчитываться по формуле:

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle J_{ij}={\sqrt {2(1-e^{-B})}}\,}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>J</mi><mrow class="MJX-TeXAtom-ORD"><mi>i</mi><mi>j</mi></mrow></msub><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><msqrt><mn>2</mn><mo stretchy="false">(</mo><mn>1</mn><mo>−</mo><msup><mi>e</mi><mrow class="MJX-TeXAtom-ORD"><mo>−</mo><mi>B</mi></mrow></msup><mo stretchy="false">)</mo></msqrt></mrow><mspace width="thinmathspace"></mspace></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle J&#95;{ij}={&#92;sqrt {2(1-e^{-B})}}&#92;,}</annotation></semantics></math></span><img src="/images/wiki/_math/2edea0c1a139e3a6c1d77b93e06bb3bdd556730b.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -1.671ex; width:19.393ex; height:4.843ex;" alt="{\displaystyle J_{ij}={\sqrt {2(1-e^{-B})}}\,}"></span>

где B -- расстояние Бхаттачариа

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle B={\frac {1}{8}}MH+{\frac {1}{2}}\ln {\Big \{}{\frac {|(\sum {}_{i}+\sum {}_{j})/2|}{|\sum {}_{i}|^{1/2}|\sum {}_{j}|^{1/2}}}{\Big \}},}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>B</mi><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mn>1</mn><mn>8</mn></mfrac></mrow><mi>M</mi><mi>H</mi><mo>+</mo><mrow class="MJX-TeXAtom-ORD"><mfrac><mn>1</mn><mn>2</mn></mfrac></mrow><mi>ln</mi><mo>⁡</mo><mrow class="MJX-TeXAtom-ORD"><mrow class="MJX-TeXAtom-ORD"><mo maxsize="1.623em" minsize="1.623em">{</mo></mrow></mrow><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><mrow class="MJX-TeXAtom-ORD"><mo stretchy="false">|</mo></mrow><mo stretchy="false">(</mo><mo>∑</mo><msub><mrow class="MJX-TeXAtom-ORD"></mrow><mrow class="MJX-TeXAtom-ORD"><mi>i</mi></mrow></msub><mo>+</mo><mo>∑</mo><msub><mrow class="MJX-TeXAtom-ORD"></mrow><mrow class="MJX-TeXAtom-ORD"><mi>j</mi></mrow></msub><mo stretchy="false">)</mo><mrow class="MJX-TeXAtom-ORD"><mo>/</mo></mrow><mn>2</mn><mrow class="MJX-TeXAtom-ORD"><mo stretchy="false">|</mo></mrow></mrow><mrow><mrow class="MJX-TeXAtom-ORD"><mo stretchy="false">|</mo></mrow><mo>∑</mo><msub><mrow class="MJX-TeXAtom-ORD"></mrow><mrow class="MJX-TeXAtom-ORD"><mi>i</mi></mrow></msub><msup><mrow class="MJX-TeXAtom-ORD"><mo stretchy="false">|</mo></mrow><mrow class="MJX-TeXAtom-ORD"><mn>1</mn><mrow class="MJX-TeXAtom-ORD"><mo>/</mo></mrow><mn>2</mn></mrow></msup><mrow class="MJX-TeXAtom-ORD"><mo stretchy="false">|</mo></mrow><mo>∑</mo><msub><mrow class="MJX-TeXAtom-ORD"></mrow><mrow class="MJX-TeXAtom-ORD"><mi>j</mi></mrow></msub><msup><mrow class="MJX-TeXAtom-ORD"><mo stretchy="false">|</mo></mrow><mrow class="MJX-TeXAtom-ORD"><mn>1</mn><mrow class="MJX-TeXAtom-ORD"><mo>/</mo></mrow><mn>2</mn></mrow></msup></mrow></mfrac></mrow><mrow class="MJX-TeXAtom-ORD"><mrow class="MJX-TeXAtom-ORD"><mo maxsize="1.623em" minsize="1.623em">}</mo></mrow></mrow><mo>,</mo></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle B={&#92;frac {1}{8}}MH+{&#92;frac {1}{2}}&#92;ln {&#92;Big &#92;{}{&#92;frac {|(&#92;sum {}&#95;{i}+&#92;sum {}&#95;{j})/2|}{|&#92;sum {}&#95;{i}|^{1/2}|&#92;sum {}&#95;{j}|^{1/2}}}{&#92;Big &#92;}},}</annotation></semantics></math></span><img src="/images/wiki/_math/9881b67450cceaf43ad32e80e51f483cc3a1e078.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -3.338ex; width:39.652ex; height:7.176ex;" alt="{\displaystyle B={\frac {1}{8}}MH+{\frac {1}{2}}\ln {\Big \{}{\frac {|(\sum {}_{i}+\sum {}_{j})/2|}{|\sum {}_{i}|^{1/2}|\sum {}_{j}|^{1/2}}}{\Big \}},}"></span>

которое, в свою очередь, расчитывается на основе расстояния Махалланобиса:

<span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle MH={\sqrt {(m_{i}-m_{j})^{t}{\Big (}{\frac {\sum {}_{i}{+}\sum {}_{j}}{2}}{\Big )}^{-1}(m_{i}-m_{j})}},}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mi>M</mi><mi>H</mi><mo>=</mo><mrow class="MJX-TeXAtom-ORD"><msqrt><mo stretchy="false">(</mo><msub><mi>m</mi><mrow class="MJX-TeXAtom-ORD"><mi>i</mi></mrow></msub><mo>−</mo><msub><mi>m</mi><mrow class="MJX-TeXAtom-ORD"><mi>j</mi></mrow></msub><msup><mo stretchy="false">)</mo><mrow class="MJX-TeXAtom-ORD"><mi>t</mi></mrow></msup><mrow class="MJX-TeXAtom-ORD"><mrow class="MJX-TeXAtom-ORD"><mo maxsize="1.623em" minsize="1.623em">(</mo></mrow></mrow><mrow class="MJX-TeXAtom-ORD"><mfrac><mrow><mo>∑</mo><msub><mrow class="MJX-TeXAtom-ORD"></mrow><mrow class="MJX-TeXAtom-ORD"><mi>i</mi></mrow></msub><mrow class="MJX-TeXAtom-ORD"><mo>+</mo></mrow><mo>∑</mo><msub><mrow class="MJX-TeXAtom-ORD"></mrow><mrow class="MJX-TeXAtom-ORD"><mi>j</mi></mrow></msub></mrow><mn>2</mn></mfrac></mrow><msup><mrow class="MJX-TeXAtom-ORD"><mrow class="MJX-TeXAtom-ORD"><mo maxsize="1.623em" minsize="1.623em">)</mo></mrow></mrow><mrow class="MJX-TeXAtom-ORD"><mo>−</mo><mn>1</mn></mrow></msup><mo stretchy="false">(</mo><msub><mi>m</mi><mrow class="MJX-TeXAtom-ORD"><mi>i</mi></mrow></msub><mo>−</mo><msub><mi>m</mi><mrow class="MJX-TeXAtom-ORD"><mi>j</mi></mrow></msub><mo stretchy="false">)</mo></msqrt></mrow><mo>,</mo></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle MH={&#92;sqrt {(m&#95;{i}-m&#95;{j})^{t}{&#92;Big (}{&#92;frac {&#92;sum {}&#95;{i}{+}&#92;sum {}&#95;{j}}{2}}{&#92;Big )}^{-1}(m&#95;{i}-m&#95;{j})}},}</annotation></semantics></math></span><img src="/images/wiki/_math/c05bf2b4b0c615fa8f58aad45e797a74697989cc.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -2.838ex; width:47.811ex; height:7.676ex;" alt="{\displaystyle MH={\sqrt {(m_{i}-m_{j})^{t}{\Big (}{\frac {\sum {}_{i}{+}\sum {}_{j}}{2}}{\Big )}^{-1}(m_{i}-m_{j})}},}"></span>

где <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle \sum {}_{i}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mo>∑</mo><msub><mrow class="MJX-TeXAtom-ORD"></mrow><mrow class="MJX-TeXAtom-ORD"><mi>i</mi></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle &#92;sum {}&#95;{i}}</annotation></semantics></math></span><img src="/images/wiki/_math/8292c344c61195a5eff9ddd6a8b63034cd9dd544.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -1.338ex; width:4.542ex; height:3.843ex;" alt="{\displaystyle \sum {}_{i}}"></span> и <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle \sum {}_{j}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mo>∑</mo><msub><mrow class="MJX-TeXAtom-ORD"></mrow><mrow class="MJX-TeXAtom-ORD"><mi>j</mi></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle &#92;sum {}&#95;{j}}</annotation></semantics></math></span><img src="/images/wiki/_math/b59f5c78288f36168bd110ebaa9047bfa3a07cfe.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -1.338ex; width:4.652ex; height:3.843ex;" alt="{\displaystyle \sum {}_{j}}"></span> --- ковариационные матрицы классов i и j соответственно, а <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle m_{i}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>m</mi><mrow class="MJX-TeXAtom-ORD"><mi>i</mi></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle m&#95;{i}}</annotation></semantics></math></span><img src="/images/wiki/_math/95ec8e804f69706d3f5ad235f4f983220c8df7c2.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:2.84ex; height:2.009ex;" alt="{\displaystyle m_{i}}"></span> и <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle m_{j}}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>m</mi><mrow class="MJX-TeXAtom-ORD"><mi>j</mi></mrow></msub></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle m&#95;{j}}</annotation></semantics></math></span><img src="/images/wiki/_math/14f2b12b1676ba2f42ad8d2c9ee6aa46e7667b73.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -1.005ex; width:2.95ex; height:2.343ex;" alt="{\displaystyle m_{j}}"></span> --- вектора средних данных классов.

### <a id="Основные_моменты_реализации"></a>Основные моменты реализации

Для того, чтобы рассчитать расстояние нам понадобится:

- вычислить векторы средних для каждого класса <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle m_{t}\,}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><msub><mi>m</mi><mrow class="MJX-TeXAtom-ORD"><mi>t</mi></mrow></msub><mspace width="thinmathspace"></mspace></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle m&#95;{t}&#92;,}</annotation></semantics></math></span><img src="/images/wiki/_math/30f895d5d5c63ea88dcce84f3ff770ab8709bb8c.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -0.671ex; width:3.253ex; height:2.009ex;" alt="{\displaystyle m_{t}\,}"></span> ;
- вычислить матрицы ковариаций для каждого класса <span class="mwe-math-element"><span class="mwe-math-mathml-inline mwe-math-mathml-a11y" style="display: none;"><math xmlns="http://www.w3.org/1998/Math/MathML" alttext="{\displaystyle \sum {}_{t}\,}"><semantics><mrow class="MJX-TeXAtom-ORD"><mstyle displaystyle="true" scriptlevel="0"><mo>∑</mo><msub><mrow class="MJX-TeXAtom-ORD"></mrow><mrow class="MJX-TeXAtom-ORD"><mi>t</mi></mrow></msub><mspace width="thinmathspace"></mspace></mstyle></mrow><annotation encoding="application/x-tex">{&#92;displaystyle &#92;sum {}&#95;{t}&#92;,}</annotation></semantics></math></span><img src="/images/wiki/_math/304d326bc4b3f34885e1874b0e0c8cc04ca6f913.svg" class="mwe-math-fallback-image-inline" aria-hidden="true" style="vertical-align: -1.338ex; width:4.955ex; height:3.843ex;" alt="{\displaystyle \sum {}_{t}\,}"></span> ;
- вычислить искомое расстояние.

Для того, чтобы найти вектор средних значений, можно воспользоваться модулем [r.univar](http://grass.gis-lab.info/grass64/manuals/html64_user/r.univar.html), который вычисляет различные статистики по растру. Для расчета матриц ковариаций существует модуль [r.covar](http://grass.gis-lab.info/grass64/manuals/html64_user/r.covar.html).

Следовательно, нужно написать модуль, который будет играть роль "клея", т.е. модуль, который будет:

- Считывать параметры base, cover, cats, передаваемые из командной строки.
- Строить маски и расчитывать статистики. (Сделать прозрачными все данные, которые не относятск к первой категории, рассчитать вектор средних и ковариации для первого класса; сделать прозрачными все данные, которые не относятся ко второй категории, расчитать вектор средний и ковариации для второго класса). Т.е.:
  - Построить соответствующую маску.
  - Вызвать модуль r.univar, передать ему название анализируемого(мых) растра(ов) и считать ответ (средние значения) в вектор средних.
  - Вызвать модуль r.covar и считать его ответ в матрицу ковариаций.
- После получения двух векторов стредних и двух матриц ковариаций, прозводить необходимые расчеты для вычисления искомого расстояния.

Здесь есть тонкое место: построение масок. Если не маскировать значения категорий, то расчеты будут производиться для всего растра в целом, а нам нужно получить соответствующие параметры для каждой категории в отдельности.

Для построения такого склеивающего модуля годится любой язык программирования, позволяющий запускать внешние программы. Здесь будет использован язык Python, соответственно, нужны знания о том, как Python производит создание и запуск подпроцессов.

## <a id="Реализация"></a>Реализация

Для того, чтобы пользователям было удобно использовать язык Python для создания модулей для ГИС GRASS, разработчики этой системы предоставили пакет-обертку для основных функций GRASS. Поэтому, модуль, написанный под GRASS GIS на языке Python, должен сначала импортировать этот пакет (и, конечно же, другие пакеты, используемые модулем):

```
import os, sys                  # эти модули и функции
from math import exp, sqrt, log # пригодятся по ходу
import numpy as np              # вычислений.

import grass.script as grass	# это импорт возможностей GRASS GIS
```

### <a id="Определение_параметров,_передаваемых_модулю"></a>Определение параметров, передаваемых модулю

Для того, чтобы указать, какие параметры и флаги будет использовать модуль, каковы их типы и т.д. вначале модуля необходимо прописать соответствующий заголовок:

```
 #%Module
 #% description: Program calculates Jeffries-Matusita Distance
 #%End
 #%option
 #% key: base
 #% type: string
 #% gisprompt: base input maps
 #% description: Name of base raster maps
 #% required : yes
 #% multiple: yes
 #%end
 #%option
 #% key: cover
 #% type: string
 #% gisprompt: cover map
 #% description: Name of cover raster map
 #% required : yes
 #% multiple: no
 #%end
 #%option
 #% key: cats
 #% type: integer
 #% gisprompt: cats of cover map
 #% description: Categories of cover raster map for analize
 #% required : yes
 #% multiple: yes
 #%end

```

Что это означает? Рассмотрим на примере параметра base:

```
 #%option
 #% key: base
 #% type: string
 #% gisprompt: base input maps
 #% description: Name of base raster maps
 #% required : yes
 #% multiple: yes
 #%end

```

Здесь указаны основные свойства параметра, такие как название параметра (key), его тип (type), обязательный ли это параметр (required), может ли данный параметр содержать список значений (multiple).

В результате создаваемый модуль "будет знать", о том, что ему требуется для работы и даже сообщить об этом пользователю:

```
GRASS> i.jmdist --help

Description:
 Program calculates Jeffries-Matusita Distance

Usage:
 i.jmdist base=string[,string,...] cover=string cats=value[,value,...]
   [--verbose] [--quiet]

Flags:
 --v   Verbose module output
 --q   Quiet module output

Parameters:
   base   Name of base raster maps
  cover   Name of cover raster map
   cats   Categories of cover raster map for analize
```

Более того, если не будет указан какой-либо из обязательных параметров, то будет показано соответствующее сообшение:

```
GRASS> i.jmdist cover=class.435 cat=1,6

ERROR: Required parameter base not set:
    (Name of base raster maps).
```

Для того, чтобы получить доступ к передаваемым параметрам, необходимо использовать функцию parser():

```
if __name__ == "__main__":
	if "GISBASE" not in os.environ:
		print "You must be in GRASS GIS to run this program."
		sys.exit(1)

	options, flags = grass.parser()
	main(options, flags)
```

Эта функция анализирует параметры и флаги, передаваемые модулю, и возвращает словарь с соответствующими значениями, который может быть использован в дальнейшем:

```
def main(options, flags):
	...
	base_maps = options['base'].split(',')
	cover_map = options['cover']
	cats = options['cats'].split(',')
	...
```

### <a id="Вызов_модулей_GRASS_GIS_из_программы_на_Python"></a>Вызов модулей GRASS GIS из программы на Python

Для вызова существующих модулей GRASS GIS предоставляется функция run_command(), которой передаются параметры - название вызываемого модуля, а также флаги и параметры, используемые модулем. Например, если мы хотим воспользоваться модулем [r.mask](http://grass.gis-lab.info/grass64/manuals/html64_user/r.mask.html), управляющим слоем маски MASK, и установить маску, сделав прозрачными для системы все области, для которых значения растра class не равны 2:

```
GRASS> r.mask -o input=class maskcats=2
```

Для того, чтобы вызвать эту команду из Python, нужно передать соответствующие параметры функции run_command():

```
grass.run_command('r.mask', input='class', maskcats=2, flags='o')
```

Но часто возникает необходимость не только запустить определенный модуль с требуемыми параметрами, но и прочитать вывод этого модуля для дальнейшей обработки, так, например, нам потребуется результат расчетов матрицы ковариаций. Для этих целей можно воспользоваться идеей **каналов**, которые перенаправляют стандартный вывод одной программы на стандартный вход другой. Идея каналов является классической для UNIX-систем, но с недавних пор такая возможность появилась и в Windows. Чтение данных другой программы при помощи каналов предоставляет функция pipe_command().

До того, как мы рассмотрим вызов модуля r.covar из программы на Python, остановимся на том, какие параметры этот модуль требует для своей работы и каков его формат вывода.

Итак, модуль принимает параметр map - список названий растров, разделенных запятой, для которых рассчитываются ковариации, на выходе модуля - значение матрицы ковариаций:

```
GRASS> r.covar map=A2000.092.1,A2000.092.2,A2000.104.1,A2000.104.2

191239.578042 336787.737497 116070.882664 161302.532934
336787.737497 718625.461443 195030.439805 386349.959486
116070.882664 195030.439805 132796.215126 182562.501485
161302.532934 386349.959486 182562.501485 414655.863421
```

Таким образом, следующая функция вызывает модуль r.covar, считывает результаты его работы и возвращает список элементов матрицы ковариаций:

```
def get_covars(maps):
	"""Вычисляет матрицу ковариаций для заданных карт"""
	result = []
	p = grass.pipe_command('r.covar',map=maps, flags='q') # запустили модуль r.covar
	for line in p.stdout:  # построчно считываем его стандартный вывод и разбиваем строки, чтобы получить элементы матрицы
		result.append([ float(a) for a in line.strip().split()])
	p.wait()
	return result
```

Аналогично, для получения вектора средних значений для списка карт будет использоваться следующая функция:

```
def get_averages(maps):
	"""Вычисляет средние значения ячеек для каждой карты из списка карт maps"""
	results = []
	for m in maps:
		univar = {}
		p = grass.pipe_command('r.univar',flags='g',map=m)
		for line in p.stdout:
			val,count = line.strip().split('=')
			univar[val] = float(count)
		p.wait()
		results.append(univar['mean'])
	return results
```

Полученные значения можно анализировать средствами Python, передавать их следующим модулям и т.д.

### <a id="Результаты"></a>Результаты

Итак, в статье были рассмотрены следующие вопросы создания модуля для GRASS GIS на языке Python:

- Вызов модуля, анализ параметров командной строки.
- Запуск внешних программ при помощи функции run_command()
- Чтение результатов работы внешних программ при помощи функции pipe_command()

Поскольку цель статьи - дать читателю представление об основных моментах создания скриптов для GRASS GIS, то основной упор в статье делается на описание передачи данных между различными модулями GRASS, соответственно, в статье не разбирается функция вычисления расстояния. Заинтересовавшийся читатель может скачать созданный модуль по [ссылке](https://github.com/KolesovDmitry/i.jmdist) для более детального знакомства.

**Ссылки по теме**

- [GRASS and Python](http://grass.osgeo.org/wiki/GRASS_and_Python)
