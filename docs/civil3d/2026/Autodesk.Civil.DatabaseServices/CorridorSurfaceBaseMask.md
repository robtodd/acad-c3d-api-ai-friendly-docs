Base class for CorridorSurfaceMask and CorridorSurfaceBoundary.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]\
    Autodesk.Civil.DatabaseServicesCorridorSurfaceBaseMask\
      [Autodesk.Civil.DatabaseServicesCorridorSurfaceBoundary](CorridorSurfaceBoundary.md)\
      [Autodesk.Civil.DatabaseServicesCorridorSurfaceMask](CorridorSurfaceMask.md)\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public abstract class CorridorSurfaceBaseMask : [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
```

#### VB

```
Public MustInherit Class CorridorSurfaceBaseMask
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
```

#### C++

```
public ref class CorridorSurfaceBaseMask abstract : public [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
```

The CorridorSurfaceBaseMask type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [CorridorId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ea0d7684-510f-f10a-96c7-84e625a74fda.htm) | Gets the ID of the parent Corridor. |
|  | [Description](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bf5a0fd1-7625-6c68-eaf6-c66cd25617dd.htm) | Gets or sets the description. |
|  | [FeatureLineComponents](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6923e612-e29f-2271-1379-524e1bf61661.htm) | Gets the collection of feature line components that make up the edge, if the border was originally defined by selecting segments of feature lines. |
|  | [IsDefinedFromPolygon](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/02bfcdca-2aae-e145-9095-7268c1212ad8.htm) | Gets a boolean value which specified whether the mask or boundary is defined from polygon. |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f1be16d5-0f15-a64b-98e2-fb8f3fd77321.htm) | Gets or sets the name. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [PolygonPoints](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9000eedd-4fa5-b5a7-3202-20ce6df3ad4e.htm) |  |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
