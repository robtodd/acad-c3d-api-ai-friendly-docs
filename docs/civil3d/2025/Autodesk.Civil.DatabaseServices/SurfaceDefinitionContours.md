This class encapsulates the contour operation list on the surface.

## Inheritance Hierarchy

SystemObject\
  SurfaceDefinitionBase[SurfaceOperationAddContour](SurfaceOperationAddContour.md)\
    Autodesk.Civil.DatabaseServicesSurfaceDefinitionContours\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class SurfaceDefinitionContours : SurfaceDefinitionBase<SurfaceOperationAddContour>
```

#### VB

```
Public NotInheritable Class SurfaceDefinitionContours
	Inherits SurfaceDefinitionBase(Of SurfaceOperationAddContour)
```

#### C++

```
public ref class SurfaceDefinitionContours sealed : public SurfaceDefinitionBase<SurfaceOperationAddContour^>
```

The SurfaceDefinitionContours type exposes the following members.

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [AddContours(ObjectIdCollection, Double, Double, Double, Double)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1f14c61b-d12f-4dc7-b522-2cc9ecadfa7a.htm) | Adds contours to a surface from entities in an ObjectIdCollection. |
|  | [AddContours(Point2dCollection, Double, Double, Double, Double)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/44aeb764-14bb-629b-2331-90e5ec05f4a8.htm) | Adds contours to a surface from a collection of 2d points. |
|  | [AddContours(Point3dCollection, Double, Double, Double, Double)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/0d0a17d2-ea80-3cd5-6570-9585ea0f7bf7.htm) | Adds contours to a surface from a collection of 3d points. |
|  | [AddContours(ObjectIdCollection, Double, Double, Double, Double, SurfaceMinimizeFlatAreaOptions)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/87f6ac79-ff86-45c1-6cc5-08ef4da44a8c.htm) | Adds contours to a surface from entities in an ObjectIdCollection, and minimizes flat areas. |
|  | [AddContours(Point2dCollection, Double, Double, Double, Double, SurfaceMinimizeFlatAreaOptions)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/85101a14-03fd-7e87-631b-169cc5ddaddb.htm) | Adds contours to a surface from a 2d point collection, and minimizes flat areas. |
|  | [AddContours(Point3dCollection, Double, Double, Double, Double, SurfaceMinimizeFlatAreaOptions)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/bd92bf4e-e4cd-186a-d02f-cf0c3bf85755.htm) | Adds contours to the surface from a 3d point collection, and minimizes flat areas. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
