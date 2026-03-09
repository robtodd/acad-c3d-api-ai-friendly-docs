Represents a layer of a corridor, and is computed from a set of feature lines, calculated points, and calculated links.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]\
    Autodesk.Civil.DatabaseServicesCorridorSurface\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class CorridorSurface : [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
```

#### VB

```
Public NotInheritable Class CorridorSurface
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
```

#### C++

```
public ref class CorridorSurface sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
```

The CorridorSurface type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Boundaries](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/81fac4de-2337-8318-54ac-bbc2976dfa2c.htm) | Gets the collection of surface boundaries. |
|  | [CorridorId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b1a6e663-21bf-3dc6-7a5c-2b762654ceac.htm) | Gets the ID of the parent Corridor. |
|  | [Description](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6da52b17-57c1-2f6e-3e70-80bf02c40fa2.htm) | Gets or sets the description for the CorridorSurface. |
|  | [IsBuild](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/dbf4810b-09a2-a2a0-f640-c5039fa6a64f.htm) | Gets or sets the boolean value which specifies whether the CorridorSurface is built. |
|  | [IsDraw](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/10ffd5f6-aed3-ea5a-6b4f-9859c9c1fa1a.htm) | **Obsolete.**  Returns true if the CorridorSurface is drawn. |
|  | [Masks](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b5476ac6-e102-922b-3911-39d2f64f3d8e.htm) | Gets the collection of surface masks. |
|  | [Name](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/be2ac4d7-c73c-0bb3-f8e5-46f2604b4e80.htm) | Gets or sets the name of the CorridorSurface. |
|  | [OverhangCorrection](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/65a5d64b-06ee-290d-f710-96150f41cd0c.htm) | Specifies whether an overhang is to be corrected when rendered and whether it is to be corrected following top links or bottom links. |
|  | [RenderMaterialId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b5f8fa50-d43d-44e7-fe46-6b00a33f3c58.htm) | Specifies the ObjectId of render material associated with the corridor surface. |
|  | [SectionStyleId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/dd71388f-8d22-1317-02c8-41b9f307f06f.htm) | **Obsolete.**  Gets the ID of the SectionStyle. |
|  | [SurfaceId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/9ceffd13-9120-1149-0c58-762fc87b05b0.htm) | Gets the ObjectId of the relate Surface object. |
|  | [SurfaceStyleId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/fc5ac830-c48f-0688-c49c-c714f6f918d7.htm) | Gets or sets the ObjectId of the SurfaceStyle. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [AddFeatureLineCode](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a5501be8-c701-ae10-7f4a-0f29ca4c3a36.htm) | Adds a feature line code to corridor surface. |
|  | [AddLinkCode](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/af698219-e3b6-7001-bb8e-db411dc4ec4c.htm) | Adds a link code to corridor surface. |
|  | [FeatureLineCodeIsBreak](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/3634a792-9b7a-57f8-001c-ddcc35b1aa3d.htm) | **Obsolete.**  Gets the IsBreak value of the link code. |
|  | [FeatureLineCodes](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/da3a0f89-edc6-4be6-f52b-633a99c46a39.htm) | Gets the feature line codes used to construct the surface. |
|  | [FindElevationAtXY](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/55e3e1b7-c593-22df-9509-9ec55333ab3b.htm) | Finds the elevation of the surface at the specified XY location. |
|  | [GetSampleElevations](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/87da5ae5-020e-dbf3-8b10-ea29b7fcc9d0.htm) | Gets the collection of sample elevations. |
|  | [IsLinkCodeAsBreakLine](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/90bf2bcb-faf4-5270-a463-f87da8966505.htm) | Gets the link code as break line or not. |
|  | [LinkCodes](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/73782eac-3e2d-5cfb-3c42-e1f3c3926887.htm) | Gets the link codes used to construct the surface. |
|  | [PointCodes](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/19e1ce45-2c82-54af-45ed-1ecb2cd37eb0.htm) | Gets the point codes used to construct the surface. |
|  | [RemoveFeatureLineCode](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2ca231a5-1666-bd3b-0722-e0389be9b13f.htm) | Removes a feature line code from corridor surface. |
|  | [RemoveLinkCode](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/7883eea1-afc4-973f-5809-03aa8feacc20.htm) | Removes a link code from corridor surface. |
|  | [SetLinkCodeAsBreakLine](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ad5f71d5-896f-5c28-2dc7-dcb74432f4ab.htm) | Sets the link code as break line or not. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
