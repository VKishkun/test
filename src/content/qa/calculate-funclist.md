---
title: 'Список функций доступных через калькулятор значений (Calculate)'
ann: 'Перечень основных функций с описанием и примерами'
created: 2005-12-04
authors:
  - name: 'Сергей Шаповалов'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=12'
forumThread: 722
---

В списке содержащемся в окне инструмента Калькулятор значений (Calculate) входят не все функции, существует также некоторое количество других, в этот список не входящих. Этот список приводит перечень функций, которые можно использовать с помощью Калькулятора значений, как содержащихся в его окне, так и дополнительных (например Replace).

Функции разбиты на следующие блоки:

- Операции с числовыми значениями
- Операции со строковыми значениями
- Операции со значениями даты и времени
- Таблица цветов
- Константы конвертирования

У многих из приводимых функций есть ряд настраиваемых параметров.

Более подробную информацию и примеры можно получить в справочной системе  **Visual Basic for Applications**, который присутствует в системе, если у вас установлен ArcGIS. Для получения подробной справки по каждой функции в ArcGIS yажмите  **Alt+F11** или выберите **Tools\\Macros\\Visual Basic Editor**. Откроется окно редактора **VBA**. Нажмите  **F1** и в появившейся справочной системе перейдите на закладку  **Index** в поле ввода введие имя интересующей функции. Например, **Abs Function.**

