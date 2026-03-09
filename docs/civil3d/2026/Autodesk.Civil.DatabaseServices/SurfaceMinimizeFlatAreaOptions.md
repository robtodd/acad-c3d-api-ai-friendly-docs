## Inheritance Hierarchy

SystemObject\
  SystemValueType\
    Autodesk.Civil.DatabaseServicesSurfaceMinimizeFlatAreaOptions\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public struct SurfaceMinimizeFlatAreaOptions
```

#### VB

```
Public Structure SurfaceMinimizeFlatAreaOptions
```

#### C++

```
public value class SurfaceMinimizeFlatAreaOptions
```

The SurfaceMinimizeFlatAreaOptions type exposes the following members.

## Constructors

|  | Name | Description |
| --- | --- | --- |
|  | [SurfaceMinimizeFlatAreaOptions](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/75124aca-0a14-e9b6-8563-b7475437c385.htm) | Initializes a new instance of the SurfaceMinimizeFlatAreaOptions class |

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [AddPointsToEdges](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c855122e-20de-3d14-5869-af4dd93a6f14.htm) | Specifies that a new point should be added to edges that bridge two same-elevation data contours and are not in flat triangles. |
|  | [AddPointsToTriangles](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e4e752e4-7b83-25d7-82b1-fbed1b74d6f5.htm) | Specifies that a new point should be added at the midpoint of an edge shared between a flat triangle and a non-flat triangle. |
|  | [FillGaps](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e7195428-e0df-4810-7d7e-d83afad9f939.htm) | Specifies that small gaps in contours should be filled in. |
|  | [SwapEdges](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f0c16c3f-1b62-251e-b92e-2b61f40152f2.htm) | Specifies that a non-contour common edge shared between a flat triangle and a non-flat triangle should be swapped. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
