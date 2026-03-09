Settings for CantView default NameFormat.

Settings for the CantView default NameFormat.

**Namespace:** [Autodesk.Civil.Settings](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
public class SettingsNameFormat : TreeOidWrapper
```

#### Visual Basic

```
Public Class SettingsNameFormat _
	Inherits TreeOidWrapper
```

#### Visual C++

```
public ref class SettingsNameFormat : public TreeOidWrapper
```

## Remarks

This class defines how text is displayed. It contains parameters for a Name (including a counter),
Number style, Starting Number and Increment value.
Leaving out a parameter uses the default value.

* Name: a string such as "Cant View - (>[Next Counter(CP)]<)".
* Number style: select one of 1,2,3 (the default) or 01,02,03.
* Starting Number. The default is 1.
* Increment Value. The default is 1.

## Inheritance Hierarchy

System.Object\
  System.MarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        Autodesk.Civil.Settings.SettingsCantView.SettingsNameFormat\

## See Also

[SettingsCantView.SettingsNameFormat Members](https://help.autodesk.com/cloudhelp/2023/ENU/Civil3D-API/files/html/a3a8d6c5-9c83-3339-21db-7432910a6aad.htm)

[Autodesk.Civil.Settings Namespace](_index.md)
