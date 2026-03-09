Data Settings for LandXML export.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        Autodesk.Civil.SettingsSettingsLandXMLExportSettingsData\
\
\
**Namespace:** [Autodesk.Civil.Settings](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class SettingsData : TreeOidWrapper
```

#### VB

```
Public NotInheritable Class SettingsData
	Inherits TreeOidWrapper
```

#### C++

```
public ref class SettingsData sealed : public TreeOidWrapper
```

The SettingsLandXMLExportSettingsData type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [AngleDirectionFormat](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/16d5efc9-78b9-9492-8dfb-95e1b1eac5eb.htm) | Specifies the units of the exported angles and directions. |
|  | [CreateReadOnlyFile](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9d92d333-6684-b20c-aa0f-3bab4750dea6.htm) | Specifies whether the LandXML file is created as a read-only file. This is done in two places: a tag is inserted into the LandXML, and the operating system file attributes on the file are set to read only. |
|  | [ImperialUnits](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f89c421a-9718-27fc-d61c-d599c25b8324.htm) | Specifies how to tag LandXML data when working in Imperial units. |

## See Also

#### Reference

[Autodesk.Civil.Settings Namespace](_index.md)
