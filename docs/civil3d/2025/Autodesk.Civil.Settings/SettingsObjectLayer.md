SettingsObjectLayer class specifies layers for individual object in Autodesk Civil 3D.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        Autodesk.Civil.SettingsSettingsObjectLayer\
\
\
**Namespace:** [Autodesk.Civil.Settings](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class SettingsObjectLayer : TreeOidWrapper
```

#### VB

```
Public NotInheritable Class SettingsObjectLayer
	Inherits TreeOidWrapper
```

#### C++

```
public ref class SettingsObjectLayer sealed : public TreeOidWrapper
```

The SettingsObjectLayer type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [LayerId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/bb4437e3-beaa-6a30-f800-1591cc2fc42f.htm) | Specifies the layer on which the object is drawn |
|  | [LayerName](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ab13d6d4-8d75-feda-51b6-4544a761edcb.htm) | Specifies the layer on which the object is drawn. |
|  | [Locked](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b19a9240-e04a-bbf4-74f0-83b7fbffa22b.htm) | Specifies whether layer settings are locked for the drawing to prevent overrides for individual objects. |
|  | [Modifier](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/309dbd1f-0f87-5dd1-0c79-d7bd60b0c90e.htm) | Specifies whether the layer name includes a text-string modifier, and if so, the location of the modifier. |
|  | [ModifierValue](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/d418bec4-f472-2d3e-e6f0-6856f7162f2d.htm) | Specifies the text string to use as the modifier. You can enter an asterisk (\*) to include the object name as the modifier in the layer name and to put each named object on its own layer. For example, if C-ROAD is the name specified for alignment layers and you add -\* as a suffix, an alignment named overpass is created on layer C-ROAD-OVERPASS. |
|  | [ObjectType](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a2e6ff9e-2c29-0580-d2a0-7155734f65c2.htm) | Get the object type. |

## See Also

#### Reference

[Autodesk.Civil.Settings Namespace](_index.md)
