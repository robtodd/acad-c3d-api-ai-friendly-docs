This class encapsulates Volume surface statistics information.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesVolumeSurfaceProperties\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class VolumeSurfaceProperties
```

#### VB

```
Public NotInheritable Class VolumeSurfaceProperties
```

#### C++

```
public ref class VolumeSurfaceProperties sealed
```

The VolumeSurfaceProperties type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [AdjustedCutVolume](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/287c0ff0-3542-798d-8cc2-6c24eb34cd55.htm) | Gets the total cut volume for the surface, with a cut factor applied. |
|  | [AdjustedFillVolume](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/a3dc9920-14f6-f830-fb56-bf7042d27c81.htm) | Gets The total fill volume for the surface, with a fill factor applied. |
|  | [AdjustedNetVolume](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/9d70781a-5696-991e-8217-0a1fc59deb2d.htm) | Gets the difference between the cut and fill volumes. |
|  | [BaseSurface](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/eb2daef3-1035-447f-9b15-db1d0e76fd36.htm) | Gets the ObjectId of the base surface from which the volume surface is generated. |
|  | [ComparisonSurface](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/77c38c2d-b7bc-b44d-ff78-c4642b8665cb.htm) | Gets the ObjectId of the comparison surface from which the volume surface is generated. |
|  | [CutFactor](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/9e4a8f39-be72-1924-803b-ae4237668d5d.htm) | Gets the cut factor. |
|  | [FillFactor](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/7fcb95e5-8cc9-6b52-1b3a-153f984f0b5b.htm) | Gets the fill factor. |
|  | [UnadjustedCutVolume](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/b81f814f-c983-4bf3-8f9e-80229215ec48.htm) | Gets the total cut volume for the surface, without a cut factor applied. |
|  | [UnadjustedFillVolume](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/2194df7b-8d94-0be7-f2eb-9c5b7830dd78.htm) | Gets The total fill volume for the surface, without a fill factor applied. |
|  | [UnadjustedNetVolume](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/5c8bd508-d4e6-7543-40cb-b66e7c4f313e.htm) | Gets the difference between the cut and fill volumes. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