''''<i>**Операции с числовыми значениями** </i>

<table width="95%" align="center">
<tbody><tr bgcolor="#CCCCCC">
<td width="30%" valign="middle">
<center><b> Функция</b></center>
</td>
<td width="40%">
<center><b>Действие</b></center>
</td>
<td width="30%">
<center><b> Пример</b></center>
</td></tr>
<tr>
<td width="30%" valign="middle">
<center><b> Abs()</b></center>
</td>
<td width="40%">
<p>Возвращает абсолютное значение
</p>
</td>
<td width="30%">
<center> abs(-3.14) = 3.14</center>
</td></tr>
<tr>
<td width="30%" valign="middle">
<center><b> Atn() </b></center>
</td>
<td width="40%">
<p>Возвращает арктангенс
</p>
</td>
<td width="30%">
<center> 4 * Atn(1) = Pi </center>
</td></tr>
<tr>
<td width="30%" valign="middle">
<center><b> Cos() </b></center>
</td>
<td width="40%">
<p>Возвращает косинус
</p>
</td>
<td width="30%">
<center> cos(0.27)</center>
</td></tr>
<tr>
<td width="30%" valign="middle">
<center><b> Exp() </b></center>
</td>
<td width="40%">
<p>Возвращает экспоненту
</p>
</td>
<td width="30%">
<center>exp(0.27)</center>
</td></tr>
<tr>
<td width="30%" valign="middle">
<center><b> Fix() </b></center>
</td>
<td width="40%">
<p>Возвращает целое число, округленное в меньшую сторону
</p>
</td>
<td width="30%">
<center> fix(-2.5) = -2</center>
</td></tr>
<tr>
<td width="30%" valign="middle">
<center><b> Int() </b></center>
</td>
<td width="40%">
<p>Возвращает целое число, округленное в большую сторону
</p>
</td>
<td width="30%">
<center> int(-2.5) = -3</center>
</td></tr>
<tr>
<td width="30%" valign="middle">
<center><b> Log() </b></center>
</td>
<td width="40%">
<p>Возвращает логарифм
</p>
</td>
<td width="30%">
<center> log(0.27)</center>
</td></tr>
<tr>
<td width="30%" valign="middle">
<center><b>Sin()</b></center>
</td>
<td width="40%">
<p>Возвращает синус
</p>
</td>
<td width="30%">
<center>sin(0.27)</center>
</td></tr>
<tr>
<td width="30%" valign="middle">
<center><b>Sqr()</b></center>
</td>
<td width="40%">
<p>Возвращает квадратный корень
</p>
</td>
<td width="30%">
<center>sqr(0.27)</center>
</td></tr>
<tr>
<td width="30%" valign="middle">
<center><b>Tan()</b></center>
</td>
<td width="40%">
<p>Возвращает тангенс
</p>
</td>
<td width="30%">
<center>tan(0.27)</center>
</td></tr></tbody></table>

**Операции с строковыми значениями**

<table width="95%" align="center">
<tbody><tr bgcolor="#CCCCCC">
<td width="30%" valign="middle">
<center><b> Функция</b></center>
</td>
<td width="40%">
<center><b>Действие</b></center>
</td>
<td width="30%">
<center><b> Пример</b></center>
</td></tr>
<tr>
<td width="30%" valign="middle">
<center><b> Asc() </b></center>
</td>
<td width="40%">
<p>Возвращает ANSI код символа
</p>
</td>
<td width="30%">
<center> asc("s") = 115</center>
</td></tr>
<tr>
<td width="30%" valign="middle">
<center><b> Chr() </b></center>
</td>
<td width="40%">
<p>Возвращает символ соответствующий коду
</p>
</td>
<td width="30%">
<center> chr(115) = "s"</center>
</td></tr>
<tr>
<td width="30%" valign="middle">
<center><b> Format() </b></center>
</td>
<td width="40%">
<p>Возвращает значение в соответствии с инструкциями содержащимися в выражении, приведенное к некоторому формату
</p>
</td>
<td width="30%" valign="top">
<p>MyTime = #17:04:23# <br> Format(MyTime, "h:m:s") = "17:4:23"
</p>
</td></tr>
<tr>
<td width="30%" valign="middle">
<center><b> IntStr() </b></center>
</td>
<td width="40%">
<p>Возвращает номер символа в строке с которого начинается исходная подстрока
</p>
</td>
<td width="30%">
<center> InStr(1,"test","e") = 2 </center>
</td></tr>
<tr>
<td width="30%" valign="middle">
<center><b> Lcase() </b></center>
</td>
<td width="40%">
<p>Преобразует символы строки в строчные
</p>
</td>
<td width="30%">
<center>Lcase("ПРивЕТ") = "привет"</center>
</td></tr>
<tr>
<td width="30%" valign="middle">
<center><b> Left() </b></center>
</td>
<td width="40%">
<p>Возвращает часть строки слева длинной N символов
</p>
</td>
<td width="30%">
<center>Left("Привет",3) = "При"</center>
</td></tr>
<tr>
<td width="30%" valign="middle">
<center><b> Len() </b></center>
</td>
<td width="40%">
<p>Возвращает длину строки
</p>
</td>
<td width="30%">
<center>Len("Привет") = 6 </center>
</td></tr>
<tr>
<td width="30%" valign="middle">
<center><b> Ltrim() </b></center>
</td>
<td width="40%">
<p>Удаляет пробелы в начале строки
</p>
</td>
<td width="30%">
<center>Ltrim(" Привет") = "Привет"</center>
</td></tr>
<tr>
<td width="30%" valign="middle">
<center><b> Mid() </b></center>
</td>
<td width="40%">
<p>Возвращает часть строки начиная с позиции "начало" и длиной N символов
</p>
</td>
<td width="30%">
<center>Mid("Привет",3,2) = "ве"</center>
</td></tr>
<tr>
<td width="30%" valign="middle">
<center><b> QBColor() </b></center>
</td>
<td width="40%">
<p>Возвращает представление кода RGB цвета с помощью [calculate-funclist.html#color кодовой таблицы цветов]<b> </b>
</p>
</td>
<td width="30%">
<center>MyForm.BackColor = QBColor(ColorCode)</center>
</td></tr>
<tr>
<td width="30%" valign="middle">
<center><b> Right() </b></center>
</td>
<td width="40%">
<p>Возвращает часть строки справа длинной N символов
</p>
</td>
<td width="30%">
<center>Right("Привет",3) = "вет"</center>
</td></tr>
<tr>
<td width="30%" valign="middle">
<center><b> Rtrim() </b></center>
</td>
<td width="40%">
<p>Удаляет пробелы в конце строки
</p>
</td>
<td width="30%">
<center>Rtrim("Привет ") = "Привет"</center>
</td></tr>
<tr>
<td width="30%" valign="middle">
<center><b> Space() </b></center>
</td>
<td width="40%">
<p>Строка из (число) пробелов
</p>
</td>
<td width="30%">
<center>Space(5) = "     " </center>
</td></tr>
<tr>
<td width="30%" valign="middle">
<center><b> StrConv() </b></center>
</td>
<td width="40%">
<p>Конвертирует строку в соответствии с [calculate-funclist.html#param задаными параметрами<b> </b>]
</p>
</td>
<td width="30%">
<center>StrConv("ABCDEFG", vbFromUnicode)</center>
</td></tr>
<tr>
<td width="30%" valign="middle">
<center><b> String() </b></center>
</td>
<td width="40%">
<p>Возвращает строку из N повторяющихся символов
</p>
</td>
<td width="30%">
<center>String(5,"A") = "AAAAA"</center>
</td></tr>
<tr>
<td width="30%" valign="middle">
<center><b> Trim() </b></center>
</td>
<td width="40%">
<p>Удаляет начальные и конечные пробелы
</p>
</td>
<td width="30%">
<center>Trim(" Привет ") = "Привет"</center>
</td></tr>
<tr>
<td width="30%" valign="middle">
<center><b> Ucase()</b></center>
</td>
<td width="40%">
<p>Преобразует символы строки в заглавные буквы
</p>
</td>
<td width="30%">
<center>Ucase("ПРивЕТ ") = "ПРИВЕТ"</center>
</td></tr>
<tr>
<td width="30%" valign="middle">
</td>
<td width="40%">
<p>Заменяет подстроку в строке на другую строку
</p>
</td>
<td width="30%">
<p>Replace("ABC", "BC", "DC") = "ADC"
</p>
</td></tr></tbody></table>

**Операции со значениями даты и времени**

<table width="95%" align="center">
<tbody><tr bgcolor="#CCCCCC">
<td width="30%" valign="middle">
<center><b> Функция</b></center>
</td>
<td width="40%">
<center><b>Действие</b></center>
</td>
<td width="30%">
<center><b> Пример</b></center>
</td></tr>
<tr>
<td width="30%">
<center><b> Date() </b></center>
</td>
<td width="40%">
<p>Возвращает текущую дату
</p>
</td>
<td width="30%">
<p>Date() = текущая дата
</p>
</td></tr>
<tr>
<td width="30%">
<center><b> DateAdd() </b></center>
</td>
<td width="40%">
<p>Возвращает дату через определенный интервал времени относительно начального
</p>
</td>
<td width="30%">
<p>DateAdd("m", 5, "12.10.1985") = "12.03.1986"
</p>
</td></tr>
<tr>
<td width="30%">
<center><b> DateDiff() </b></center>
</td>
<td width="40%">
<p>Возвращает разницу между двумя датами.
</p>
</td>
<td width="30%">
<p>DateDiff("d", Now, "12.10.1985") = -7358
</p>
</td></tr>
<tr>
<td width="30%">
<center><b> DatePart() </b></center>
</td>
<td width="40%">
<p>Возвращает часть даты\времени
</p>
</td>
<td width="30%">
<p>DatePart("yyyy", "12.10.1985") = 1985
</p>
</td></tr>
<tr>
<td width="30%">
<center><b> Now()</b></center>
</td>
<td width="40%">
<p>Возвращает текущую системную дату и время
</p>
</td>
<td width="30%">
<p>Now() = текущая системная дата и время
</p>
</td></tr></tbody></table>

''''<i>**Таблица цветов**</i>

