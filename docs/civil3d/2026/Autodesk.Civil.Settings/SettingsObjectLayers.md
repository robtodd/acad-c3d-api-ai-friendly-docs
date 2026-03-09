The SettingsObjectLayers class is to specify layers for various objects in Autodesk Civil 3D. For example,
you can specify that you want all alignments on layer C-ROAD, all parcels on C-PROP,
and so on. You can also specify prefixes and suffixes for the layer names.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        Autodesk.Civil.SettingsSettingsObjectLayers\
\
\
**Namespace:** [Autodesk.Civil.Settings](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class SettingsObjectLayers : TreeOidWrapper
```

#### VB

```
Public NotInheritable Class SettingsObjectLayers
	Inherits TreeOidWrapper
```

#### C++

```
public ref class SettingsObjectLayers sealed : public TreeOidWrapper
```

The SettingsObjectLayers type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [ObjectControlledByLayer](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/79fe5afb-7375-f77e-3f91-8778711cd30d.htm) | Specifies whether object display is controlled by layer visibility. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [GetObjectLayerSetting](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3f32d4c5-2c60-a9ff-96d5-fb1164d38e08.htm) | Gets a SettingsObjectLayer object by specifying its type. |

## See Also

#### Reference

[Autodesk.Civil.Settings Namespace](_index.md)
