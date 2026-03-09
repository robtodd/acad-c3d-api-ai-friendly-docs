Settings for CantView default NameFormat.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        Autodesk.Civil.SettingsSettingsCantViewSettingsNameFormat\
\
\
**Namespace:** [Autodesk.Civil.Settings](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public class SettingsNameFormat : TreeOidWrapper
```

#### VB

```
Public Class SettingsNameFormat
	Inherits TreeOidWrapper
```

#### C++

```
public ref class SettingsNameFormat : public TreeOidWrapper
```

The SettingsCantViewSettingsNameFormat type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [CantView](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f77152e9-22a8-87d4-061b-d579f1711797.htm) | Settings for the CantView name template. |

## Remarks

This class defines how text is displayed. It contains parameters for a Name (including a counter),
Number style, Starting Number and Increment value.
Leaving out a parameter uses the default value.

* Name: a string such as "Cant View - (>[Next Counter(CP)]<)".
* Number style: select one of 1,2,3 (the default) or 01,02,03.
* Starting Number. The default is 1.
* Increment Value. The default is 1.

## See Also

#### Reference

[Autodesk.Civil.Settings Namespace](_index.md)
