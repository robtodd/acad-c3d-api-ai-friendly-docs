Settings that specify the default behavior for creating feature lines from objects.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        Autodesk.Civil.SettingsSettingsCmdCreateFeatureLinesSettingsCmdFeatureLineCreation\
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

The SettingsCmdCreateFeatureLinesSettingsCmdFeatureLineCreation type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [AssignElevations](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8a12136c-39ed-dcb4-da61-3389db5a4f55.htm) | Gets a PropertyBoolean value specifies whether to open the Assign Elevations dialog box. |
|  | [ElevationSource](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/64d849e1-61ea-f788-bc6e-f55e73f91b4f.htm) | Gets the default elevation source settings. |
|  | [EraseExistingEntities](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d9d8e034-bb6e-d621-eaa3-209e06e437c0.htm) | Gets a PropertyBoolean value specifies whether creation commands erase selected objects when they are converted to feature lines. By default objects are erased. Change this value to False to have objects remain in the drawing. |
|  | [IncludeMidElevationBreaks](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9b8c3159-f94a-c0f6-3018-4cbfb07766f7.htm) | Gets a PropertyBoolean value specifies whether to include intermediate elevation breaks when assigning elevations from a surface or grading group. |
|  | [LayerSetting](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f417efdf-518d-5003-3708-9d3961b785d4.htm) | Specifies what layer is applied to feature lines when created. The default is Use the Layer Setting which is from drawing settings. |
|  | [UseFeatureLineName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/aee74ae4-1869-1e81-60f5-1da81d9acdd3.htm) | Gets a PropertyBoolean value specifies whether a name is applied to feature lines when created. |
|  | [UseFeatureLineStyle](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/95f7102f-0566-44fa-eb6f-26d4fbbf2083.htm) | Gets a PropertyBoolean value specifies whether a style is applied to feature lines when created. |
|  | [WeedPoints](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9151a2ce-a22a-0393-a8c2-53e4a73465c7.htm) | Gets a PropertyBoolean value specifies whether to open the Weed Vertices dialog box so you can weed the objects when converting to a feature line.Change this value to True to open the Weed Vertices dialog box. |

## See Also

#### Reference

[Autodesk.Civil.Settings Namespace](_index.md)
