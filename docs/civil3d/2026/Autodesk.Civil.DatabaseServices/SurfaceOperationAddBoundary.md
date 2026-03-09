This class encapsulates boundary addition operations for a surface.

## Inheritance Hierarchy

SystemObject\
  [Autodesk.Civil.DatabaseServicesSurfaceOperation](SurfaceOperation.md)\
    Autodesk.Civil.DatabaseServicesSurfaceOperationAddBoundary\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public class SurfaceOperationAddBoundary : SurfaceOperation,
	IEnumerable<SurfaceBoundary>
```

#### VB

```
Public Class SurfaceOperationAddBoundary
	Inherits SurfaceOperation
	Implements IEnumerable(Of SurfaceBoundary)
```

#### C++

```
public ref class SurfaceOperationAddBoundary : public SurfaceOperation,
	IEnumerable<SurfaceBoundary^>
```

The SurfaceOperationAddBoundary type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [BoundaryType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c64c4159-ec66-9685-1e39-8a4da0134d80.htm) | Gets the boundary type for the current operation. |
|  | [Count](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d5c9652e-e04d-cfe0-ff2b-f9125c96bb4c.htm) | Gets the count of the boundaries in the current operation. |
|  | [Enabled](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0bc83856-59f8-3712-b4b2-0fc92e289be0.htm) | Gets or sets whether this operation is included when the surface is built.  (Inherited from [SurfaceOperation](SurfaceOperation.md)) |
|  | [Guid](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b442333d-16a6-1826-4ef9-f890cc638541.htm) | Gets the GUID of the operation.  (Inherited from [SurfaceOperation](SurfaceOperation.md)) |
|  | [IsTrimmed](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cac8bf16-22b6-b753-f02e-dc4c51645fc1.htm) | Gets whether the boundary is trimmed. |
|  | [Item](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e9888f89-07a3-9f31-d593-d7cd9adc0bc2.htm) |  |
|  | [MidOrdinateDistance](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b5f6e3b9-d323-f7d1-1729-ee11d73eefc5.htm) | Gets the midOrdinateDistance value that is used to tessellate the arcs in the polyline when a breakline is defined from a polyline with curves. |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4c8541b4-c626-e8d5-acf6-34359d237e5b.htm) | Gets or sets the name for the add boundary operation. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Dispose](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d7b3e4c4-bbc5-ebd7-8ece-1d1d3f8acbd0.htm) | (Inherited from [SurfaceOperation](SurfaceOperation.md)) |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6c7c3f0e-486f-9fed-7afb-a4144b6aeaa4.htm) | Implements the method declared in the IEnumerable<T> interface. This method returns an enumerator for this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f4ff76b1-d0fe-0d8e-0a33-d61db94da895.htm) | Implements the method declared in the IEnumerable interface. This method returns an enumerator for this collection. |
|  | [InsertIntoDrawing](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a87e9321-ff9b-0bdf-8c55-d85a7693eb3e.htm) | Inserts boundaries in the current operation into the drawing as AutoCAD polylines. |
|  | [MoveDown](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fe732ce5-decd-8f21-ccf8-49676a51f1d3.htm) | Moves the operation one position down in the operation list.  (Inherited from [SurfaceOperation](SurfaceOperation.md)) |
|  | [MoveToBottom](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/575bbd57-4216-c5d4-54cb-188f5aa05d6f.htm) | Moves the operation to the bottom of the operation list.  (Inherited from [SurfaceOperation](SurfaceOperation.md)) |
|  | [MoveToTop](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cdf7e6e8-c662-a125-c8f6-a311c7c5ec40.htm) | Moves the operation to the top of the operation list.  (Inherited from [SurfaceOperation](SurfaceOperation.md)) |
|  | [MoveUp](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c8121f12-f9ef-acdf-f13b-ab037320dd28.htm) | Moves the operation one position up in the operation list.  (Inherited from [SurfaceOperation](SurfaceOperation.md)) |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
