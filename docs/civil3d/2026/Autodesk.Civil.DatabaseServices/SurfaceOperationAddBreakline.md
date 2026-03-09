This class encapsulates the operation of adding breaklines to a surface. Methods that import or create breaklines on a surface
return this object, which contains all breaklines created in the operation.

## Inheritance Hierarchy

SystemObject\
  [Autodesk.Civil.DatabaseServicesSurfaceOperation](SurfaceOperation.md)\
    Autodesk.Civil.DatabaseServicesSurfaceOperationAddBreakline\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public class SurfaceOperationAddBreakline : SurfaceOperation,
	IEnumerable<SurfaceBreakline>
```

#### VB

```
Public Class SurfaceOperationAddBreakline
	Inherits SurfaceOperation
	Implements IEnumerable(Of SurfaceBreakline)
```

#### C++

```
public ref class SurfaceOperationAddBreakline : public SurfaceOperation,
	IEnumerable<SurfaceBreakline^>
```

The SurfaceOperationAddBreakline type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [BreaklineType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/780dc7ef-b55b-9dd5-e813-2781fa11d393.htm) | Gets the type of breakline in the operation . |
|  | [Count](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a2fdbf7a-f392-6920-56c5-31ebd7e6c4e5.htm) | Gets the count of the breaklines contained in current operation. |
|  | [Description](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/378d50e6-d5d4-212b-3d1b-4c7dc0e77ef2.htm) | Gets or sets the description for the operation. |
|  | [Enabled](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0bc83856-59f8-3712-b4b2-0fc92e289be0.htm) | Gets or sets whether this operation is included when the surface is built.  (Inherited from [SurfaceOperation](SurfaceOperation.md)) |
|  | [Guid](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b442333d-16a6-1826-4ef9-f890cc638541.htm) | Gets the GUID of the operation.  (Inherited from [SurfaceOperation](SurfaceOperation.md)) |
|  | [Item](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/87d1b9e5-1fcc-c2f0-7da8-edba258b218d.htm) |  |
|  | [MaximumDistance](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bad137c1-ef07-38b0-090c-d96e8e183a6f.htm) | Gets the maximum distance between vertices. |
|  | [MidOrdinateDistance](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5f6c7754-c7e1-d538-ed29-1e224f365b28.htm) | Gets the midOrdinateDistance value that is used to tessellate the arcs in the polyline when a breakline is defined from a polyline with curves. |
|  | [WeedingAngle](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/614e52c9-869b-f647-fc1e-fc884520a992.htm) | Gets the angle value for the weeding factor. |
|  | [WeedingDistance](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9324c7ea-9c1e-1262-1eed-80b3ac9fb2a8.htm) | Gets the distance value for the weeding factor. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Dispose](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d7b3e4c4-bbc5-ebd7-8ece-1d1d3f8acbd0.htm) | (Inherited from [SurfaceOperation](SurfaceOperation.md)) |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a45f84de-24fd-d06c-ee9f-82b2268d0bda.htm) | Implements the method declared in the IEnumerable<T> interface. This method returns an enumerator for this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/872f0b02-ce9d-4406-5f87-fcbce9028bac.htm) | Implements the method declared in the IEnumerable interface. This method returns an enumerator for this collection. |
|  | [InsertIntoDrawing](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4723b176-a4a7-7416-516a-b6309c86a527.htm) | Inserts breaklines in the current operation into the drawing as AutoCAD polylines. |
|  | [MoveDown](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fe732ce5-decd-8f21-ccf8-49676a51f1d3.htm) | Moves the operation one position down in the operation list.  (Inherited from [SurfaceOperation](SurfaceOperation.md)) |
|  | [MoveToBottom](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/575bbd57-4216-c5d4-54cb-188f5aa05d6f.htm) | Moves the operation to the bottom of the operation list.  (Inherited from [SurfaceOperation](SurfaceOperation.md)) |
|  | [MoveToTop](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cdf7e6e8-c662-a125-c8f6-a311c7c5ec40.htm) | Moves the operation to the top of the operation list.  (Inherited from [SurfaceOperation](SurfaceOperation.md)) |
|  | [MoveUp](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c8121f12-f9ef-acdf-f13b-ab037320dd28.htm) | Moves the operation one position up in the operation list.  (Inherited from [SurfaceOperation](SurfaceOperation.md)) |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
