This structure specifies the information required to add wall breaklines to a surface.

## Inheritance Hierarchy

SystemObject\
  SystemValueType\
    Autodesk.Civil.DatabaseServicesWallBreaklineCreationDataEx\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public struct WallBreaklineCreationDataEx
```

#### VB

```
Public Structure WallBreaklineCreationDataEx
```

#### C++

```
public value class WallBreaklineCreationDataEx
```

The WallBreaklineCreationDataEx type exposes the following members.

## Fields

|  | Name | Description |
| --- | --- | --- |
|  | [Elevations](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2d32ee6e-da6c-9da8-7d0d-7e0c54cb015a.htm) | An array of elevation values for each vertex. |
|  | [IsRightSideOffset](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/44ab184f-6b2c-f55f-dc62-28a8b1c1b5d2.htm) | Specifies the surface offset side. If the value is true, then the surface on the right side of the breakline is offset by the corresponding elevation in the elevations array. If the value is false, then the surface on the left side is offset. "Left" and "right" are the directions as you walk the breakline from the start to the end. |
|  | [SourceId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/97006fef-5557-77b8-cc4e-281906f66b56.htm) | The ObjectId of the entity to create the breakline from. |

## Remarks

This structure specifies elevations for each vertex, whereas WallBreaklineCreation specifies a single elevation for all vertices.
This structure is passed to the AddWallBreaklines() method.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
