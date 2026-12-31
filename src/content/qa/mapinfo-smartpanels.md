---
title: 'Расширение функциональности MapInfo на основе SmartPanels'
ann: 'В данной статье речь пойдет об утилите SmartPanels для MapInfo, позволяющей достаточно просто интегрировать в MapInfo пользовательские специализированные приложения или приложения, расширяющие функциональность MapInfo.'
created: 2018-03-21
authors:
  - name: 'wasposa'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=19867'
forumThread: 23925
---

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Описание](#Описание)
  - [1.1 Примечания](#Примечания)
- [2 Примеры реализации](#Примеры_реализации)
  - [2.1 Примечания](#Примечания_2)
- [3 Пример создания плагина для SmartPanel](#Пример_создания_плагина_для_SmartPanel)
- [4 Заключение](#Заключение)

## <a id="Описание"></a>Описание

В данной статье речь пойдет об утилите SmartPanels для MapInfo, позволяющей достаточно просто интегрировать в MapInfo пользовательские специализированные приложения или приложения, расширяющие функциональность MapInfo.

MapInfo имеет штатный язык программирования MapBasic, который позволяет автоматизировать практически все операции MapInfo. Всем хорош MapBasic, пока дело не доходит до создания с его помощью достаточно развитого пользовательского интерфейса. Тут возникает сразу несколько проблем:

- большая трудоемкость при создании и размещении элементов управления.<sup id="cite_ref-1" class="reference"><a href="#cite_note-1">&#91;1&#93;</a></sup>
- невозможность создавать немодальные окна;
- ограниченный набор элементов управления состоящий всего из 15 элементов.

С другой стороны, существует достаточно широкий класс задач, где развитой пользовательский интерфейс просто необходим. В качестве характерного примера можно привести тот же кадастровый учет, в котором необходимо отображать большое количество разнообразной информации, привязанной к одному участку.

Разработчиками предпринимались различные попытки обойти ограничения MapBasic. К ним можно отнести создание визуальных редакторов диалогов (своеобразные IDE), реализация функционала MapInfo в среде MSAccess с использованием MapX, динамическое связывание MapInfo и MSAccess посредством механизма DDE и т.п. Но какого-то универсального инструмента не существовало. Точнее он был. Однако для его использования необходимо было быть специалистом в C++, а точнее хорошо разбираться в тонкостях создания библиотек DLL (разработка, подключение их в MapBasic, вызов из них внешних подпрограммы и пр.) что, согласитесь, для прикладного программиста MapBasic не является характерным.

Ситуация изменилась коренным образом с выходом утилиты SmartPanels, разработанной специалистами компании ЭСТИ МАП.<sup id="cite_ref-2" class="reference"><a href="#cite_note-2">&#91;2&#93;</a></sup> Разработка данной утилиты стала возможной, благодаря переходу MapInfo начиная с версии 9.5 на платформу Microsoft .NET. С помощью этой утилиты стало возможным быстро подключать (регистрировать) к MapInfo пользовательские приложения, созданные на любом из языков семейства .NET. Утилита является, как бы, посредником между MapInfo и внешним приложением. При этом для разработки прикладного решения не требуется установленного компилятора MapBasic. Все что нужно–это установленная утилита SmartPanel и среда разработки MSVisualStudio.

#### <a id="Примечания"></a>Примечания

<div class="mw-references-wrap"><ol class="references">
<li id="cite_note-1"><span class="mw-cite-backlink"><a href="#cite_ref-1">↑</a></span> <span class="reference-text">В качестве примера можно привести ситуацию, когда в уже созданный диалог с большим количеством элементов управления нужно внести новые или изменить расположение существующих элементов управления.</span>
</li>
<li id="cite_note-2"><span class="mw-cite-backlink"><a href="#cite_ref-2">↑</a></span> <span class="reference-text"> Официальный дистрибьютер MapInfo в России и СНГ</span>
</li>
</ol></div>

## <a id="Примеры_реализации"></a>Примеры реализации

Для наглядного представления о том, что представляет из себя SmartPanels, приведем примеры четырех плагинов. Первые два поставляются в качестве примеров вместе со SmartPanels и представляет собой плагины общего назначения, т.е. расширяющие стандартные возможности MapInfo. Первый из них - «Вкладки» вносит полезное дополнение к пользовательскому интерфейсу MapInfo. Так при развернутых окнах, в верхней части окон появляются вкладки с именами документов и переключения между ними становится намного удобнее.<sup id="cite_ref-3" class="reference"><a href="#cite_note-3">&#91;1&#93;</a></sup> Вторым дополнением к пользовательскому интерфейсу <sup id="cite_ref-4" class="reference"><a href="#cite_note-4">&#91;2&#93;</a></sup> является возможность «прикреплять» панели к одной из сторон окна MapInfo с помощью соответствующих инструментов, отображающихся при перемещении панелей. Если ко одной стороне будет прикреплено несколько панелей, то они также будут отображаться в виде вкладок.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/mapinfo-smartpanels/SmartPanels_img1.png" class="image"><img alt="" src="/images/wiki/mapinfo-smartpanels/SmartPanels_img1.png" decoding="async" width="700" height="541" class="thumbimage"></a>  <div class="thumbcaption">Вкладки документов и прикрепляемые панели.</div></div></div>

Второй плагин – «Информация». Его задачей является отображение и редактирование информации по выбранному объекту в настраиваемой пользователем форме. При первом запуске он ничем не отличается от стандартного окна информации MapInfo.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/mapinfo-smartpanels/SmartPanels_img2.png" class="image"><img alt="" src="/images/wiki/mapinfo-smartpanels/SmartPanels_img2.png" decoding="async" width="700" height="468" class="thumbimage"></a>  <div class="thumbcaption">Вид окна "Информация" SmaprtPanels.</div></div></div>

Но вызвав с помощью правой клавиши мыши контекстное меню, можно открыть визуальный редактор экранной формы и настроить представление информации в соответствии со своими потребностями. Кроме этого он позволяет определять для полей списки предопределенных значений, т.е. определять словари. Причем эти списки можно создавать как непосредственно в дизайнере форм, так и в обычных таблицах MapInfo или таблицах базы данных, указывая при этом ссылку на них в дизайнере форм. Это значительно ускоряет ввод и редактирование данных, помогая избежать многих ошибок.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/mapinfo-smartpanels/SmartPanels_img3.png" class="image"><img alt="" src="/images/wiki/mapinfo-smartpanels/SmartPanels_img3.png" decoding="async" width="700" height="488" class="thumbimage"></a>  <div class="thumbcaption">Настройка окна "Информация"</div></div></div>

Остальные два плагина были созданы под конкретные проекты. Первый из них предназначен для отображения данных переписи населения. Задача состояла в представлении данных переписи населения в различных разрезах. В MapInfo имелся слой с населенными пунктами и имелась база данных с результатами переписи. Плагин выполняет две основные задачи:

- получает от MapInfo уникальный код населенного пункта (код ОКАТО), осуществлял выборку данных из БД их интерпретацию и представление.
- передает MapInfo команду на позиционирование окна карты в центре с выбранным пользователем в иерархическом списке населенным пунктом.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/mapinfo-smartpanels/SmartPanels_img4.png" class="image"><img alt="" src="/images/wiki/mapinfo-smartpanels/SmartPanels_img4.png" decoding="async" width="700" height="494" class="thumbimage"></a>  <div class="thumbcaption">Выбранный населенный пункт (ОКАТО) в центре карты.</div></div></div>

При использовании специального инструмента «Информация» при выборе населенного пункта на карте происходит отображение информации в различных разрезах

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/mapinfo-smartpanels/SmartPanels_img5.png" class="image"><img alt="" src="/images/wiki/mapinfo-smartpanels/SmartPanels_img5.png" decoding="async" width="700" height="512" class="thumbimage"></a>  <div class="thumbcaption">Представление результатов  переписи населения в иерархическом списке.</div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/mapinfo-smartpanels/SmartPanels_img6.png" class="image"><img alt="" src="/images/wiki/mapinfo-smartpanels/SmartPanels_img6.png" decoding="async" width="700" height="478" class="thumbimage"></a>  <div class="thumbcaption">Представление результатов  переписи населения в виде круговой диаграммы.</div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/mapinfo-smartpanels/SmartPanels_img7.png" class="image"><img alt="" src="/images/wiki/mapinfo-smartpanels/SmartPanels_img7.png" decoding="async" width="700" height="478" class="thumbimage"></a>  <div class="thumbcaption">Представление результатов  переписи населения в виде столбчатой диаграммы.</div></div></div>

И еще один пример. В данном случае был разработан плагин для отображения панорам Yandex и Google при выборе точки на карте и использования поискового сервиса Yandex.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/mapinfo-smartpanels/SmartPanels_img8.png" class="image"><img alt="" src="/images/wiki/mapinfo-smartpanels/SmartPanels_img8.png" decoding="async" width="700" height="513" class="thumbimage"></a>  <div class="thumbcaption">Использование панорамы Yandex.</div></div></div>

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/mapinfo-smartpanels/SmartPanels_img9.png" class="image"><img alt="" src="/images/wiki/mapinfo-smartpanels/SmartPanels_img9.png" decoding="async" width="700" height="510" class="thumbimage"></a>  <div class="thumbcaption">Использование панорамы Google.</div></div></div>

### <a id="Примечания_2"></a>Примечания

<div class="mw-references-wrap"><ol class="references">
<li id="cite_note-3"><span class="mw-cite-backlink"><a href="#cite_ref-3">↑</a></span> <span class="reference-text">в MapInfo 16 версии это уже штатный функционал, но и режим отображения окон документов только один – "во все окно".</span>
</li>
<li id="cite_note-4"><span class="mw-cite-backlink"><a href="#cite_ref-4">↑</a></span> <span class="reference-text">Данная возможность обеспечивается непосредственно SmartPanels</span>
</li>
</ol></div>

## <a id="Пример_создания_плагина_для_SmartPanel"></a>Пример создания плагина для SmartPanel

Особый интерес, конечно же, представляет возможность создания собственных плагинов. В качестве примера рассмотрим создание приложения, которое будет не просто приветствовать этот мир, но реализовать полезную функцию – клонировать окно отчета. В стандартном MapIinfo такая возможность отсутствует, в отличие от окна карты. Для начала необходимо скачать и установить SmartPanel. Утилита является абсолютно бесплатной и скачать ее можно по ссылке [Медиа:SPInstaller32.zip‎](/images/wiki/mapinfo-smartpanels/SPInstaller32.zip "SPInstaller32.zip") для 32 разрядной версии и [Медиа:SPInstaller64.zip](/images/wiki/mapinfo-smartpanels/SPInstaller64.zip "SPInstaller64.zip") для 64 разрядной. В терминах SmartPanel все подключаемые пользовательские приложения носят названия плагинов. В качестве примеров вместе с самой утилитой распространяются также бесплатные плагины – «Вкладки» и «Расширенная панель информации». Подробное описание этих плагинов можно найти по той же ссылке. После установки в основном меню MapInfo появится новый пункт – SmartPanel. Данный пункт содержит два элемента: Настройки и Панели. Пункт «Настройки» предназначен для основных действий с плагинами по их настройке, удалению и добавлению в SmartPanels. Второй пункт отвечает за отображение списка всех зарегистрированных панелей, позволяет их показывать или скрывать.

[<img alt="Меню SmartPanels в Mapinfo до 16 версии" src="/images/wiki/mapinfo-smartpanels/SmartPanels_img10a.png" decoding="async" width="450" height="274">](/images/wiki/mapinfo-smartpanels/SmartPanels_img10a.png "Меню SmartPanels в Mapinfo до 16 версии")

[<img alt="Меню SmartPanels в Mapinfo в 16 версии" src="/images/wiki/mapinfo-smartpanels/SmartPanels_img10b.png" decoding="async" width="450" height="281">](/images/wiki/mapinfo-smartpanels/SmartPanels_img10b.png "Меню SmartPanels в Mapinfo в 16 версии")

Теперь все готово для добавления своего собственного плагина. Для его создания необходимо установить MS Visual Studio. Вполне подойдет и бесплатная версия этой IDE – Community [\[1\]](https://www.visualstudio.com/ru/downloads). После запуска загрузчика рекомендуется выбрать пункт «Разработка классических приложений .NET»

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/mapinfo-smartpanels/SmartPanels_img11.png" class="image"><img alt="" src="/images/wiki/mapinfo-smartpanels/SmartPanels_img11.png" decoding="async" width="700" height="393" class="thumbimage"></a>  <div class="thumbcaption">Настройка загрузчика MSVisualStudio</div></div></div>

После установки MS VisualStudio можно приступать непосредственно к созданию нашего проекта: *Файл – Проект – Cоздать – Библиотека классов (.NET Framework)*

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/mapinfo-smartpanels/SmartPanels_img12.png" class="image"><img alt="" src="/images/wiki/mapinfo-smartpanels/SmartPanels_img12.png" decoding="async" width="700" height="462" class="thumbimage"></a>  <div class="thumbcaption">Общий вид меню «Создание проекта».</div></div></div>

В созданном проекте нужно указать ссылку на библиотеку SmarPanels.dll. Данная библиотека находится в корневом каталоге установки SmartPanel. Если при установке утилиты были использованы настройки по умолчанию, то эта библиотека будет находится в каталоге C:\\Program Files\\ESTI MAP\\SmartPanels. Для создания ссылки необходимо в панели «Обозреватель решения» вызвать диалог добавления ссылки путем нажатия правой клавиши мыши на пункте «Ссылки» и далее «Добавить ссылку…». После инициализации проекта был создан класс по умолчанию Class1. Название класса можно оставить без изменений, а можно переименовать, но в любом случае этот класс должен реализовывать интерфейс SPNet.IMiPlugin. Это и есть предопределенный шаблон плагина. В контексте этого интерфейса наш класс должен реализовывать пять свойств и три метода.

Свойства:

- PluginName - название плагина, которое будет отображаться в списке установленных плагинов.
- PluginDescription - описание плагина.
- PluginUID – глобально уникальный идентификатор плагина.
- PluginVersion - версия плагина.
- RestoredPanels - список панелей, местоположение которых SmartPanels будет автоматически сохранять и восстанавливать при запуске.

Методы:

- Init - производит инициализацию плагина.
- LoadPluginSettings - загружает состояние плагина.
- Dispose - освобождение используемых ресурсов при завершении приложения.

Для краткости не будем здесь приводить подробное описание этих свойств и методов. В состав дистрибутива SamrtPanel входит полная документация разработчика, где все подробно описано. Для генерации PluginUID можно воспользоваться соответствующим пунктом меню VisualStudio: *Средства - Создать GUID* . В конечном итоге проект должен выглядеть аналогично снимку ниже.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/mapinfo-smartpanels/SmartPanels_img13.png" class="image"><img alt="" src="/images/wiki/mapinfo-smartpanels/SmartPanels_img13.png" decoding="async" width="700" height="490" class="thumbimage"></a>  <div class="thumbcaption">Класс CloneLayout.</div></div></div>

На данном этапе плагин создан и готов к добавлению в SmartPanels, но он еще не имеет визуального представления. Добавим в проект панель для размещения на ней элементов управления: *Проект – Добавить пользовательский элемент управления…* . В качестве имени задайте LayoutControl.cs. На созданном элементе управления разместите группирующую панель (Panel в разделе Контейнеры панели Элементы управления), элемент управления «ListBox» и одну кнопку. (раздел Стандартные элементы управления). Новый элемент управления должен выглядеть примерно следующим образом:

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/mapinfo-smartpanels/SmartPanels_img15.png" class="image"><img alt="" src="/images/wiki/mapinfo-smartpanels/SmartPanels_img15.png" decoding="async" width="700" height="468" class="thumbimage"></a>  <div class="thumbcaption">Пользовательские элементы управления.</div></div></div>

Экранная форма плагина создана. Теперь надо сообщить об этом SmartPanels. В классе CloneLayout.cs необходимо добавить следующий код:

```java
//Создаем новый объект – панель SmartPanels и его идентификатор
// Guid необходимо сформировать с помощью меню Средства-Создать GUID
MiDockPanel pnl = null;
Guid pnlID = new Guid("{77BCA491-65DA-4C40-A1AE-B792C77DFDAC}");
//Заменияем public List<Guid> RestoredPanels{get{return null;}} на
public List<Guid> RestoredPanels
 {
  get
  {List<Guid> l = new List<Guid>();
   l.Add(pnlID);
   return l;}
  }
//Реализовываем метод Init(), который вызывается при инициализации плагина
public void Init()
   {
 //Событие MiHost.Inited вызывается после инициализации всех плагинов.
 MiHost.Inited += MiHost_Inited;
 //Добавляем панель
 pnl = MiHost.AddDockPanel("Клонирование отчета", pnlID);
 //Создаем экземпляр нашего элемента управления
 LayoutControl ctrl = new LayoutControl();
 ctrl.Dock = DockStyle.Fill;
 //Созданная панель должна иметь вид нашего элемента управления
 pnl.Controls.Add(ctrl);
 }
 //Добавляем метод Init(), который будет выполняться при инициализации плагина
 //Подробное описание команд см. Документацию
 void MiHost_Inited(object sender, EventArgs e)
 {try
       {
        MiHost.AddPanelToMenu("Клонирование отчета",SPNet.MbCommands.MenuItemShortcut
        .CreateShortcut(SPNet.MbCommands.MenuItemShortcut.ModifierKey.Ctrl,(byte)'T'), "Клонирование отчета",pnl);
        }
      catch (Exception except)
    { MessageBox.Show(MiHost.MainHandle,
         "Произошла ошибка при инициализации плагина:" + except.Message,
         "Клонирование отчета",
         MessageBoxButtons.OK,
         MessageBoxIcon.Error);
       }
 }
```

После сделанных изменения класс CloneLayout.cs должен выглядеть следующим образом:

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/mapinfo-smartpanels/SmartPanels_img16.png" class="image"><img alt="" src="/images/wiki/mapinfo-smartpanels/SmartPanels_img16.png" decoding="async" width="700" height="579" class="thumbimage"></a>  <div class="thumbcaption">Измененный класс CloneLayout.</div></div></div>

На этом основная работа по созданию и регистрации нового плагина выполнена. На этом этапе возможно посмотреть, как будет выглядеть плагин в MapInfo. Для этого необходимо собрать решение:*Сборка – Собрать решение F6* и дождаться окончания сборки. По умолчанию готовая сборка в виде файла CloneLayout.dll будет находится в каталоге \\bin\\Debug корневого каталога проекта. Далее необходимо его загрузить в SmartPanels в Mapinfo: меню *SmartPanels – Настройки – вкладка Плагины - кнопка Добавить*

[<img alt="Добавление созданного плагина" src="/images/wiki/mapinfo-smartpanels/SmartPanels_img17.png" decoding="async" width="750" height="431">](/images/wiki/mapinfo-smartpanels/SmartPanels_img17.png "Добавление созданного плагина")

К сожалению, существует особенность, при которой необходимо перезагружать MapInfo (или SamrtPanels) после установки нового плагина. После перезагрузки в списке установленных плагинов появится новый плагин.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/mapinfo-smartpanels/SmartPanels_img18.png" class="image"><img alt="" src="/images/wiki/mapinfo-smartpanels/SmartPanels_img18.png" decoding="async" width="700" height="494" class="thumbimage"></a>  <div class="thumbcaption">Новый плагин в MapInfo</div></div></div>

Теперь реализуем взаимодействие с MapInfo. В класс LayoutControl.cs добавим реализацию метода, который будет опрашивать MapInfo на предмет открытых окон и их типа. Если тип окна «Отчет», то имя окна и его ID будет добавляться в список формы. Для этого будем использовать метод `MiHost.MB.GetWindows`, возвращающий коллекцию всех открытых в MapInfo окон. Этот метод может получать в качестве параметра фильтр `MbCommands.MiWindowInfo.WindowTypeFilter`, который будет указывать SmartPanels возвращать окна только определенного типа.

```java
private void fillList() {
           listLayout.Items.Clear();
           foreach (var lw in MiHost.MB.GetWindows(MbCommands.MiWindowInfo.WindowTypeFilter.WIN_LAYOUT)) {
                 listLayout.Items.Add(string.Format("{0}#{1}", lw.WindowID, lw.WindowName));
            }
         //Пусть последний элемент списка всегда будет выделенным
            if (listLayout.Items.Count>0) {
                listLayout.SelectedIndex = listLayout.Items.Count - 1;
            }
        }
```

Хотя SmartPanels и имеет развитый программный интерфейс (API), в большинстве случаев, можно обойтись всего двумя командами - `MiHost.MB.EvalCommand` и `MiHost.MB.EvalCommandX`, где X обозначает тип возвращаемого значения (EvalCommandS – для String, EvalCommandI – для Integer и т.п.), первая команда просто выполняет команду, а вторая еще и возвращает полученное значение. На следующем шаге создадим метод, вызываемый при нажатии на кнопку «Клонировать». Данный метод будет определять активный элемент списка и засылать в MapInfo команду на дублирование этого окна.

```java
        private void btnClone_Click(object sender, EventArgs e)
        {
            if (listLayout.SelectedItem != null)
            {
                string item = listLayout.SelectedItem.ToString();
                string idWin = item.Substring(item.IndexOf("#")+1);
                //Засылаем в MI команду на клонирование окна
                MiHost.MB.EvalCommand("Run Command WindowInfo("+idWin+", 15)");
           }
        }
```

Осталось только определить, как будет обновляться список отчетов. Для этого попросим MapInfo присылать сообщение при открытии или закрытии окон. При получении такого сообщения будем обновлять список отчетов.

```java
public LayoutControl()
        {
            InitializeComponent();
            //Будем следить за новыми окнами в MI
            MiHost.AddDocumentWindow += MI_NewWin;
	     //и за закрытыми окнами в MI
            MiHost.RemoveDocumentWindow+= MI_RemoveWin;
        }
        void MI_NewWin(object sender, EventArgs e) {
            fillList();
        }
        void MI_ RemoveWin(object sender, EventArgs e)
        {
            fillList();
  }
```

После внесенных изменений класс должен выглядеть следующим образом:

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/mapinfo-smartpanels/SmartPanels_img19.png" class="image"><img alt="" src="/images/wiki/mapinfo-smartpanels/SmartPanels_img19.png" decoding="async" width="700" height="610" class="thumbimage"></a>  <div class="thumbcaption">Измененный класс LayoutControl</div></div></div>

После сборки решения открываем MapInfo и проверяем результат.

<div class="thumb tnone"><div class="thumbinner" style="width:702px;"><a href="/images/wiki/mapinfo-smartpanels/SmartPanels_img20.png" class="image"><img alt="" src="/images/wiki/mapinfo-smartpanels/SmartPanels_img20.png" decoding="async" width="700" height="519" class="thumbimage"></a>  <div class="thumbcaption">Плагин в действии</div></div></div>

## <a id="Заключение"></a>Заключение

SmartPanels существенно облегчает жизнь разработчикам приложений MapInfo и позволяет осуществлять проекты любой сложности. Это могут быть как проекты, реализующие конкретные прикладные задачи, так и проекты, расширяющие функциональные возможности MapInfo. В качестве примера последнего можно привести разрабатываемый в настоящий момент плагин, который является аналогом Редактора моделей анализа в QGIS и ModelBuidler в ArcGIS.
