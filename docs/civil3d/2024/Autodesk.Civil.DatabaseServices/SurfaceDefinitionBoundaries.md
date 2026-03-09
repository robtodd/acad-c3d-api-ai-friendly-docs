This class encapsulates the boundary operation list for a surface.

## Inheritance Hierarchy

SystemObject\
  SurfaceDefinitionBase[SurfaceOperationAddBoundary](SurfaceOperationAddBoundary.md)\
    Autodesk.Civil.DatabaseServicesSurfaceDefinitionBoundaries\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class SurfaceDefinitionBoundaries : SurfaceDefinitionBase<SurfaceOperationAddBoundary>
```

#### VB

```
Public NotInheritable Class SurfaceDefinitionBoundaries
	Inherits SurfaceDefinitionBase(Of SurfaceOperationAddBoundary)
```

#### C++

```
public ref class SurfaceDefinitionBoundaries sealed : public SurfaceDefinitionBase<SurfaceOperationAddBoundary^>
```

The SurfaceDefinitionBoundaries type exposes the following members.

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [AddBoundaries(ObjectIdCollection, Double, SurfaceBoundaryType, Boolean)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/6b3f6f54-42ab-c3c0-bf67-340ab8fa7215.htm) | Adds boundaries to the surface from a collection of entity ObjectIds. |
|  | [AddBoundaries(Point2dCollection, Double, SurfaceBoundaryType, Boolean)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/a82eb0a2-7222-3798-d8b4-a7d1c0a38fa2.htm) | Adds boundaries to the surface from a Point2dCollection. |
|  | [AddBoundaries(Point3dCollection, Double, SurfaceBoundaryType, Boolean)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/0a54babf-b5cb-b0e4-ad15-022e012f36ef.htm) | Adds boundaries to the surface from a Point3dCollection. |

## Remarks

Operations are stored in the order they are performed on the surface.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
