---
title: 'Настройка стиля отображения вершин и виртуальных узлов редактируемого объекта в OpenLayers'
ann: 'В статье рассмотрен вопрос решения проблемы, связанной с устранением дублирующихся подписей объектов в режиме редактирования.'
created: 2012-06-29
authors:
  - name: 'Денис Рыков'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=6901'
forumThread: 10997
---

Контрол OpenLayers.Control.ModifyFeature предназначен для изменения геометрий векторных объектов. По умолчанию данный контрол работает в режиме [RESHAPE](http://dev.openlayers.org/releases/OpenLayers-2.12/doc/apidocs/files/OpenLayers/Control/ModifyFeature-js.html#OpenLayers.Control.ModifyFeature.RESHAPE), который позволяет изменять положение вершин редактируемого объекта. Выглядит это следующим образом:

<div class="thumb tnone"><div class="thumbinner" style="width:516px;"><a href="/images/wiki/openlayers-modify-style/Modify-01.png" class="image"><img alt="" src="/images/wiki/openlayers-modify-style/Modify-01.png" decoding="async" width="514" height="258" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/openlayers-modify-style/Modify-01.png" class="internal" title="Увеличить"></a></div><center>Объект в режиме редактирования</center></div></div></div>

Полупрозрачные круги - это так называемые виртуальные узлы, располагающиеся в центре рёбер и доступные для перетягивания. На первый взгляд всё хорошо, всё работает. А теперь давайте попробуем включить на редактирование какой-нибудь объект, в стиле отображения слоя которого используется подпись. В этом случае редактируемый объект приобретает вот такой вид и редактировать его становится практически невозможно:

<div class="thumb tnone"><div class="thumbinner" style="width:517px;"><a href="/images/wiki/openlayers-modify-style/Modify-02.png" class="image"><img alt="" src="/images/wiki/openlayers-modify-style/Modify-02.png" decoding="async" width="515" height="258" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/openlayers-modify-style/Modify-02.png" class="internal" title="Увеличить"></a></div><center>Дублирующиеся подписи объектов в режиме редактирования</center></div></div></div>

Это происходит потому что и виртуальные узлы и сами вершины отрисовываются стилем самого слоя. Очевидным решением данной проблемы является определение отдельного стиля для отрисовки вершин и виртуальных узлов.

Посмотрим, что нам в этом направлении предлагает API OpenLayers. Согласно документации у ModifyFeature есть 2 свойства, позволяющих управлять внешним видом вершин и виртуальных узлов: [virtualStyle](http://dev.openlayers.org/releases/OpenLayers-2.12/doc/devdocs/files/OpenLayers/Control/ModifyFeature-js.html#OpenLayers.Control.ModifyFeature.virtualStyle) и [vertexRenderIntent](http://dev.openlayers.org/releases/OpenLayers-2.12/doc/devdocs/files/OpenLayers/Control/ModifyFeature-js.html#OpenLayers.Control.ModifyFeature.vertexRenderIntent).

Фактически, vertexRenderIntent - это ключ, по которому доступно описание стиля (внутри карты стилей (styleMap) слоя), которым будут отрисовываться вершины. По умолчанию в OpenLayers векторный слой создаётся с картой стилей, содержащей описание 4-х предустановленных стилей:

```javascript
layer.styleMap.styles["default"]
layer.styleMap.styles["delete"]
layer.styleMap.styles["select"]
layer.styleMap.styles["temporary"]
```

При создании слоя мы можем переопределить значение styleMap, указав только нужные стили и сконфигурировав их соответствующим образом (например, добавив вывод подписей). Предположим, наш слой содержит 4 вышеописанных предустановленных стиля, причём стиль "default" переопределён и содержит вывод подписей. Таким образом, чтобы при редактировании объекта его узлы не подписывались - их нужно отрисовывать любым из стилей, в описание которого отсутствует вывод подписей. Например, их можно отрисовать стилем "temporary", указав его при создании контрола:

```javascript
new OpenLayers.Control.ModifyFeature(layer, {vertexRenderIntent: "temporary"});
```

<div class="thumb tnone"><div class="thumbinner" style="width:516px;"><a href="/images/wiki/openlayers-modify-style/Modify-03.png" class="image"><img alt="" src="/images/wiki/openlayers-modify-style/Modify-03.png" decoding="async" width="514" height="259" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/openlayers-modify-style/Modify-03.png" class="internal" title="Увеличить"></a></div><center>Объект в режиме редактирования, свойство vertexRenderIntent контрола ModifyFeature установлено в значение "temporary"</center></div></div></div>

Если нас не устраивает стиль "temporary", мы можем использовать любой другой, указанный в styleMap слоя:

```javascript
var vertexStyle = {
    strokeColor: "#ff0000",
    fillColor: "#ff0000",
    strokeOpacity: 1,
    strokeWidth: 2,
    pointRadius: 3,
    graphicName: "cross"
}

var styleMap = new OpenLayers.StyleMap({
    "default": OpenLayers.Feature.Vector.style['default'],
    "vertex": vertexStyle
}, {extendDefault: false});

var layer = new OpenLayers.Layer.Vector('features', {styleMap: styleMap});
map.addControl(new OpenLayers.Control.ModifyFeature(layer, {vertexRenderIntent: "vertex"}));
```

<div class="thumb tnone"><div class="thumbinner" style="width:363px;"><a href="/images/wiki/openlayers-modify-style/Modify-04.png" class="image"><img alt="" src="/images/wiki/openlayers-modify-style/Modify-04.png" decoding="async" width="361" height="299" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/openlayers-modify-style/Modify-04.png" class="internal" title="Увеличить"></a></div><center>Использование собственного vertexRenderIntent</center></div></div></div>

Опция [extendDefault](http://dev.openlayers.org/releases/OpenLayers-2.12/doc/devdocs/files/OpenLayers/StyleMap-js.html#OpenLayers.StyleMap.extendDefault) очень важна, если значение extendDefault равно true (по умолчанию), то во время рендеринга используемый стиль будет расширять стиль "default", если false - то использоваться как независимый стиль.

Как можно увидеть из рисунка виртуальные узлы отрисовываются в этом случае случае точно таким же стилем, что и вершины, только с другой прозрачностью заливки и обводки.

Если же мы хотим чтобы стиль отрисовки виртуальных узлов не базировался на стиле вершин, мы можем задать его отдельно:

```javascript
var virtual = {
    strokeColor: "#00ff00",
    fillColor: "#00ff00",
    strokeOpacity: 1,
    strokeWidth: 2,
    pointRadius: 5,
    graphicName: "triangle"
};

map.addControl(new OpenLayers.Control.ModifyFeature(vectors, {vertexRenderIntent: "vertex", virtualStyle: virtual}));
```

<div class="thumb tnone"><div class="thumbinner" style="width:370px;"><a href="/images/wiki/openlayers-modify-style/Modify-05.png" class="image"><img alt="" src="/images/wiki/openlayers-modify-style/Modify-05.png" decoding="async" width="368" height="293" class="thumbimage"></a>  <div class="thumbcaption"><div class="magnify"><a href="/images/wiki/openlayers-modify-style/Modify-05.png" class="internal" title="Увеличить"></a></div><center>Совместное использование vertexRenderIntent и virtualStyle</center></div></div></div>

Конечно, существуют и другие решения описанной проблемы, [например](http://gis.stackexchange.com/a/20136/3420), однако предложенный выше подход видится более общим и поэтому правильным.
