This class encapsulates the operation of minimizing the flat areas for a TinSurface.

## Inheritance Hierarchy

SystemObject\
  [Autodesk.Civil.DatabaseServicesSurfaceOperation](SurfaceOperation.md)\
    Autodesk.Civil.DatabaseServicesSurfaceOperationMinimizeFlatAreas\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public class SurfaceOperationMinimizeFlatAreas : SurfaceOperation
```

#### VB

```
Public Class SurfaceOperationMinimizeFlatAreas
	Inherits SurfaceOperation
```

#### C++

```
public ref class SurfaceOperationMinimizeFlatAreas : public SurfaceOperation
```

The SurfaceOperationMinimizeFlatAreas type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [CountOfAddedPoints](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0b57c202-e414-3c10-7654-9581a6c18e0b.htm) | Gets the count of points added by this operation. |
|  | [CountOfRemovedPoints](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/31540dda-b44a-83e3-6d42-ce54d2dd2227.htm) | Gets the count of points removed by this operation. |
|  | [Enabled](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0bc83856-59f8-3712-b4b2-0fc92e289be0.htm) | Gets or sets whether this operation is included when the surface is built.  (Inherited from [SurfaceOperation](SurfaceOperation.md)) |
|  | [Guid](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b442333d-16a6-1826-4ef9-f890cc638541.htm) | Gets the GUID of the operation.  (Inherited from [SurfaceOperation](SurfaceOperation.md)) |
|  | [MinimizeFlatAreaOptions](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3c415df2-b84a-eb98-dfc0-21a1878145a7.htm) | Gets the options for the minimize flat areas operation. |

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
