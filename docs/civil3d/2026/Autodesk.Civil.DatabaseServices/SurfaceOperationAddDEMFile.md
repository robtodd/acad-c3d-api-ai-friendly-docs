This class encapsulates the operation of adding DEM file to a surface.

## Inheritance Hierarchy

SystemObject\
  [Autodesk.Civil.DatabaseServicesSurfaceOperation](SurfaceOperation.md)\
    Autodesk.Civil.DatabaseServicesSurfaceOperationAddDEMFile\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public class SurfaceOperationAddDEMFile : SurfaceOperation
```

#### VB

```
Public Class SurfaceOperationAddDEMFile
	Inherits SurfaceOperation
```

#### C++

```
public ref class SurfaceOperationAddDEMFile : public SurfaceOperation
```

The SurfaceOperationAddDEMFile type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [CoordinateSystemCode](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/140fb374-933f-ffa3-0e4a-e2a41a1ba27b.htm) | Gets the coordinate system code applied for transformation in the current adding DEM file operation. |
|  | [CustomeNullElevation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8a2fe04d-c166-c4e8-2e2e-891cc9021e31.htm) | Gets the custome null elevation value. |
|  | [DEMFileName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d347f97a-e956-6b36-ed2c-8d95a10d4bbb.htm) | Gets or sets the full path of the DEM file. |
|  | [Enabled](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0bc83856-59f8-3712-b4b2-0fc92e289be0.htm) | Gets or sets whether this operation is included when the surface is built.  (Inherited from [SurfaceOperation](SurfaceOperation.md)) |
|  | [FileSize](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/93e498dd-7230-d1c2-721b-d162f5dd5964.htm) | Gets the size of the DEM file. |
|  | [Guid](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b442333d-16a6-1826-4ef9-f890cc638541.htm) | Gets the GUID of the operation.  (Inherited from [SurfaceOperation](SurfaceOperation.md)) |
|  | [UseCustomNullElevation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2f8038b7-8f43-68a6-f486-3633f6e96918.htm) | Gets a boolean value that specifies whether to use the custome null elevation in the current adding DEM file operation. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Dispose](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d7b3e4c4-bbc5-ebd7-8ece-1d1d3f8acbd0.htm) | (Inherited from [SurfaceOperation](SurfaceOperation.md)) |
|  | [MoveDown](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fe732ce5-decd-8f21-ccf8-49676a51f1d3.htm) | Moves the operation one position down in the operation list.  (Inherited from [SurfaceOperation](SurfaceOperation.md)) |
|  | [MoveToBottom](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/575bbd57-4216-c5d4-54cb-188f5aa05d6f.htm) | Moves the operation to the bottom of the operation list.  (Inherited from [SurfaceOperation](SurfaceOperation.md)) |
|  | [MoveToTop](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cdf7e6e8-c662-a125-c8f6-a311c7c5ec40.htm) | Moves the operation to the top of the operation list.  (Inherited from [SurfaceOperation](SurfaceOperation.md)) |
|  | [MoveUp](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c8121f12-f9ef-acdf-f13b-ab037320dd28.htm) | Moves the operation one position up in the operation list.  (Inherited from [SurfaceOperation](SurfaceOperation.md)) |

## Remarks

An instance of this class is returned by the AddDEMFile() method.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