<table cellspacing="4" align="center">
<tbody><tr bgcolor="#CCCCCC">
<td width="13%">
<center><b> Number </b></center>
</td>
<td width="27%">
<center><b> Color </b></center>
</td>
<td width="15%">
<center><b> Number </b></center>
</td>
<td width="39%">
<center><b> Color </b></center>
</td></tr>
<tr>
<td width="13%">
<center> 0 </center>
</td>
<td width="27%">
<center> Black </center>
</td>
<td width="15%">
<center> 8 </center>
</td>
<td width="39%">
<center> Gray </center>
</td></tr>
<tr>
<td width="13%">
<center> 1 </center>
</td>
<td width="27%">
<center> Blue </center>
</td>
<td width="15%">
<center> 9 </center>
</td>
<td width="39%">
<center> Light Blue </center>
</td></tr>
<tr>
<td width="13%">
<center> 2 </center>
</td>
<td width="27%">
<center> Green </center>
</td>
<td width="15%">
<center> 10 </center>
</td>
<td width="39%">
<center> Light Green </center>
</td></tr>
<tr>
<td width="13%">
<center> 3 </center>
</td>
<td width="27%">
<center> Cyan </center>
</td>
<td width="15%">
<center> 11 </center>
</td>
<td width="39%">
<center> Light Cyan </center>
</td></tr>
<tr>
<td width="13%">
<center> 4 </center>
</td>
<td width="27%">
<center> Red </center>
</td>
<td width="15%">
<center> 12 </center>
</td>
<td width="39%">
<center> Light Red </center>
</td></tr>
<tr>
<td width="13%">
<center> 5 </center>
</td>
<td width="27%">
<center> Magenta </center>
</td>
<td width="15%">
<center> 13 </center>
</td>
<td width="39%">
<center> Light Magenta </center>
</td></tr>
<tr>
<td width="13%">
<center> 6 </center>
</td>
<td width="27%">
<center> Yellow </center>
</td>
<td width="15%">
<center> 14 </center>
</td>
<td width="39%">
<center> Light Yellow </center>
</td></tr>
<tr>
<td width="13%">
<center> 7 </center>
</td>
<td width="27%">
<center> White </center>
</td>
<td width="15%">
<center> 15 </center>
</td>
<td width="39%">
<center> Bright White </center>
</td></tr></tbody></table>

