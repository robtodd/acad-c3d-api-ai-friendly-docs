This class encapsulates the operation of adding 3D faces to surface.

## Inheritance Hierarchy

SystemObject\
  [Autodesk.Civil.DatabaseServicesSurfaceOperation](SurfaceOperation.md)\
    [Autodesk.Civil.DatabaseServicesSurfaceOperationAddDrawingObject](SurfaceOperationAddDrawingObject.md)\
      Autodesk.Civil.DatabaseServicesSurfaceOperationAdd3DFaces\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public class SurfaceOperationAdd3DFaces : SurfaceOperationAddDrawingObject
```

#### VB

```
Public Class SurfaceOperationAdd3DFaces
	Inherits SurfaceOperationAddDrawingObject
```

#### C++

```
public ref class SurfaceOperationAdd3DFaces : public SurfaceOperationAddDrawingObject
```

The SurfaceOperationAdd3DFaces type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Description](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/37a3b6e4-e5dc-b295-1ea9-f219deded48f.htm) | Gets description for the current operation.  (Inherited from [SurfaceOperationAddDrawingObject](SurfaceOperationAddDrawingObject.md)) |
|  | [Enabled](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0bc83856-59f8-3712-b4b2-0fc92e289be0.htm) | Gets or sets whether this operation is included when the surface is built.  (Inherited from [SurfaceOperation](SurfaceOperation.md)) |
|  | [Guid](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b442333d-16a6-1826-4ef9-f890cc638541.htm) | Gets the GUID of the operation.  (Inherited from [SurfaceOperation](SurfaceOperation.md)) |
|  | [MaintainEdge](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a83e555f-312d-b3b7-7359-d05256858fe0.htm) | Gets whether to define the Autodesk Civil 3D triangle edges based on the edges defined in the original AutoCAD object.  (Inherited from [SurfaceOperationAddDrawingObject](SurfaceOperationAddDrawingObject.md)) |
|  | [ObjectType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/194149b7-df7f-c7f4-3c11-4c6afdbc66da.htm) | Gets the type of object from which the surface points data are created in the current operation.  (Inherited from [SurfaceOperationAddDrawingObject](SurfaceOperationAddDrawingObject.md)) |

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
