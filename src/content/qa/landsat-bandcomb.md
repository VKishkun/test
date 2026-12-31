---
title: 'Интерпретация комбинаций каналов данных Landsat TM / ETM+'
ann: 'Описание различных комбинаций каналов и того, что можно на них увидеть.'
created: 2005-07-13
authors:
  - name: 'Анна Костикова'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=31'
forumThread: 754
---

Описание [камеры TM/ETM+](/projects/ss/sensor/etmplus/) включающее перечень спектральных диапазонов (каналов).

Статья про [создание растровых композитов в QGIS](/qa/qgis-landsat-merge/) (использована в ходе подготовки примера № 3).

Приведенные ниже описания в определенной степени зависят от условий конкретной сцены (район, сезон и т.д.), но являются достаточно универсальными. Если у вас есть хорошие примеры иллюстрирующие приведенные комбинации каналов или наоборот исключения из этих правил, пожалуйста, присылайте, мы добавим их к примерам на этой странице. Или сами добавьте, если вы - участник проекта GIS-LAB и хоть немного понимаете в Wiki-разметке.

Пример 1 - окрестности к СВ от г. Хабаровска ([где именно](http://maps.google.ch/maps?f=q&amp;source=s_q&amp;hl=en&amp;geocode=&amp;q=lena+river+russia&amp;sll=46.362093,9.036255&amp;sspn=4.298596,11.634521&amp;ie=UTF8&amp;hq=&amp;hnear=ozero+Lena&amp;t=h&amp;ll=48.637446,135.274658&amp;spn=0.534513,1.172791&amp;z=10)), пример 2 - то же, южнее Хабаровска ([где именно](http://maps.google.ch/maps?f=q&amp;source=s_q&amp;hl=en&amp;geocode=&amp;q=lena+river+russia&amp;sll=46.362093,9.036255&amp;sspn=4.298596,11.634521&amp;ie=UTF8&amp;hq=&amp;hnear=ozero+Lena&amp;t=h&amp;ll=48.423277,135.065231&amp;spn=0.26839,0.586395&amp;z=11)), пример 3 - Томь-Обское междуречье ([где именно](http://www.google.com/maps/@56.4762807,84.6880186,9z/data=!3m1!1e3)), спутник Landsat 7, тайлы LE71480202003144ASN00 и LE71480212003144ASN00 от 14 апреля 2003 г. Нажмите на картинку с изображением чтобы посмотреть увеличенную версию.

Подробнее о примере 3. На данной территории (расположенной в зоне южной подтайги Западной Сибири) имеются объекты, хорошо различимые в разных сочетаниях каналов: а) крупный город (Томск, справа) и множество сёл; б) таёжный массив (частично коренной, частично - вторичный) в центре (это лесхоз), а также отдельные леса, преимущественно елово-сосново-пихтового состава, с примесью или массивами сосны сибирской, смешанные или нет; равно как и множество лиственных массивов - берёза, осина; в поймах рек - заросли ивы; в) разные типы сельхозугодий: луга-покосы, огороды и поля (б.ч. кормовые зерновые и бобовые, картофель); г) 2 крупных реки и множество мелких речек и стариц, а также много мелких таёжных (обычно проточных) озёр; д) практически отсутствуют почвенные обнажения и выходы скальных пород; е) слева имеется маленькое облачко, не менее полезное для сравнения. К указанной дате снег на данной территории б.ч. сходит, но Обь (как подсказывает Яндекс про этот год) была ещё во льду, тогда как на Томи, возможно, уже начался ледоход.

Технические детали по примеру № 3: нижняя часть является описываемой комбинацией каналов с растяжением контраста, верхняя - везде комбинация 3-2-1 без растяжения.