''''<i>**Константы конвертирования**</i>

<table width="95%" cellspacing="4" align="center">
<tbody><tr bgcolor="#CCCCCC">
<td width="18%">
<center><b> Constant </b></center>
</td>
<td width="7%">
<center><b> Value </b></center>
</td>
<td width="72%">
<center><b> Description </b></center>
</td></tr>
<tr>
<td width="18%">
<p><b> vbUpperCase</b>
</p>
</td>
<td width="7%">
<p>1
</p>
</td>
<td width="72%">
<p>Конвертирует символы строки в верхний регистр
</p>
</td></tr>
<tr>
<td width="18%">
<p><b> vbLowerCase</b>
</p>
</td>
<td width="7%">
<p>2
</p>
</td>
<td width="72%">
<p>Конвертирует символы строки в нижний регистр
</p>
</td></tr>
<tr>
<td width="18%">
<p><b> vbProperCase</b>
</p>
</td>
<td width="7%">
<p>3
</p>
</td>
<td width="72%">
<p>Конвертирует первый символ каждого слова строки в верхний регистр
</p>
</td></tr>
<tr>
<td width="18%">
<p><b> vbWide</b>
</p>
</td>
<td width="7%">
<p>4
</p>
</td>
<td width="72%">
<p>Конвертирует однобайтные символы строки в двухбайтные
</p>
</td></tr>
<tr>
<td width="18%">
<p><b> vbNarrow</b>
</p>
</td>
<td width="7%">
<p>8
</p>
</td>
<td width="72%">
<p>Конвертирует двухбайтные символы строки в однобайтные
</p>
</td></tr>
<tr>
<td width="18%">
<p><b> vbKatakana</b>
</p>
</td>
<td width="7%">
<p>16
</p>
</td>
<td width="72%">
<p>Конвертирует символы Хирагана строки в символы Катакана
</p>
</td></tr>
<tr>
<td width="18%">
<p><b> vbHiragana</b>
</p>
</td>
<td width="7%">
<p>32
</p>
</td>
<td width="72%">
<p>Конвертирует символы Хирагана строки в символы Катакана
</p>
</td></tr>
<tr>
<td width="18%">
<p><b> vbUnicode</b>
</p>
</td>
<td width="7%">
<p>64
</p>
</td>
<td width="72%">
<p>Конвертирует строку в Unicode используя кодовую страницу по умолчанию (недоступно на Macintosh)
</p>
</td></tr>
<tr>
<td width="18%">
<p><b> vbFromUnicode</b>
</p>
</td>
<td width="7%">
<p>128
</p>
</td>
<td width="72%">
<p>Конвертирует строку из Unicode в кодовую страницу по умолчанию (недоступно на Macintosh)
</p>
</td></tr></tbody></table>

Если у вас есть замечания, предложения или иные пути решения обсуждаемых проблем - будем рады добавить недостающую информацию к этой статье.
