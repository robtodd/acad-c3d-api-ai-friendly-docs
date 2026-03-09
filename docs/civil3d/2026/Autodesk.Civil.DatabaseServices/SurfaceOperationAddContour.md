This class encapsulates the operation of adding contours to a surface.

## Inheritance Hierarchy

SystemObject\
  [Autodesk.Civil.DatabaseServicesSurfaceOperation](SurfaceOperation.md)\
    Autodesk.Civil.DatabaseServicesSurfaceOperationAddContour\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public class SurfaceOperationAddContour : SurfaceOperation
```

#### VB

```
Public Class SurfaceOperationAddContour
	Inherits SurfaceOperation
```

#### C++

```
public ref class SurfaceOperationAddContour : public SurfaceOperation
```

The SurfaceOperationAddContour type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Description](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/53dfe4ed-c293-c023-b0fa-89735d67f63c.htm) | Gets or sets the description for the operation. |
|  | [Enabled](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0bc83856-59f8-3712-b4b2-0fc92e289be0.htm) | Gets or sets whether this operation is included when the surface is built.  (Inherited from [SurfaceOperation](SurfaceOperation.md)) |
|  | [Guid](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b442333d-16a6-1826-4ef9-f890cc638541.htm) | Gets the GUID of the operation.  (Inherited from [SurfaceOperation](SurfaceOperation.md)) |
|  | [MaximumDistance](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1c6fd10b-bf92-e382-a7b3-d6416b555278.htm) | Gets the maximum distance between vertices. |
|  | [MidOrdinateDistance](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1bfcdf5c-a1d5-69af-2812-d77bd8f244bc.htm) | Gets the midOrdinateDistance value that is used to tessellate the arcs in the polyline when the breakline is defined from a polyline with curves. |
|  | [Summary](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2b05888a-46b3-1795-4d7b-5488b8f16b9a.htm) | Gets the summery for the operation. |
|  | [WeedingAngle](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8053779a-97b7-2c3f-9365-170fa1809572.htm) | Gets the angle value for the weeding factor. |
|  | [WeedingDistance](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bf0a9fab-d42b-7d81-bb0b-13277416370e.htm) | Gets the distance value for the weeding factor. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Dispose](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d7b3e4c4-bbc5-ebd7-8ece-1d1d3f8acbd0.htm) | (Inherited from [SurfaceOperation](SurfaceOperation.md)) |
|  | [InsertIntoDrawing](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5064551e-a092-59be-3f18-f1413480c469.htm) | Inserts contour data into the drawing as AutoCAD polylines. |
|  | [MoveDown](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fe732ce5-decd-8f21-ccf8-49676a51f1d3.htm) | Moves the operation one position down in the operation list.  (Inherited from [SurfaceOperation](SurfaceOperation.md)) |
|  | [MoveToBottom](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/575bbd57-4216-c5d4-54cb-188f5aa05d6f.htm) | Moves the operation to the bottom of the operation list.  (Inherited from [SurfaceOperation](SurfaceOperation.md)) |
|  | [MoveToTop](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cdf7e6e8-c662-a125-c8f6-a311c7c5ec40.htm) | Moves the operation to the top of the operation list.  (Inherited from [SurfaceOperation](SurfaceOperation.md)) |
|  | [MoveUp](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c8121f12-f9ef-acdf-f13b-ab037320dd28.htm) | Moves the operation one position up in the operation list.  (Inherited from [SurfaceOperation](SurfaceOperation.md)) |

## Remarks

An instance of this class is returned by the AddContours() method.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
