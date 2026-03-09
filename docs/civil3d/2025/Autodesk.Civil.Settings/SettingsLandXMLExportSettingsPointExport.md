Point Settings for LandXML export.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        Autodesk.Civil.SettingsSettingsLandXMLExportSettingsPointExport\
\
\
**Namespace:** [Autodesk.Civil.Settings](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class SettingsPointExport : TreeOidWrapper
```

#### VB

```
Public NotInheritable Class SettingsPointExport
	Inherits TreeOidWrapper
```

#### C++

```
public ref class SettingsPointExport sealed : public TreeOidWrapper
```

The SettingsLandXMLExportSettingsPointExport type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [CodeAttribute](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/db131bb8-5c96-5691-7412-692c0592d877.htm) | Specifies the field that is used for the ‘code’ attribute in the LandXML file. |
|  | [DescAttribute](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/8a83c687-fecd-1ebe-60ef-030a2cf38761.htm) | Specifies the field that is used for the ‘desc’ attribute in the LandXML file |
|  | [ExportDescriptionKeys](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/4cbe18ba-c9f9-afee-a6a1-a9ac36316f19.htm) | Specifies whether the description key definitions are exported. Select On to export all description key definitions in the drawing. If there are description keys in the drawing, a message dialog box is displayed. |
|  | [ExportPointReferences](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b8020711-93ce-dbcd-9940-7e435f079363.htm) | Specifies whether to export point references. Point references substitute a known point name instead of using northing and easting coordinates. |
|  | [PointReferenceTolerance](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a0ff1688-cad7-9a42-3a66-120165e11197.htm) | Specifies the tolerance value for point references. |
|  | [SkipFullWhenSameAsRaw](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/452a167d-e12f-1eb9-5704-15ad6203510c.htm) | Specifies whether to export the full description if it is the same as the raw description. |

## See Also

#### Reference

[Autodesk.Civil.Settings Namespace](_index.md)
