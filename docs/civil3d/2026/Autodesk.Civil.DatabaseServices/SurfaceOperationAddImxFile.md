This class encapsulates the operation of adding Imx file to a surface.

## Inheritance Hierarchy

SystemObject\
  [Autodesk.Civil.DatabaseServicesSurfaceOperation](SurfaceOperation.md)\
    Autodesk.Civil.DatabaseServicesSurfaceOperationAddImxFile\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public class SurfaceOperationAddImxFile : SurfaceOperation
```

#### VB

```
Public Class SurfaceOperationAddImxFile
	Inherits SurfaceOperation
```

#### C++

```
public ref class SurfaceOperationAddImxFile : public SurfaceOperation
```

The SurfaceOperationAddImxFile type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [DoCoordinateConversion](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/36aab925-f392-413c-1ee3-eb2912f70d65.htm) | Gets or sets the doCoordinateConversion value. If this is true, the operation will attempt to transform the IMX surface data to match the coordinate system of the drawing. |
|  | [Enabled](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0bc83856-59f8-3712-b4b2-0fc92e289be0.htm) | Gets or sets whether this operation is included when the surface is built.  (Inherited from [SurfaceOperation](SurfaceOperation.md)) |
|  | [FileSize](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fb54ba9d-83a3-2830-dc93-3f169dd84819.htm) | Gets the size of the Imx file. |
|  | [GitHash](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d31d1d43-f67c-93aa-c96e-5904df2551bd.htm) | Gets or sets the GitHash value |
|  | [Guid](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b442333d-16a6-1826-4ef9-f890cc638541.htm) | Gets the GUID of the operation.  (Inherited from [SurfaceOperation](SurfaceOperation.md)) |
|  | [ImxFileName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8fdc1b1e-47cc-f16f-9eb1-b6174f3bedb5.htm) | Gets or sets the full path of the Imx file. |
|  | [Query](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ca93ba27-6881-c044-ba35-1cdf2bf8b5d3.htm) | Gets or sets the Query clause |
|  | [SurfaceName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b1ce32e4-1c11-47f5-4f40-54a5b69a2c2b.htm) | Gets or sets the surface name within the Imx file. |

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
