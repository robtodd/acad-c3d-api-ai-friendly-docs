Settings that specify the default behavior for creating feature lines from alignments.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        Autodesk.Civil.SettingsSettingsCmdCreateFeatureLineFromAlignSettingsCmdFeatureLineCreation\
\
\
**Namespace:** [Autodesk.Civil.Settings](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class SettingsCmdFeatureLineCreation : TreeOidWrapper
```

#### VB

```
Public NotInheritable Class SettingsCmdFeatureLineCreation
	Inherits TreeOidWrapper
```

#### C++

```
public ref class SettingsCmdFeatureLineCreation sealed : public TreeOidWrapper
```

The SettingsCmdCreateFeatureLineFromAlignSettingsCmdFeatureLineCreation type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [CreateDynamicLink](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/37a5cef3-b8fb-2719-b726-1d390ed93aad.htm) | Gets a PropertyBoolean value specifies whether to create a dynamic link to the alignment. Change this value to False to prevent dynamic link creation. |
|  | [LayerSetting](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/afc6f37f-04db-fe89-11bd-529b9be20245.htm) | Specifies what layer is applied to feature lines when created. The default is Use the Layer Setting which is from drawing settings. |
|  | [MidOrdinateDistance](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/dee680ad-9566-0cbe-de4d-2eb80de8f197.htm) | Gets the default Mid-ordinate distance for tessellating curves into short line segments. |
|  | [SpiralTessellationFactor](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1576a675-b948-2551-d076-303760793f98.htm) | Gets the default Spiral tessellation factor. |
|  | [UseFeatureLineName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9d6e0269-4db2-1820-9001-6e774c641af0.htm) | Gets a PropertyBoolean value specifies whether a name is applied to feature lines when created. |
|  | [UseFeatureLineStyle](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/140822a1-23dd-aff1-f66b-7efd9c360aca.htm) | Gets a PropertyBoolean value specifies whether a style is applied to feature lines when created. |
|  | [WeedPoints](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1f4be74e-5c3f-c8f6-5305-978220422d04.htm) | Gets a PropertyBoolean value specifies whether to open the Weed Vertices dialog box so you can weed the objects when converting to a feature line. Change this value to True to open the Weed Vertices dialog box. |

## See Also

#### Reference

[Autodesk.Civil.Settings Namespace](_index.md)
