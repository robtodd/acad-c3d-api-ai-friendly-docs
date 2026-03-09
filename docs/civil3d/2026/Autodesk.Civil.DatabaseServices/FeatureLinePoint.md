A point in a feature line (FeatureLine object). A feature line is created by connecting common points within applied assemblies (AppliedAssembly objects) along a corridor. Points in each applied assembly are identified by codes. For example, a feature line can represent the inside upper edge of a sidewalk along a stretch of road.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]\
    Autodesk.Civil.DatabaseServicesFeatureLinePoint\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class FeatureLinePoint : [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
```

#### VB

```
Public NotInheritable Class FeatureLinePoint
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
```

#### C++

```
public ref class FeatureLinePoint sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
```

The FeatureLinePoint type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [CorridorId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cde17212-337e-f982-2b40-c54d98364594.htm) | Gets the ID of the parent Corridor. |
|  | [IsBreak](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/691ad678-5b0f-5232-9fba-afc0ce6b9a30.htm) | Gets the IsBreak value of this point. |
|  | [Offset](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ef6ad549-13ea-5467-7e40-06f233811df7.htm) | Gets the offset of the assembly containing this point. |
|  | [Station](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2be929e8-5143-0045-9f7f-3199e6f56450.htm) | Gets the station of the assembly containing this point. |
|  | [XYZ](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ed68d003-31a8-e3d0-77e7-5158372d757f.htm) | Gets the coordinates of this point. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
