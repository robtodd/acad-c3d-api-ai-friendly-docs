On import, Autodesk Civil 3D reads the LandXML.Units.diameterUnits, and if they are defined,
those units are used for both pipes and structures. If units are not defined,
the following unit settings are applied. Either the Imperial or Metric diameter settings
are applied, based on the defined LandXML.Units.linearUnit in the file.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        Autodesk.Civil.SettingsSettingsLandXMLImportSettingsDiameterUnits\
\
\
**Namespace:** [Autodesk.Civil.Settings](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class SettingsDiameterUnits : TreeOidWrapper
```

#### VB

```
Public NotInheritable Class SettingsDiameterUnits
	Inherits TreeOidWrapper
```

#### C++

```
public ref class SettingsDiameterUnits sealed : public TreeOidWrapper
```

The SettingsLandXMLImportSettingsDiameterUnits type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Imperial](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/54169288-f866-2cfa-14fd-43d1d61a3099.htm) | Defines the default imperial pipe and structure diameter units that are applied when units are not specified in the source LandXML file. |
|  | [Metric](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6086cb04-48d5-830d-b1a7-7958eecbe642.htm) | Defines the default metric pipe and structure diameter units that are applied when units are not specified in the source LandXML file. |

## See Also

#### Reference

[Autodesk.Civil.Settings Namespace](_index.md)
