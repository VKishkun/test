---
title: 'Подготовка к компиляции ПО ГИС используя Visual C++ Express Edition 2008 и компоненты OSGeo4W'
ann: 'Первичная настройка сборочной среды.'
created: 2011-05-06
authors:
  - name: 'Александр Бруй'
    url: 'https://gis-lab.info/forum/memberlist.php?mode=viewprofile&u=5325'
forumThread: 3908
---

Это руководство объясняет как выполнить первичную настройку сборочной среды и подготовиться к компиляции ПО ГИС под Windows XP Professional с помощью Microsoft Visual C++ 2008 Express Edition имея готовые библиотеки OSGeo4W. Статья основана на руководстве [Florian Hillen](http://www.florianhillen.de/qgis-tutorial-en.html).

## <a id="toc"></a><a id="mw-toc-heading"></a><a id="toctogglecheckbox"></a>Содержание

- [1 Microsoft Visual C++ 2008 Express Edition и Microsoft Platform SDK for Windows Server 2003 R2](#Microsoft_Visual_C++_2008_Express_Edition_и_Microsoft_Platform_SDK_for_Windows_Server_2003_R2)
  - [1.1 Установка Microsoft Visual C++ 2008 Express](#Установка_Microsoft_Visual_C++_2008_Express)
  - [1.2 Установка Microsoft Platform SDK for Windows Server 2003 R2](#Установка_Microsoft_Platform_SDK_for_Windows_Server_2003_R2)
- [2 Настройка Visual Studio](#Настройка_Visual_Studio)
- [3 Ссылки по теме](#Ссылки_по_теме)

### <a id="Microsoft_Visual_C++_2008_Express_Edition_и_Microsoft_Platform_SDK_for_Windows_Server_2003_R2"></a>Microsoft Visual C++ 2008 Express Edition и Microsoft Platform SDK for Windows Server 2003 R2

#### <a id="Установка_Microsoft_Visual_C++_2008_Express"></a>Установка Microsoft Visual C++ 2008 Express

Скачиваем веб-установщик Microsoft Visual C++ 2008 Express: <http://www.microsoft.com/express/download>. Там же можно загрузить ISO образ со всеми необходимыми компонентами.

Устанавливаем все кроме MSDN и SQL Server, их устанавливать не обязательно. Если вы устанавливали Visual C++ 2008 Express Edition не из файла ISO, то при первом запуске VSC++ EE попросит зарегистрировать продукт. Это делается бесплатно с помощью Windows Live ID, который потребуется создать.

#### <a id="Установка_Microsoft_Platform_SDK_for_Windows_Server_2003_R2"></a>Установка Microsoft Platform SDK for Windows Server 2003 R2

Скачиваем веб-установщик Microsoft Platform SDK for Windows Server 2003 R2: [http://www.microsoft.com/downloads/details.aspx?displaylang=en&FamilyID=0baf2b35-c656-4969-ace8-e4c0c0716adb](http://www.microsoft.com/downloads/details.aspx?displaylang=en&amp;FamilyID=0baf2b35-c656-4969-ace8-e4c0c0716adb)

В зависимости от используемой системы, выберите нужный файл:

- PSDK-amd64.exe
- PSDK-ia64.exe
- PSDK-x86.exe

Установку выполняем в папку по умолчанию и выбираем следующие опции:

```
Configuration Options
	+ Register Environmental Variables (Yes)
Microsoft Windows Core SDK
	+ Tools (Yes)
		+ Tools (AMD 64 Bit) (No unless this applies)
		+ Tools (Intel 64 Bit) (No unless this applies)
	+ Build Environment
		+ Build Environment (AMD 64 Bit) (No unless this applies)
		+ Build Environment (Intel 64 Bit) (No unless this applies)
		+ Build Environment (x86 32 Bit) (Yes)
	+ Documentation (No)
	+ Redistributable Components (Yes)
	+ Sample Code (No)
	+ Source Code (No)
		+ AMD 64 Source (No)
		+ Intel 64 Source (No)
Microsoft Web Workshop (Yes)
	+ Build Environment (Yes)
	+ Documentation (No)
	+ Sample Code (No)
	+ Tools (No)
Microsoft Internet Information Server (IIS) SDK (No)
Microsoft Data Access Services (MDAC) SDK (Yes)
	+ Tools
		+ Tools (AMD 64 Bit) (No)
		+ Tools (AMD 64 Bit) (No)
		+ Tools (x86 32 Bit) (Yes)
	+ Build Environment
		+ Tools (AMD 64 Bit) (No)
		+ Tools (AMD 64 Bit) (No)
		+ Tools (x86 32 Bit) (Yes)
	+ Documentation (No)
	+ Sample Code (No)
Microsoft Installer SDK (No)
Microsoft Table PC SDK (No)
Microsoft Windows Management Instrumentation (No)
Microsoft DirectShow SDK (No)
Microsoft Media Services SDK (No)
Debuggin Tools for Windows (Yes)
```

Более новую версию SDK — Windows SDK for Windows Server 2008 and .NET Framework 3.5, устанавливать не рекомендуется. Дальнейшее описание касается только Windows Server® 2003 R2 Platform SDK.

### <a id="Настройка_Visual_Studio"></a>Настройка Visual Studio

Запустите Microsoft Visual C++ Express и установите следующие пути в «Tools → Options → Projects and Solutions → VC++ Directories» (**ВАЖНО**! Здесь и далее предполагается, что установка компонент OSGeo4W будет выполняться в каталог по умолчанию `C:\OSGeo4W`. Если это не так — вносите соответствующие изменения):

[![Vce-compile-01.gif](/images/wiki/_shared/Vce-compile-01.gif)](/images/wiki/_shared/Vce-compile-01.gif)

```
 Executable files
 c:\Program Files\Microsoft Platform SDK for Windows Server 2003 R2\Bin

 Include files
 C:\Program Files\Microsoft Platform SDK for Windows Server 2003 R2\Include
 C:\Program Files\Microsoft Platform SDK for Windows Server 2003 R2\Include\atl
 C:\Program Files\Microsoft Platform SDK for Windows Server 2003 R2\Include\mfc

 Library files
 c:\Program Files\Microsoft Platform SDK for Windows Server 2003 R2\Lib\
```

Закройте Microsoft Visual C++ Express и перейдите в папку `C:\Program Files\Microsoft Visual Studio 9.0\Common7\Tools`

Откройте файл `vsvars32.bat` и добавьте следующие пути к строкам, начинающимся с "@set":

```bat
@set PATH=C:\Program Files\Microsoft Platform SDK for Windows Server 2003 R2\Bin;%PATH%
@set INCLUDE=C:\Program Files\Microsoft Platform SDK for Windows Server 2003 R2\Include;%INCLUDE%
@set INCLUDE=C:\Program Files\Microsoft Platform SDK for Windows Server 2003 R2\Include\mfc;%INCLUDE%
@set LIB=C:\Program Files\Microsoft Platform SDK for Windows Server 2003 R2\Lib;%LIB%
@set LIB=%LIB%;C:\OSGeo4W\lib
```

Также проверьте существование следующих переменных окружения и их значения:

```
 INCLUDE
 C:\Program Files\Microsoft Platform SDK for Windows Server 2003 R2\Include\.

 LIB
 C:\Program Files\Microsoft Platform SDK for Windows Server 2003 R2\Lib\.

 LIB_DIR
 C:\OSGeo4W

 PATH
 C:\Program Files\Microsoft Platform SDK for Windows Server 2003 R2\Bin\.;C:\Program Files\Microsoft Platform SDK for Windows Server 2003 R2\Bin\WinNT\.;C:\Program Files\Microsoft Visual Studio 9.0\VC\bin;C:\Program Files\Microsoft Visual Studio 9.0\Common7\IDE;C:\Program Files\Microsoft Visual Studio 9.0\Common7\Tools;C:\OSGeo4W\bin
```

На этом подготовка сборочной среды окончена. В некоторых случах требуется выполнить дополнительную настройку, о чем рассказано в соответсвующих статьях.

### <a id="Ссылки_по_теме"></a>Ссылки по теме

- [Сборка GDAL используя Visual C++ Express Edition 2008](/qa/gdal-compile/)
- [Сборка QGIS используя Visual C++ Express Edition 2008 и компоненты OSGeo4W](/qa/qgis-compile-vce/)
- [Сборка TinyOWS используя Visual C++ Express Edition 2008 и компоненты OSGeo4W](/qa/tinyows-compile-vce/)
