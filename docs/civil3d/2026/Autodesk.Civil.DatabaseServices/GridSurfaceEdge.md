This class encapsulates the edge of a GridSurface.

## Inheritance Hierarchy

SystemObject\
  [Autodesk.Civil.DatabaseServicesGridSurfaceObject](GridSurfaceObject.md)\
    Autodesk.Civil.DatabaseServicesGridSurfaceEdge\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class GridSurfaceEdge : GridSurfaceObject
```

#### VB

```
Public NotInheritable Class GridSurfaceEdge
	Inherits GridSurfaceObject
```

#### C++

```
public ref class GridSurfaceEdge sealed : public GridSurfaceObject
```

The GridSurfaceEdge type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Cell1](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2906739a-6b40-631e-d8c9-edf3884e4760.htm) | Gets the cell on the left or bottom of the edge. |
|  | [Cell2](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/527d1a1f-3808-f59c-04cb-03ec8129c62c.htm) | Gets the cell on the right or top of the edge. |
|  | [IsValid](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2e82f292-ea1e-d6b4-922a-d945394f825d.htm) | Gets whether the object is valid.  (Overrides [GridSurfaceObjectIsValid](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0954a9c7-cf89-fb31-b82a-efb03f92ea09.htm)) |
|  | [Surface](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/963f1b61-00e8-8f31-2e61-bc70835e9815.htm) | Gets the Surface to which the object belongs.  (Inherited from [GridSurfaceObject](GridSurfaceObject.md)) |
|  | [Vertex1](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/db4ed25f-4c5c-b42a-0ac6-29538e0c1951.htm) | Gets the vertex on the left or bottom of the edge. |
|  | [Vertex2](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8cca5606-ed2b-5803-a4bd-7d30198fce4b.htm) | Gets vertex on the right or top of the edge. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Dispose](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b5452a79-dbd0-e50d-bfa1-3af32a4116d3.htm) | (Inherited from [GridSurfaceObject](GridSurfaceObject.md)) |
|  | [Equals](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/97716288-9643-70ef-6ad7-b90f1670ac67.htm) | (Overrides ObjectEquals(Object)) |
|  | [GetHashCode](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cc9757a4-6307-e731-657d-7b017508bcb7.htm) | (Overrides ObjectGetHashCode) |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
