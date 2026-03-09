This class represents the options for simplifing a TinSurface object.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesSurfaceSimplifyOptions\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public class SurfaceSimplifyOptions
```

#### VB

```
Public Class SurfaceSimplifyOptions
```

#### C++

```
public ref class SurfaceSimplifyOptions
```

The SurfaceSimplifyOptions type exposes the following members.

## Constructors

|  | Name | Description |
| --- | --- | --- |
|  | [SurfaceSimplifyOptions(SurfaceSimplifyOptions)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/80ecc6dd-5f72-c2fa-3afb-c321a72ebf2e.htm) | SurfaceSimplifyOptions copy constructor. |
|  | [SurfaceSimplifyOptions(SurfaceSimplifyType)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/af21c7c0-71af-909c-672b-e4ec392603a6.htm) | SurfaceSimplifyOptions constructor. |

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [MaximumChangeInElevation](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/7f894ce4-14c9-335c-1bea-6a34ba07748a.htm) | Gets or sets the maximum change in elevation. |
|  | [PercentageToRemove](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/b5fb4c70-94a0-4519-2de4-35cddb923b72.htm) | Gets or sets the value that specifies the percentage of points to remove. |
|  | [RegionOption](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/e9934dfd-9b26-c286-e0c0-a3a44484e8ab.htm) | Gets the region option for surface simplification. |
|  | [SimplifyMethod](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/5279cdbe-ee4d-c3de-3e10-2e355bf54e2c.htm) | Gets or sets the simplification method to apply to the surface. |
|  | [UseMaximumChangeInElevation](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/445c5044-7780-20a9-d5ab-4e30e577ec4b.htm) | Gets or sets whether to use maximum change in elevation. |
|  | [UsePercentageToRemove](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/511c9579-b49a-a30d-7de4-6c51d247ccad.htm) | Gets or sets whether to use percentage of points to remove. |
|  | [UserSpecifiedPolygonRegion](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/923d282e-34c1-7bee-551e-3ed3b6cd841c.htm) | Gets or sets the region within the surface to apply the simplification to. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Equals](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/c6e3a0bc-01a3-7713-f5d0-bb75810f46f1.htm) | (Overrides ObjectEquals(Object)) |
|  | [SetSurfaceBorderAsRegion](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/cc9bf09b-8a08-b04a-4ca0-37d6c90778f3.htm) | Sets the surface border as region to apply the simplification. |
|  | [SetUserSpecifiedPolygonRegionByEntityId](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/4f0ef173-c37b-9403-6b19-977c861eeb79.htm) | Sets the region defined by an existing entity in the drawing. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
