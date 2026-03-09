This class encapsulates the operation of adding a point file to a surface.

## Inheritance Hierarchy

SystemObject\
  [Autodesk.Civil.DatabaseServicesSurfaceOperation](SurfaceOperation.md)\
    Autodesk.Civil.DatabaseServicesSurfaceOperationAddPointFile\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public class SurfaceOperationAddPointFile : SurfaceOperation
```

#### VB

```
Public Class SurfaceOperationAddPointFile
	Inherits SurfaceOperation
```

#### C++

```
public ref class SurfaceOperationAddPointFile : public SurfaceOperation
```

The SurfaceOperationAddPointFile type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Enabled](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0bc83856-59f8-3712-b4b2-0fc92e289be0.htm) | Gets or sets whether this operation is included when the surface is built.  (Inherited from [SurfaceOperation](SurfaceOperation.md)) |
|  | [FileFormat](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d620b210-f85a-78ac-4ea6-43f91bf65faf.htm) | Gets the point file format in the current operation. |
|  | [Guid](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b442333d-16a6-1826-4ef9-f890cc638541.htm) | Gets the GUID of the operation.  (Inherited from [SurfaceOperation](SurfaceOperation.md)) |
|  | [PointFileName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8360ade2-fbdf-512c-1dc1-0f38dd2b8b30.htm) | Gets or sets the full path of the point file in the current operation. |
|  | [ShouldExpandCoordinateData](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b37951aa-42f0-655d-0a91-5d48ed539f6b.htm) | Specifies whether to calculate the coordinate data properties of the points, such as degrees, minutes, seconds, and hemisphere for latitude and longitude. |
|  | [ShouldTransformPointCoordinates](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/40c9696e-1a8b-e54d-d9fe-9b4e2c2116c7.htm) | Specifies whether to transfrom the points in the file. |
|  | [UseAdjustedElevation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3814a93b-4360-1410-9fc4-e8b558ee5bee.htm) | Specifies whether to adjust the point elevation values |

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
