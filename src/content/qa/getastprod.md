---
title: 'Производные продукты на базе данных ASTER'
ann: 'Описание типов данных создаваемых на базе ASTER'
created: 2004-12-31
authors:
  - name: 'Максим Дубинин'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=2'
forumThread: 217
---

На основе данных получаемых радиометром ASTER существует целая группа производных продуктов (второй уровень обработки - L2). Одним из наиболее близких исходным данным продуктов для использования в таких приложениях как: визуальное и автоматическое дешифрирование, анализ изменений и т.д. является **Ast07/09** - атмосферно скорректированные данные ASTER уровня обработки L1B (значения излучения на сенсоре), визуально мало отличающиеся от привычных исходных данных L1A, L1B. Главным отличием этих продуктов от сырых данных является отсутствие 3B канала, то есть производить из этих данных DEM'ы самим невозможно (но можно пользоваться Ast14DEM).

Так же через этот интерфейс можно получить следующие продукты:

| AST_04 | ASTER On-Demand L2 Brightness Temperature at the Sensor<br> Данные 5-ти каналов теплового диапазона (TIR) в единицах яркостной температуры на сенсоре. | [![](/images/weblink-small.gif)](http://asterweb.jpl.nasa.gov/content/03_data/01_Data_Products/release_brightness_temperature_2_5.htm)[![](/images/pdf.gif)](/docs/ast04_v2.3.pdf) |
| --- | --- | --- |
| AST_05 | ASTER On-Demand L2 Surface Emissivity<br> Данные 5-ти каналов теплового диапазона (TIR) в единицах теплового излучения. | [![](/images/weblink-small.gif)](http://asterweb.jpl.nasa.gov/content/03_data/01_Data_Products/release_surface_emissivity_product.htm)[![](/images/pdf.gif)](/docs/ast05.pdf) |
| AST_06V | ASTER On-Demand L2 Decorrelation Stretch VNIR<br> Специальная визуализация VNIR каналов. | <a href="/docs/ast04_v2.3.pdf"></a>[![](/images/weblink-small.gif)](http://asterweb.jpl.nasa.gov/content/03_data/01_Data_Products/release_decorrelation_stretch_2_5.htm)[![](/images/pdf.gif)](/docs/ast06.pdf) |
| AST_06S | ASTER On-Demand L2 Decorrelation Stretch SWIR<br> Специальная визуализация SWIR каналов. | <a href="/docs/ast04_v2.3.pdf"></a>[![](/images/weblink-small.gif)](http://asterweb.jpl.nasa.gov/content/03_data/01_Data_Products/release_decorrelation_stretch_2_5.htm)[![](/images/pdf.gif)](/docs/ast06.pdf) |
| AST_06T | ASTER On-Demand L2 Decorrelation Stretch TIR<br> Специальная визуализация TIR каналов. | <a href="/docs/ast04_v2.3.pdf"></a>[![](/images/weblink-small.gif)](http://asterweb.jpl.nasa.gov/content/03_data/01_Data_Products/release_decorrelation_stretch_2_5.htm)[![](/images/pdf.gif)](/docs/ast06.pdf) |
| AST_07 | ASTER On-Demand L2 Surface Reflectance<br> Атмосферно скорректированные данные. | <a href="/docs/ast04_v2.3.pdf"></a>[![](/images/weblink-small.gif)](http://asterweb.jpl.nasa.gov/content/03_data/01_Data_Products/release_aster_surface_reflectance.htm)[![](/images/pdf.gif)](/docs/ast07_v2.3.pdf) |
| AST_08 | ASTER On-Demand L2 Surface Kinetic Temperature<br> Данные 5-ти каналов теплового диапазона (TIR) в единицах температуры поверхности. | [![](/images/weblink-small.gif)](http://asterweb.jpl.nasa.gov/content/03_data/01_Data_Products/release_surface_kinetic_temperatur.htm)[![](/images/pdf.gif)](/docs/ast08.pdf) |
| AST_09 | ASTER Оn-Demand L2 Surface Radiance SWIR and VNIR<br> Атмосферно скорректированные данные SWIR и VNIR каналов. | <a href="/docs/ast04_v2.3.pdf"></a>[![](/images/weblink-small.gif)](http://asterweb.jpl.nasa.gov/content/03_data/01_Data_Products/release_aster_surface_reflectance.htm)[![](/images/pdf.gif)](/docs/ast09-vnir-swir.pdf) |
| AST_09T | ASTER On-Demand L2 Surface Radiance TIR<br> Атмосферно скорректированные данные TIR каналов. | [![](/images/weblink-small.gif)](http://asterweb.jpl.nasa.gov/products/RN_surface_leaving_radiance-TIR.htm)[![](/images/pdf.gif)](/docs/ast09-tir.pdf) |
| AST13POL | ASTER On-Demand L2 Polar Cloud and Surface Classification<br> Нейросетевая классификация данных на классы: вода, снег\\лед, облачность, суша, морской лед, голая земля и т.д. | [![](/images/weblink-small.gif)](http://asterweb.jpl.nasa.gov/content/03_data/01_Data_Products/release_Polar_Cloud_Class.htm)<a href="http://asterweb.jpl.nasa.gov/products/RN_surface_leaving_radiance-TIR.htm"></a> |
| AST14DEM | ASTER Digital Elevation Model (Absolute)<br> Цифровая модель рельефа в абсолютных значения высоты (требует контрольных точек). | <a href="http://asterweb.jpl.nasa.gov/products/RN_surface_leaving_radiance-TIR.htm"></a>[![](/images/weblink-small.gif)](http://asterweb.jpl.nasa.gov/content/03_data/01_Data_Products/release_DEM_absolute.htm)<a href="http://asterweb.jpl.nasa.gov/products/release_DEM_absolute.htm"></a>[![](/images/pdf.gif)](/docs/ast14.pdf) |
| AST14DEM | ASTER Digital Elevation Model (Relative)<br> Цифровая модель рельефа в относительных значения высоты (не требует контрольных точек). | <a href="http://asterweb.jpl.nasa.gov/products/RN_surface_leaving_radiance-TIR.htm"></a>[![](/images/weblink-small.gif)](http://asterweb.jpl.nasa.gov/content/03_data/01_Data_Products/release_DEM_relative.htm)<a href="http://asterweb.jpl.nasa.gov/products/release_DEM_relative.htm"></a>[![](/images/pdf.gif)](/docs/ast14.pdf) |

**Комплектация данных**

Комплектация данных зависит от типа продукта. Для Ast07 - это данные 9-ти спектральных диапазонов (каналов), соответственно VNIR и SWIR группы. Данные TIR (10-14 каналы) в данный набор данных НЕ входят, они распространяются отдельно и представляют собой продукт Ast09. VNIR и SWIR каналы распространяются отдельными файлами с расширениями **hdf0** и **hdf1** соответственно.

**Импорт данных**

Импорт данных проще всего осуществить с помощью [программы ImgImporter](/programs/imgimporter). Программа распространяется бесплатно. Будем благодарны за любую информацию о вашем опыте и работе программы.
