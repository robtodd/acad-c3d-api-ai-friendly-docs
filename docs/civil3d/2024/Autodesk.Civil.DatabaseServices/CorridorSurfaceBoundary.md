A corridor surface boundary represents an outside or inside edge of a corridor surface (CorridorSurface). It is defined by a polygon or a series of feature line components (FeatureLineComponent).

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]\
    [Autodesk.Civil.DatabaseServicesCorridorSurfaceBaseMask](CorridorSurfaceBaseMask.md)\
      Autodesk.Civil.DatabaseServicesCorridorSurfaceBoundary\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class CorridorSurfaceBoundary : CorridorSurfaceBaseMask
```

#### VB

```
Public NotInheritable Class CorridorSurfaceBoundary
	Inherits CorridorSurfaceBaseMask
```

#### C++

```
public ref class CorridorSurfaceBoundary sealed : public CorridorSurfaceBaseMask
```

The CorridorSurfaceBoundary type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [BoundaryType](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/fac407bb-616f-a783-a7ba-afdcdc8c652d.htm) | Gets or sets the surface boundary type. |
|  | [CorridorId](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ea0d7684-510f-f10a-96c7-84e625a74fda.htm) | Gets the ID of the parent Corridor.  (Inherited from [CorridorSurfaceBaseMask](CorridorSurfaceBaseMask.md)) |
|  | [Description](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/bf5a0fd1-7625-6c68-eaf6-c66cd25617dd.htm) | Gets or sets the description.  (Inherited from [CorridorSurfaceBaseMask](CorridorSurfaceBaseMask.md)) |
|  | [FeatureLineComponents](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/6923e612-e29f-2271-1379-524e1bf61661.htm) | Gets the collection of feature line components that make up the edge, if the border was originally defined by selecting segments of feature lines.  (Inherited from [CorridorSurfaceBaseMask](CorridorSurfaceBaseMask.md)) |
|  | [IsCorridorExtents](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/c88d9fc5-e013-56b3-ed0f-9e8df32954c1.htm) | Gets a boolean value which specifies whether the boundary is defined with corridor extents. |
|  | [IsDefinedFromPolygon](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/02bfcdca-2aae-e145-9095-7268c1212ad8.htm) | Gets a boolean value which specified whether the mask or boundary is defined from polygon.  (Inherited from [CorridorSurfaceBaseMask](CorridorSurfaceBaseMask.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f1be16d5-0f15-a64b-98e2-fb8f3fd77321.htm) | Gets or sets the name.  (Inherited from [CorridorSurfaceBaseMask](CorridorSurfaceBaseMask.md)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [GetExtentsBoundaries](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/2fd41853-9d86-03f5-8d05-480d976970de.htm) |  |
|  | [PolygonPoints](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/9000eedd-4fa5-b5a7-3202-20ce6df3ad4e.htm) | (Inherited from [CorridorSurfaceBaseMask](CorridorSurfaceBaseMask.md)) |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