<table class="wikitable" width="100%">
<tbody><tr>
<th>Комбинация Landsat 5,7
</th>
<th>Комбинация Landsat 8
</th>
<th>Возможная информация
</th>
<th>Примеры
</th></tr>
<tr id="4-3-2">
<td rowspan="3">4,3,2
</td>
<td rowspan="3">5,4,3
</td>
<td rowspan="3">Стандартная комбинация «искусственные цвета». Растительность отображается в оттенках красного, городская застройка – зелено-голубых, а цвет почвы варьируется от темно до светло коричневого. Лед, снег и облака выглядят белыми или светло голубыми (лед и облака по краям). Хвойные леса будут выглядеть более темно-красными или даже коричневыми по сравнению с лиственными. Эта комбинация очень популярна и используется, главным образом, для изучения состояния растительного покрова, мониторинга дренажа и почвенной мозаики, а также для изучения агрокультур. В целом, насыщенные оттенки красного являются индикаторами здоровой и (или) широколиственной растительности, в то время как более светлые оттенки характеризуют травянистую или редколесья/кустарниковую растительность.
</td>
<td><div class="center"><div class="thumb tnone"><div class="thumbinner" style="width:102px;"><a href="/images/wiki/landsat-bandcomb/Landsat-band1-432.jpg" class="image"><img alt="Landsat-band1-432.jpg" src="/images/wiki/landsat-bandcomb/Landsat-band1-432.jpg" decoding="async" width="100" height="85" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/landsat-bandcomb/Landsat-band1-432.jpg" class="internal" title="Увеличить"></a></div></div></div></div></div>
</td></tr>
<tr>
<td><div class="center"><div class="thumb tnone"><div class="thumbinner" style="width:102px;"><a href="/images/wiki/landsat-bandcomb/Landsat-band2-432.jpg" class="image"><img alt="Landsat-band2-432.jpg" src="/images/wiki/landsat-bandcomb/Landsat-band2-432.jpg" decoding="async" width="100" height="85" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/landsat-bandcomb/Landsat-band2-432.jpg" class="internal" title="Увеличить"></a></div></div></div></div></div>
</td></tr>
<tr>
<td><div class="center"><div class="thumb tnone"><div class="thumbinner" style="width:102px;"><a href="/images/wiki/landsat-bandcomb/D_v_kurbatskij_4-3-2.jpeg" class="image"><img alt="D v kurbatskij 4-3-2.jpeg" src="/images/wiki/landsat-bandcomb/D_v_kurbatskij_4-3-2.jpeg" decoding="async" width="100" height="100" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/landsat-bandcomb/D_v_kurbatskij_4-3-2.jpeg" class="internal" title="Увеличить"></a></div></div></div></div></div>
</td></tr>
<tr id="3-2-1">
<td rowspan="3">3,2,1
</td>
<td rowspan="3">4,3,2
</td>
<td rowspan="3">Комбинация «естественные цвета». В этой комбинации используются каналы видимо диапазона, поэтому объекты земной поверхности выглядят похожими на то, как они воспринимаются человеческим глазом. Здоровая растительность выглядит зеленой, убранные поля – светлыми, нездоровая растительность – коричневой и желтой, дороги – серыми, береговые линии – белесыми. Эта комбинация каналов дает возможность анализировать состояние водных объектов и процессы седиментации, оценивать глубины. Также используется для изучения антропогенных объектов. Вырубки и разреженная растительность детектируются плохо, в отличие от комбинации <a href="#4-5-1">4-5-1</a> или <a href="#4-3-2">4-3-2</a>. Облака и снег выглядят одинаково белыми и трудноразличимы. Кроме того, трудно отделить один тип растительности от другого. Эта комбинация не позволяет отличить мелководье от почв в отличие от комбинации <a href="#7-5-3">7-5-3</a>.
</td>
<td><div class="center"><div class="thumb tnone"><div class="thumbinner" style="width:102px;"><a href="/images/wiki/landsat-bandcomb/Landsat-band1-321.jpg" class="image"><img alt="Landsat-band1-321.jpg" src="/images/wiki/landsat-bandcomb/Landsat-band1-321.jpg" decoding="async" width="100" height="85" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/landsat-bandcomb/Landsat-band1-321.jpg" class="internal" title="Увеличить"></a></div></div></div></div></div>
</td></tr>
<tr>
<td><div class="center"><div class="thumb tnone"><div class="thumbinner" style="width:102px;"><a href="/images/wiki/landsat-bandcomb/Landsat-band2-321.jpg" class="image"><img alt="Landsat-band2-321.jpg" src="/images/wiki/landsat-bandcomb/Landsat-band2-321.jpg" decoding="async" width="100" height="85" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/landsat-bandcomb/Landsat-band2-321.jpg" class="internal" title="Увеличить"></a></div></div></div></div></div>
</td></tr>
<tr>
<td><div class="center"><div class="thumb tnone"><div class="thumbinner" style="width:102px;"><a href="/images/wiki/landsat-bandcomb/D_v_kurbatskij_3-2-1.jpeg" class="image"><img alt="D v kurbatskij 3-2-1.jpeg" src="/images/wiki/landsat-bandcomb/D_v_kurbatskij_3-2-1.jpeg" decoding="async" width="100" height="100" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/landsat-bandcomb/D_v_kurbatskij_3-2-1.jpeg" class="internal" title="Увеличить"></a></div></div></div></div></div>
</td></tr>
<tr id="7-4-2">
<td rowspan="3">7,4,2
</td>
<td rowspan="3">7,5,3
</td>
<td rowspan="3">Эта комбинация дает изображение близкое к естественным цветам, но в тоже время позволяет анализировать состояние атмосферы и дым. Здоровая растительность выглядит ярко зеленой, травянистые сообщества – зелеными, ярко розовые участки детектируют открытую почву, коричневые и оранжевые тона характерны для разреженной растительности. Сухостойная растительность выглядит оранжевой, вода- голубой. Песок, почва и минералы могут быть представлены очень большим числом цветов и оттенков. Эта комбинация дает великолепный результат при анализе пустынь и опустыненных территорий. Кроме того, может быть использована для изучения сельскохозяйственных земель и водно-болотных угодий. Сгоревшие территории будут выглядеть ярко красными. Эта комбинация используется для изучения динамики пожаров и пост-пожарного анализа территории. Городская застройка отображается в оттенках розово-фиолетового, травянистые сообщества – зелеными и светло зелеными. Светло зеленые точки внутри городских территорий могут быть парками, садами или полями для гольфа (актуально для России :)). Оливково-зеленый цвет характерен для лесных массивов и более темный цвет является индикатором примеси хвойных пород.
</td>
<td><div class="center"><div class="thumb tnone"><div class="thumbinner" style="width:102px;"><a href="/images/wiki/landsat-bandcomb/Landsat-band1-742.jpg" class="image"><img alt="Landsat-band1-742.jpg" src="/images/wiki/landsat-bandcomb/Landsat-band1-742.jpg" decoding="async" width="100" height="85" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/landsat-bandcomb/Landsat-band1-742.jpg" class="internal" title="Увеличить"></a></div></div></div></div></div>
</td></tr>
<tr>
<td><div class="center"><div class="thumb tnone"><div class="thumbinner" style="width:102px;"><a href="/images/wiki/landsat-bandcomb/Landsat-band2-742.jpg" class="image"><img alt="Landsat-band2-742.jpg" src="/images/wiki/landsat-bandcomb/Landsat-band2-742.jpg" decoding="async" width="100" height="85" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/landsat-bandcomb/Landsat-band2-742.jpg" class="internal" title="Увеличить"></a></div></div></div></div></div>
</td></tr>
<tr>
<td><div class="center"><div class="thumb tnone"><div class="thumbinner" style="width:102px;"><a href="/images/wiki/landsat-bandcomb/D_v_kurbatskij_7-4-2.jpeg" class="image"><img alt="D v kurbatskij 7-4-2.jpeg" src="/images/wiki/landsat-bandcomb/D_v_kurbatskij_7-4-2.jpeg" decoding="async" width="100" height="100" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/landsat-bandcomb/D_v_kurbatskij_7-4-2.jpeg" class="internal" title="Увеличить"></a></div></div></div></div></div>
</td></tr>
<tr id="4-5-1">
<td rowspan="3">4,5,1
</td>
<td rowspan="3">5,6,2
</td>
<td rowspan="3">Здоровая растительность отображается в оттенках красного, коричневого, оранжевого и зеленого. Почвы могут выглядеть зелеными или коричневыми, урбанизированные территории – белесыми, серыми и зелено-голубыми, ярко голубой цвет может детектировать недавно вырубленные территории, а красноватые – восстановление растительности или разреженную растительность. Чистая, глубокая вода будет выглядеть очень темно синей (почти черной), если же это мелководье или в воде содержится большое количество взвесей, то в цвете будут преобладать более светлые синие оттенки. Добавление среднего инфракрасного канала позволяет добиться хорошей различимости возраста растительности. Здоровая растительность дает очень сильное отражение в 4 и 5 каналах. Использование комбинации <a href="#3-2-1">3-2-1</a> параллельно с этой комбинацией позволяет различать затопляемые территории и растительность. Эта комбинация малопригодна для детектирования дорог и шоссе.
</td>
<td><div class="center"><div class="thumb tnone"><div class="thumbinner" style="width:102px;"><a href="/images/wiki/landsat-bandcomb/Landsat-band1-451.jpg" class="image"><img alt="Landsat-band1-451.jpg" src="/images/wiki/landsat-bandcomb/Landsat-band1-451.jpg" decoding="async" width="100" height="83" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/landsat-bandcomb/Landsat-band1-451.jpg" class="internal" title="Увеличить"></a></div></div></div></div></div>
</td></tr>
<tr>
<td><div class="center"><div class="thumb tnone"><div class="thumbinner" style="width:102px;"><a href="/images/wiki/landsat-bandcomb/Landsat-band2-451.jpg" class="image"><img alt="Landsat-band2-451.jpg" src="/images/wiki/landsat-bandcomb/Landsat-band2-451.jpg" decoding="async" width="100" height="85" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/landsat-bandcomb/Landsat-band2-451.jpg" class="internal" title="Увеличить"></a></div></div></div></div></div>
</td></tr>
<tr>
<td><div class="center"><div class="thumb tnone"><div class="thumbinner" style="width:102px;"><a href="/images/wiki/landsat-bandcomb/D_v_kurbatskij_4-5-1.jpeg" class="image"><img alt="D v kurbatskij 4-5-1.jpeg" src="/images/wiki/landsat-bandcomb/D_v_kurbatskij_4-5-1.jpeg" decoding="async" width="100" height="100" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/landsat-bandcomb/D_v_kurbatskij_4-5-1.jpeg" class="internal" title="Увеличить"></a></div></div></div></div></div>
</td></tr>
<tr id="4-5-3">
<td rowspan="3">4,5,3
</td>
<td rowspan="3">5,6,4
</td>
<td rowspan="3">Эта комбинация ближнего, среднего ИК-каналов и красного видимого канала позволяет четко различить границу между водой и сушей и подчеркнуть скрытые детали плохо видимые при использовании только каналов видимого диапазона. С большой точностью будут детектироваться водные объекты внутри суши. Эта комбинация отображает растительность в различных оттенках и тонах коричневого, зеленого и оранжевого. Эта комбинация дает возможность анализа влажности и полезны при изучении почв и растительного покрова. В целом, чем выше влажность почв, тем темнее она будет выглядеть, что обусловлено поглощением водой излучения ИК диапазона.
</td>
<td><div class="center"><div class="thumb tnone"><div class="thumbinner" style="width:102px;"><a href="/images/wiki/landsat-bandcomb/Landsat-band1-453.jpg" class="image"><img alt="Landsat-band1-453.jpg" src="/images/wiki/landsat-bandcomb/Landsat-band1-453.jpg" decoding="async" width="100" height="85" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/landsat-bandcomb/Landsat-band1-453.jpg" class="internal" title="Увеличить"></a></div></div></div></div></div>
</td></tr>
<tr>
<td><div class="center"><div class="thumb tnone"><div class="thumbinner" style="width:102px;"><a href="/images/wiki/landsat-bandcomb/Landsat-band2-453.jpg" class="image"><img alt="Landsat-band2-453.jpg" src="/images/wiki/landsat-bandcomb/Landsat-band2-453.jpg" decoding="async" width="100" height="85" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/landsat-bandcomb/Landsat-band2-453.jpg" class="internal" title="Увеличить"></a></div></div></div></div></div>
</td></tr>
<tr>
<td><div class="center"><div class="thumb tnone"><div class="thumbinner" style="width:102px;"><a href="/images/wiki/landsat-bandcomb/D_v_kurbatskij_4-5-3.jpeg" class="image"><img alt="D v kurbatskij 4-5-3.jpeg" src="/images/wiki/landsat-bandcomb/D_v_kurbatskij_4-5-3.jpeg" decoding="async" width="100" height="100" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/landsat-bandcomb/D_v_kurbatskij_4-5-3.jpeg" class="internal" title="Увеличить"></a></div></div></div></div></div>
</td></tr>
<tr id="7-5-3">
<td rowspan="3">7,5,3
</td>
<td rowspan="3">7,6,4
</td>
<td rowspan="3">Эта комбинация дает изображение близкое к естественным цветам, но в тоже время позволяет анализировать состояние атмосферы и дым. Растительность отображается в оттенках темно и светло зеленого, урбанизированные территории выглядят белыми, зелено-голубыми и малиновыми, почвы, песок и минералы могут быть очень разных цветов. Практически полное поглощение излечения в среднем ИК-диапазоне водой, снегом и льдом позволяет очень четко выделять береговую линию и подчеркнуть водные объекты на снимке. Горячие точки (как, например, кальдеры вулканов и пожары) выглядят красноватыми или желтыми. Одно из возможных применений этой комбинации каналов – мониторинг пожаров. Затопляемые территории выглядят очень темно синими и почти черными, в отличие от комбинации <a href="#3-2-1">3-2-1</a>, где они выглядят серыми и плохо различимы.
</td>
<td><div class="center"><div class="thumb tnone"><div class="thumbinner" style="width:102px;"><a href="/images/wiki/landsat-bandcomb/Landsat-band1-753.jpg" class="image"><img alt="Landsat-band1-753.jpg" src="/images/wiki/landsat-bandcomb/Landsat-band1-753.jpg" decoding="async" width="100" height="85" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/landsat-bandcomb/Landsat-band1-753.jpg" class="internal" title="Увеличить"></a></div></div></div></div></div>
</td></tr>
<tr>
<td><div class="center"><div class="thumb tnone"><div class="thumbinner" style="width:102px;"><a href="/images/wiki/landsat-bandcomb/Landsat-band2-753.jpg" class="image"><img alt="Landsat-band2-753.jpg" src="/images/wiki/landsat-bandcomb/Landsat-band2-753.jpg" decoding="async" width="100" height="85" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/landsat-bandcomb/Landsat-band2-753.jpg" class="internal" title="Увеличить"></a></div></div></div></div></div>
</td></tr>
<tr>
<td><div class="center"><div class="thumb tnone"><div class="thumbinner" style="width:102px;"><a href="/images/wiki/landsat-bandcomb/D_v_kurbatskij_7-5-3.jpeg" class="image"><img alt="D v kurbatskij 7-5-3.jpeg" src="/images/wiki/landsat-bandcomb/D_v_kurbatskij_7-5-3.jpeg" decoding="async" width="100" height="100" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/landsat-bandcomb/D_v_kurbatskij_7-5-3.jpeg" class="internal" title="Увеличить"></a></div></div></div></div></div>
</td></tr>
<tr id="5-4-3">
<td rowspan="3">5,4,3
</td>
<td rowspan="3">6,5,4
</td>
<td rowspan="3">Как и комбинация <a href="#4-5-1">4-5-1</a> эта комбинация дает дешифровщику очень много информации и цветовых контрастов. Здоровая растительность выглядит ярко зеленой, а почвы – розовато-лиловыми. В отличие от <a href="#7-4-2">7-4-2</a>, включающей 7 канал и позволяющей изучать геологические процессы, эта комбинация дает возможность анализировать сельскохозяйственные угодья. Эта комбинация очень удобна для изучения растительного покрова и широко используется для анализа состояния лесных сообществ.
</td>
<td><div class="center"><div class="thumb tnone"><div class="thumbinner" style="width:102px;"><a href="/images/wiki/landsat-bandcomb/Landsat-band1-543.jpg" class="image"><img alt="Landsat-band1-543.jpg" src="/images/wiki/landsat-bandcomb/Landsat-band1-543.jpg" decoding="async" width="100" height="85" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/landsat-bandcomb/Landsat-band1-543.jpg" class="internal" title="Увеличить"></a></div></div></div></div></div>
</td></tr>
<tr>
<td><div class="center"><div class="thumb tnone"><div class="thumbinner" style="width:102px;"><a href="/images/wiki/landsat-bandcomb/Landsat-band2-543.jpg" class="image"><img alt="Landsat-band2-543.jpg" src="/images/wiki/landsat-bandcomb/Landsat-band2-543.jpg" decoding="async" width="100" height="85" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/landsat-bandcomb/Landsat-band2-543.jpg" class="internal" title="Увеличить"></a></div></div></div></div></div>
</td></tr>
<tr>
<td><div class="center"><div class="thumb tnone"><div class="thumbinner" style="width:102px;"><a href="/images/wiki/landsat-bandcomb/D_v_kurbatskij_5-4-3.jpeg" class="image"><img alt="D v kurbatskij 5-4-3.jpeg" src="/images/wiki/landsat-bandcomb/D_v_kurbatskij_5-4-3.jpeg" decoding="async" width="100" height="100" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/landsat-bandcomb/D_v_kurbatskij_5-4-3.jpeg" class="internal" title="Увеличить"></a></div></div></div></div></div>
</td></tr>
<tr id="5-4-1">
<td rowspan="3">5,4,1
</td>
<td rowspan="3">6,5,2
</td>
<td rowspan="3">Комбинация похожа на <a href="#7-4-2">7-4-2</a>, здоровая растительность выглядит ярко зеленой, за исключением того, что эта комбинация лучше для анализа сельскохозяйственных культур.
</td>
<td><div class="center"><div class="thumb tnone"><div class="thumbinner" style="width:102px;"><a href="/images/wiki/landsat-bandcomb/Landsat-band1-541.jpg" class="image"><img alt="Landsat-band1-541.jpg" src="/images/wiki/landsat-bandcomb/Landsat-band1-541.jpg" decoding="async" width="100" height="85" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/landsat-bandcomb/Landsat-band1-541.jpg" class="internal" title="Увеличить"></a></div></div></div></div></div>
</td></tr>
<tr>
<td><div class="center"><div class="thumb tnone"><div class="thumbinner" style="width:102px;"><a href="/images/wiki/landsat-bandcomb/Landsat-band2-541.jpg" class="image"><img alt="Landsat-band2-541.jpg" src="/images/wiki/landsat-bandcomb/Landsat-band2-541.jpg" decoding="async" width="100" height="85" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/landsat-bandcomb/Landsat-band2-541.jpg" class="internal" title="Увеличить"></a></div></div></div></div></div>
</td></tr>
<tr>
<td><div class="center"><div class="thumb tnone"><div class="thumbinner" style="width:102px;"><a href="/images/wiki/landsat-bandcomb/D_v_kurbatskij_5-4-1.jpeg" class="image"><img alt="D v kurbatskij 5-4-1.jpeg" src="/images/wiki/landsat-bandcomb/D_v_kurbatskij_5-4-1.jpeg" decoding="async" width="100" height="100" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/landsat-bandcomb/D_v_kurbatskij_5-4-1.jpeg" class="internal" title="Увеличить"></a></div></div></div></div></div>
</td></tr>
<tr id="7-5-4">
<td rowspan="3">7,5,4
</td>
<td rowspan="3">7,6,5
</td>
<td rowspan="3">Эта комбинация не включает ни одного канала из видимого диапазона, и обеспечивает оптимальный анализ состояния атмосферы. Береговые линии четко различимы. Может быть использован для анализа текстуры и влажности почв. Растительность выглядит голубой.
</td>
<td><div class="center"><div class="thumb tnone"><div class="thumbinner" style="width:102px;"><a href="/images/wiki/landsat-bandcomb/Landsat-band1-754.jpg" class="image"><img alt="Landsat-band1-754.jpg" src="/images/wiki/landsat-bandcomb/Landsat-band1-754.jpg" decoding="async" width="100" height="85" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/landsat-bandcomb/Landsat-band1-754.jpg" class="internal" title="Увеличить"></a></div></div></div></div></div>
</td></tr>
<tr>
<td><div class="center"><div class="thumb tnone"><div class="thumbinner" style="width:102px;"><a href="/images/wiki/landsat-bandcomb/Landsat-band2-754.jpg" class="image"><img alt="Landsat-band2-754.jpg" src="/images/wiki/landsat-bandcomb/Landsat-band2-754.jpg" decoding="async" width="100" height="85" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/landsat-bandcomb/Landsat-band2-754.jpg" class="internal" title="Увеличить"></a></div></div></div></div></div>
</td></tr>
<tr>
<td><div class="center"><div class="thumb tnone"><div class="thumbinner" style="width:102px;"><a href="/images/wiki/landsat-bandcomb/D_v_kurbatskij_7-5-4.jpeg" class="image"><img alt="D v kurbatskij 7-5-4.jpeg" src="/images/wiki/landsat-bandcomb/D_v_kurbatskij_7-5-4.jpeg" decoding="async" width="100" height="100" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/landsat-bandcomb/D_v_kurbatskij_7-5-4.jpeg" class="internal" title="Увеличить"></a></div></div></div></div></div>
</td></tr>
<tr id="5-3-1">
<td rowspan="3">5,3,1
</td>
<td rowspan="3">6,4,2
</td>
<td rowspan="3">Эта комбинация показывает топографические текстуры, в то время как 7-3-1 позволяет различить горные породы.
</td>
<td><div class="center"><div class="thumb tnone"><div class="thumbinner" style="width:102px;"><a href="/images/wiki/landsat-bandcomb/Landsat-band1-531.jpg" class="image"><img alt="Landsat-band1-531.jpg" src="/images/wiki/landsat-bandcomb/Landsat-band1-531.jpg" decoding="async" width="100" height="85" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/landsat-bandcomb/Landsat-band1-531.jpg" class="internal" title="Увеличить"></a></div></div></div></div></div>
</td></tr>
<tr>
<td><div class="center"><div class="thumb tnone"><div class="thumbinner" style="width:102px;"><a href="/images/wiki/landsat-bandcomb/Landsat-band2-531.jpg" class="image"><img alt="Landsat-band2-531.jpg" src="/images/wiki/landsat-bandcomb/Landsat-band2-531.jpg" decoding="async" width="100" height="85" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/landsat-bandcomb/Landsat-band2-531.jpg" class="internal" title="Увеличить"></a></div></div></div></div></div>
</td></tr>
<tr>
<td><div class="center"><div class="thumb tnone"><div class="thumbinner" style="width:102px;"><a href="/images/wiki/landsat-bandcomb/D_v_kurbatskij_5-3-1.jpeg" class="image"><img alt="D v kurbatskij 5-3-1.jpeg" src="/images/wiki/landsat-bandcomb/D_v_kurbatskij_5-3-1.jpeg" decoding="async" width="100" height="100" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/landsat-bandcomb/D_v_kurbatskij_5-3-1.jpeg" class="internal" title="Увеличить"></a></div></div></div></div></div>
</td></tr></tbody></table>

В статье использованы материалы [James W. Quinn](http://web.pdx.edu/%7Eemch/ip1/bandcombinations.html).

Пример 3 подготовил и добавил [Д.В. Курбатский](https://vk.com/id116363370).
