The SettingsTransformation class use to transform the coordinate system to local specifications.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        Autodesk.Civil.SettingsSettingsTransformation\
\
\
**Namespace:** [Autodesk.Civil.Settings](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class SettingsTransformation : TreeOidWrapper
```

#### VB

```
Public NotInheritable Class SettingsTransformation
	Inherits TreeOidWrapper
```

#### C++

```
public ref class SettingsTransformation sealed : public TreeOidWrapper
```

The SettingsTransformation type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [ApplySeaLevelScaleFactor](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/77c38ae7-7843-1971-494f-e7b868f97693.htm) | Gets or sets the boolean value that specifies whether to apply the settings for curvature correction to survey data so that measured horizontal distances are reduced to the distances at the mean seal level (geodetic distances). |
|  | [GridReferencePoint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5e2bb9f8-f523-5e4f-5dda-9aa31ee7292c.htm) | Gets or sets the grid reference point value used to associate local coordinates to grid coordinates. |
|  | [GridRotationPoint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ed3cf95d-ffc0-93ab-178b-71af8cebdc37.htm) | Gets or sets the grid rotation point that specifies a rotation about the grid reference point. |
|  | [GridScaleFactor](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/05faaa7f-f7eb-45e3-d648-715f343ecd1c.htm) | Gets or sets a positive value for the grid scale factor. |
|  | [GridScaleFactorComputation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1181e21d-8b51-b76e-82ea-aed51f44ec8d.htm) | Gets or sets the GridScaleFactorType enum value that specifies the type of scale factor. |
|  | [LocalReferencePoint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f31b3efe-f221-5179-e540-cd1457b8a2fe.htm) | Gets or sets the local reference point value used to associate local coordinates to grid coordinates. |
|  | [LocalRotationPoint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d4b3cb71-9cfd-2891-15d1-3c7c1e776f6a.htm) | Gets or sets the local rotation point that specifies a rotation about the local reference point. |
|  | [RotationToGridAzimuth](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/dc109253-4a8c-02d2-b32e-6eb694c49a74.htm) | Gets or sets the direction of the azimuth for the grid rotation angle in degree units. |
|  | [RotationToGridNorth](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7f05a0a9-a2fb-8d8c-41d7-97887e448ccc.htm) | Gets or sets the angle to grid north for the grid rotation angle in degree units. |
|  | [SeaLevelScaleElevation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3d4ebcd2-4c80-06dc-f237-8b6f11050396.htm) | Gets or sets the mean elevation value of your project site with respect to the mean sea level. |
|  | [SpecifyRotationType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5bc59517-8cf2-c2b8-6b9c-1ae61d5d247e.htm) | Gets or sets an enumeration value that specify the rotation type. |
|  | [SpheroidRadius](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5dcbe360-2b01-5704-1480-7cc4e60c504e.htm) | Gets the spheroid radius for the spheroid used by the coordinate system. |

## See Also

#### Reference

[Autodesk.Civil.Settings Namespace](_index.md)
