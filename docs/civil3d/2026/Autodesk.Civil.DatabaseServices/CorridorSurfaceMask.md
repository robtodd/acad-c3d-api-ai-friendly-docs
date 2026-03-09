The corridor surface mask is a region defined by a polygon or a series of feature line components (FeatureLineComponent) describing the part of a corridor surface (CorridorSurface) that is visible.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]\
    [Autodesk.Civil.DatabaseServicesCorridorSurfaceBaseMask](CorridorSurfaceBaseMask.md)\
      Autodesk.Civil.DatabaseServicesCorridorSurfaceMask\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class CorridorSurfaceMask : CorridorSurfaceBaseMask
```

#### VB

```
Public NotInheritable Class CorridorSurfaceMask
	Inherits CorridorSurfaceBaseMask
```

#### C++

```
public ref class CorridorSurfaceMask sealed : public CorridorSurfaceBaseMask
```

The CorridorSurfaceMask type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [CorridorId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ea0d7684-510f-f10a-96c7-84e625a74fda.htm) | Gets the ID of the parent Corridor.  (Inherited from [CorridorSurfaceBaseMask](CorridorSurfaceBaseMask.md)) |
|  | [Description](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bf5a0fd1-7625-6c68-eaf6-c66cd25617dd.htm) | Gets or sets the description.  (Inherited from [CorridorSurfaceBaseMask](CorridorSurfaceBaseMask.md)) |
|  | [FeatureLineComponents](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6923e612-e29f-2271-1379-524e1bf61661.htm) | Gets the collection of feature line components that make up the edge, if the border was originally defined by selecting segments of feature lines.  (Inherited from [CorridorSurfaceBaseMask](CorridorSurfaceBaseMask.md)) |
|  | [IsDefinedFromPolygon](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/02bfcdca-2aae-e145-9095-7268c1212ad8.htm) | Gets a boolean value which specified whether the mask or boundary is defined from polygon.  (Inherited from [CorridorSurfaceBaseMask](CorridorSurfaceBaseMask.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f1be16d5-0f15-a64b-98e2-fb8f3fd77321.htm) | Gets or sets the name.  (Inherited from [CorridorSurfaceBaseMask](CorridorSurfaceBaseMask.md)) |
|  | [RenderMaterialId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c09085d1-6aaa-a288-91a1-36862da08c96.htm) | Specifies the ObjectId of render material associated with the CorridorSurfaceMask. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [PolygonPoints](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9000eedd-4fa5-b5a7-3202-20ce6df3ad4e.htm) | (Inherited from [CorridorSurfaceBaseMask](CorridorSurfaceBaseMask.md)) |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
