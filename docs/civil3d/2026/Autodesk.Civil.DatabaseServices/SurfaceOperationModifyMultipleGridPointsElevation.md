This class encapsulates the operation of changing the elevation of multiple GridSurface points.

## Inheritance Hierarchy

SystemObject\
  [Autodesk.Civil.DatabaseServicesSurfaceOperation](SurfaceOperation.md)\
    Autodesk.Civil.DatabaseServicesSurfaceOperationModifyMultipleGridPointsElevation\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public class SurfaceOperationModifyMultipleGridPointsElevation : SurfaceOperation
```

#### VB

```
Public Class SurfaceOperationModifyMultipleGridPointsElevation
	Inherits SurfaceOperation
```

#### C++

```
public ref class SurfaceOperationModifyMultipleGridPointsElevation : public SurfaceOperation
```

The SurfaceOperationModifyMultipleGridPointsElevation type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Elevation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b4b84db-cacf-234e-6efe-7a7c12c33f42.htm) | Gets the elevation value of grid points for the operation. |
|  | [Enabled](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0bc83856-59f8-3712-b4b2-0fc92e289be0.htm) | Gets or sets whether this operation is included when the surface is built.  (Inherited from [SurfaceOperation](SurfaceOperation.md)) |
|  | [Guid](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b442333d-16a6-1826-4ef9-f890cc638541.htm) | Gets the GUID of the operation.  (Inherited from [SurfaceOperation](SurfaceOperation.md)) |
|  | [IsDeltaElevation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/707b81d0-eccb-43c9-563f-082c1f145997.htm) | Gets whether the Elevation value represents the new elevation or delta elevation. |
|  | [Locations](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a9155590-98a6-dd90-bc74-34a510528476.htm) | Gets the grid point locations for the operation. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Dispose](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d7b3e4c4-bbc5-ebd7-8ece-1d1d3f8acbd0.htm) | (Inherited from [SurfaceOperation](SurfaceOperation.md)) |
|  | [MoveDown](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fe732ce5-decd-8f21-ccf8-49676a51f1d3.htm) | Moves the operation one position down in the operation list.  (Inherited from [SurfaceOperation](SurfaceOperation.md)) |
|  | [MoveToBottom](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/575bbd57-4216-c5d4-54cb-188f5aa05d6f.htm) | Moves the operation to the bottom of the operation list.  (Inherited from [SurfaceOperation](SurfaceOperation.md)) |
|  | [MoveToTop](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cdf7e6e8-c662-a125-c8f6-a311c7c5ec40.htm) | Moves the operation to the top of the operation list.  (Inherited from [SurfaceOperation](SurfaceOperation.md)) |
|  | [MoveUp](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c8121f12-f9ef-acdf-f13b-ab037320dd28.htm) | Moves the operation one position up in the operation list.  (Inherited from [SurfaceOperation](SurfaceOperation.md)) |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
