This class encapsulates the breakline operation list for a surface. Operations are held in the order they are performed on the surface.

## Inheritance Hierarchy

SystemObject\
  SurfaceDefinitionBase[SurfaceOperationAddBreakline](SurfaceOperationAddBreakline.md)\
    Autodesk.Civil.DatabaseServicesSurfaceDefinitionBreaklines\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class SurfaceDefinitionBreaklines : SurfaceDefinitionBase<SurfaceOperationAddBreakline>
```

#### VB

```
Public NotInheritable Class SurfaceDefinitionBreaklines
	Inherits SurfaceDefinitionBase(Of SurfaceOperationAddBreakline)
```

#### C++

```
public ref class SurfaceDefinitionBreaklines sealed : public SurfaceDefinitionBase<SurfaceOperationAddBreakline^>
```

The SurfaceDefinitionBreaklines type exposes the following members.

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [AddBreaklinesFromFile](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/de5bd9c0-216c-9993-2a66-46cfa8339cd6.htm) | Adds breaklines from a .flt file (ASCII file format), and maintains the link to the file. |
|  | [AddNonDestructiveBreaklines(ObjectIdCollection, Double)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/a263a3a4-3b7d-e394-0ffc-63b3b3132f8a.htm) | Adds non-destructive breaklines to a surface from a collection of entities. |
|  | [AddNonDestructiveBreaklines(Point2dCollection, Double)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/5e76613f-e26c-4b64-9f7b-998dfca736ff.htm) | Adds non-destructive breaklines to a surface from a collection of 2d points. |
|  | [AddNonDestructiveBreaklines(Point3dCollection, Double)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/9c80407b-a34d-ac7c-0d5b-8f5ea502598a.htm) | Adds non-destructive breaklines to a surface from a collection of 3d points. |
|  | [AddProximityBreaklines(ObjectIdCollection, Double)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/14993c24-548a-1405-74e8-1f13d3f3761a.htm) | Adds proximity breaklines to a surface from an ObjectId collection. |
|  | [AddProximityBreaklines(Point2dCollection, Double)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f5b1e476-f83b-8966-95e8-91cb63ca50be.htm) | Adds proximity breaklines to a surface from a collection of 2d points. |
|  | [AddProximityBreaklines(Point3dCollection, Double)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f53628d2-9b9a-45a9-5844-663758a4fd3c.htm) | Adds proximity breaklines to a surface from a collection of 3d points. |
|  | [AddStandardBreaklines(ObjectIdCollection, Double, Double, Double, Double)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/4baf4825-3813-ddb4-b35f-7cb376440ec5.htm) | Adds standard breaklines to the surface fromm a collection of entities. |
|  | [AddStandardBreaklines(Point2dCollection, Double, Double, Double, Double)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/762c9f62-a32d-3f73-a83c-ad3c860f3e56.htm) | Adds standard breaklines to the surface from a collection of 2d points. |
|  | [AddStandardBreaklines(Point3dCollection, Double, Double, Double, Double)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/eb88742e-b9bb-d77b-bbcf-f5cc0aa76e23.htm) | Adds standard breaklines to the surface from a collection of 3d points. |
|  | [AddWallBreaklines(WallBreaklineCreationData, Double, Double, Double, Double)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/9d9203b1-5535-2749-8e8c-2f1e10679063.htm) | Adds wall breaklines to a surface, specifying a single elevation for all vertices. |
|  | [AddWallBreaklines(WallBreaklineCreationDataEx, Double, Double, Double, Double)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/95aa66ad-8ba2-d276-fb2d-46f8a759dffc.htm) | Adds wall breaklines to a surface, specifiying elevations for each vertex. |
|  | [ImportBreaklinesFromFile](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/95a5e8cf-a2f8-3da4-0e9b-b555e648de74.htm) | Adds breaklines from a .flt file (ASCII file format). |

## Remarks

The breaklines are defined by objects such as Polyline/Polyline2d/Polyline3d/Circle/Ellipse/Spline/Line or grading feature lines.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
