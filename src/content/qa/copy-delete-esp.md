---
title: 'Borrando y copiando mapas en formato vectorial y raster fisicamente y de las Tablas de Contenido (TOC) en ArcView'
ann: 'Pequeсa extension en ArcView-GIS para manipular sencillamente mapas en Tablas de Contenido'
created: 2002-12-08
authors:
  - name: 'Максим Дубинин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2'
forumThread: 1033
---

\* TOC - Tablas de contenido: Porcion de la ventana "View" en donde todas las operaciones sobre mapas son ejecutadas.

[Esta extension](/programs/avenue/copyfiles.zip) puede ser util si se esta trabajando con grandes cantidades de mapas raster y vector en Tablas de contenido. Algunas veces es necesario remover no solo los mapas seleccionados de Tablas de Contenido, sino tambien requerimos borrarlos fisicamente del disco. Esta es una tarea comun en el proceso de seleccion de datos a partir de Sensores Remotos. Asi mismo, la extension puede ser utilizada para copiar los mapas seleccionados y sus archivos asociados en diferentes folders.

![](/images/copy-delete-01.gif)

Esta extension es diferente de la funcion estandar de ArcView "Manage Data Sources", a diferencia de aquella, la extension que presentamos aqui trabaja directamente con las Tablas de Contenido, en la practica esto significa que, despues de seleccionar el tema en la Tabla de Contenido no es necesario ubicar el tema en la lista de archivos que aparece en el dialogo de "Manage Data Sources". Por lo tanto lo unico necesario es seleccionar el mapa o mapas deseados y escoger la operacion (copiar o borrar).

Esta extension permite:

1\. Copiar en diferentes folders archivos raster/vector incluyendo mapas de Analisis de Imagenes completos con sus archivos anexos \*.avl, aux, rrd, sbn, sbx, tfw ![](/images/copy-delete-02.gif).

2\. Borrar de las Tablas de Contenido (y fisicamente del disco duro) mapas raster/vectoriales seleccionados, excluyendo mapas de Analisis de Imagenes ![](/images/copy-delete-03.gif).
