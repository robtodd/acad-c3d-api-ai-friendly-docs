Settings for the default offsets of new intersection

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        Autodesk.Civil.SettingsSettingsCmdCreateIntersectionSettingsCmdOffsets\
\
\
**Namespace:** [Autodesk.Civil.Settings](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class SettingsCmdOffsets : TreeOidWrapper
```

#### VB

```
Public NotInheritable Class SettingsCmdOffsets
	Inherits TreeOidWrapper
```

#### C++

```
public ref class SettingsCmdOffsets sealed : public TreeOidWrapper
```

The SettingsCmdCreateIntersectionSettingsCmdOffsets type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [OffsetLengthOptions](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/a691cab1-e909-a485-7424-90d0c387d8b2.htm) | Specifies how the length of the offset alignment is determined. When Select To Intersection Extents is selected, offset alignments are extended to the length of the extent of the intersection object. When Alignment Start To End is selected, offset alignments are created the length of the parent alignment. |
|  | [PrimaryRoadLeftOffset](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f166329c-8c23-9c9a-3098-ceae8253a6e4.htm) | Specifies the elevation of the offset alignment on the left side of the primary road. |
|  | [PrimaryRoadRightOffset](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/5f49b559-cd13-660b-7656-df057135ac0f.htm) | Specifies the elevation of the offset alignment on the right side of the primary road. |
|  | [SecondaryRoadLeftOffset](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/31e3c696-c41b-ec3e-4f6d-bc1b920fb1c6.htm) | Specifies the elevation of the offset alignment on the left side of the secondary road. |
|  | [SecondaryRoadRightOffset](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/cee1ae7e-1b9d-f081-96a7-08fd69dcffea.htm) | Specifies the elevation of the offset alignment on the right side of the secondary road. |

## See Also

#### Reference

[Autodesk.Civil.Settings Namespace](_index.md)
