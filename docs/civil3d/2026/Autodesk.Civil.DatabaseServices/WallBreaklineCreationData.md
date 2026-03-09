This structure specifies the information required to add wall breaklines to a surface.

## Inheritance Hierarchy

SystemObject\
  SystemValueType\
    Autodesk.Civil.DatabaseServicesWallBreaklineCreationData\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public struct WallBreaklineCreationData
```

#### VB

```
Public Structure WallBreaklineCreationData
```

#### C++

```
public value class WallBreaklineCreationData
```

The WallBreaklineCreationData type exposes the following members.

## Fields

|  | Name | Description |
| --- | --- | --- |
|  | [Elevation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e3bdced3-6eab-ecbc-c968-397ad197711a.htm) | Specifies the elevation for all vertices. |
|  | [IsRightSideOffset](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d45197fc-d2e4-eae7-536b-6ee72aee4728.htm) | Specifies the surface offset side. If the value is true, then the surface on the right side of the breakline is offset by the corresponding elevation in the elevations array. If the value is false, then the surface on the left side is offset. "Left" and "right" are the directions as you walk the breakline from the start to the end. |
|  | [SourceId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d4a99a9b-1a9c-2132-7a32-86b1a7befae4.htm) | The ObjectId of the entity to create the breakline from. |

## Remarks

This structure specifies a single elevation for all vertices, whereas WallBreaklineCreationEx specifies elevations for each vertex.
This structure is passed to the AddWallBreaklines() method.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
