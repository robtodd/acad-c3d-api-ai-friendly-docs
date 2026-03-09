This class specifies the informations required to create a surface mask.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesSurfaceMaskCreationData\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class SurfaceMaskCreationData
```

#### VB

```
Public NotInheritable Class SurfaceMaskCreationData
```

#### C++

```
public ref class SurfaceMaskCreationData sealed
```

The SurfaceMaskCreationData type exposes the following members.

## Constructors

|  | Name | Description |
| --- | --- | --- |
|  | [SurfaceMaskCreationData](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2bccfe9b-f1b0-e5c1-00e0-462388dd7094.htm) | Initializes a new instance of the SurfaceMaskCreationData class |
|  | [SurfaceMaskCreationData(String, String, ObjectId, ObjectIdCollection, Double, ObjectId, SurfaceMaskType, Boolean)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/e597203c-98a3-ae63-7eda-16b5eab30f4e.htm) | Initializes a new instance of the SurfaceMaskCreationData class |

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Description](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/c4d71b88-ad01-99c2-e1fd-a30349e58d93.htm) | Gets or sets the description of the surface mask. |
|  | [IsRenderOnly](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5eecefa4-e5d8-9d70-4e1e-05a4fb32fc09.htm) | Gets or sets whether this mask is readonly. |
|  | [Linkages](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/4e7179a7-a1d4-097d-ad87-b3efbe163b8a.htm) | Gets or sets the linkage ObjectIdCollection of the surface mask. |
|  | [MaterialId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a772fd32-c415-da4a-7076-054604562418.htm) | Gets or sets the material ObjectId of the surface mask. |
|  | [MidOrdinateDistance](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/e8cebcc5-6311-f505-9752-b1a58c0a4b01.htm) | Gets or sets the mid ordinate distance of the surface mask. |
|  | [Name](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a24948f8-62e1-9ed7-2a1b-b874102bdfc9.htm) | Gets or sets the name of the surface mask. |
|  | [SurfaceId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/8290c227-c81b-68ec-5f93-7a94bac61610.htm) | Gets or sets surface ObjectId of the mask. |
|  | [Type](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/bebdc020-97ee-bdf1-c302-ea1eaa2d3762.htm) | Gets or sets the type of the surface mask. |

## Remarks

Masks can be used to block out areas of a surface and prevent them from being displayed, or to render a section of the surface using a specified render material.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
