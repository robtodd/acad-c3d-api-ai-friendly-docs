The base class for GridSurface data objects, such as GridSurfaceVertex, GridSurfaceTriangle, etc.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesGridSurfaceObject\
    [Autodesk.Civil.DatabaseServicesGridSurfaceCell](GridSurfaceCell.md)\
    [Autodesk.Civil.DatabaseServicesGridSurfaceEdge](GridSurfaceEdge.md)\
    [Autodesk.Civil.DatabaseServicesGridSurfaceVertex](GridSurfaceVertex.md)\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public abstract class GridSurfaceObject : IDisposable
```

#### VB

```
Public MustInherit Class GridSurfaceObject
	Implements IDisposable
```

#### C++

```
public ref class GridSurfaceObject abstract : IDisposable
```

The GridSurfaceObject type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [IsValid](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/0954a9c7-cf89-fb31-b82a-efb03f92ea09.htm) | Gets whether the object is valid. |
|  | [Surface](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/963f1b61-00e8-8f31-2e61-bc70835e9815.htm) | Gets the Surface to which the object belongs. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Dispose](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b5452a79-dbd0-e50d-bfa1-3af32a4116d3.htm) | Releases all resources used by the GridSurfaceObject |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
