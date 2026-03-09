The base class for all surface operations. This class encapsulates the common methods such as moveup, movedown, etc. for surface operations.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesSurfaceOperation\
    [More](#fullInheritance)\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public class SurfaceOperation : IDisposable
```

#### VB

```
Public Class SurfaceOperation
	Implements IDisposable
```

#### C++

```
public ref class SurfaceOperation : IDisposable
```

The SurfaceOperation type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Enabled](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0bc83856-59f8-3712-b4b2-0fc92e289be0.htm) | Gets or sets whether this operation is included when the surface is built. |
|  | [Guid](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b442333d-16a6-1826-4ef9-f890cc638541.htm) | Gets the GUID of the operation. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Dispose](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d7b3e4c4-bbc5-ebd7-8ece-1d1d3f8acbd0.htm) | Releases all resources used by the SurfaceOperation |
|  | [MoveDown](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fe732ce5-decd-8f21-ccf8-49676a51f1d3.htm) | Moves the operation one position down in the operation list. |
|  | [MoveToBottom](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/575bbd57-4216-c5d4-54cb-188f5aa05d6f.htm) | Moves the operation to the bottom of the operation list. |
|  | [MoveToTop](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cdf7e6e8-c662-a125-c8f6-a311c7c5ec40.htm) | Moves the operation to the top of the operation list. |
|  | [MoveUp](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c8121f12-f9ef-acdf-f13b-ab037320dd28.htm) | Moves the operation one position up in the operation list. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesSurfaceOperation\
    [Autodesk.Civil.DatabaseServicesSurfaceOperationAddBoundary](SurfaceOperationAddBoundary.md)\
    [Autodesk.Civil.DatabaseServicesSurfaceOperationAddBreakline](SurfaceOperationAddBreakline.md)\
    [Autodesk.Civil.DatabaseServicesSurfaceOperationAddBreaklineFromFile](SurfaceOperationAddBreaklineFromFile.md)\
    [Autodesk.Civil.DatabaseServicesSurfaceOperationAddContour](SurfaceOperationAddContour.md)\
    [Autodesk.Civil.DatabaseServicesSurfaceOperationAddDEMFile](SurfaceOperationAddDEMFile.md)\
    [Autodesk.Civil.DatabaseServicesSurfaceOperationAddDrawingObject](SurfaceOperationAddDrawingObject.md)\
    [Autodesk.Civil.DatabaseServicesSurfaceOperationAddGridPoint](SurfaceOperationAddGridPoint.md)\
    [Autodesk.Civil.DatabaseServicesSurfaceOperationAddImxFile](SurfaceOperationAddImxFile.md)\
    [Autodesk.Civil.DatabaseServicesSurfaceOperationAddLine](SurfaceOperationAddLine.md)\
    [Autodesk.Civil.DatabaseServicesSurfaceOperationAddPointFile](SurfaceOperationAddPointFile.md)\
    [Autodesk.Civil.DatabaseServicesSurfaceOperationAddPointGroup](SurfaceOperationAddPointGroup.md)\
    [Autodesk.Civil.DatabaseServicesSurfaceOperationAddSurveyQuery](SurfaceOperationAddSurveyQuery.md)\
    [Autodesk.Civil.DatabaseServicesSurfaceOperationAddTinFile](SurfaceOperationAddTinFile.md)\
    [Autodesk.Civil.DatabaseServicesSurfaceOperationAddTinMultipleVertices](SurfaceOperationAddTinMultipleVertices.md)\
    [Autodesk.Civil.DatabaseServicesSurfaceOperationAddTinVertex](SurfaceOperationAddTinVertex.md)\
    [Autodesk.Civil.DatabaseServicesSurfaceOperationAddXmlFile](SurfaceOperationAddXmlFile.md)\
    [Autodesk.Civil.DatabaseServicesSurfaceOperationCreateByCropping](SurfaceOperationCreateByCropping.md)\
    [Autodesk.Civil.DatabaseServicesSurfaceOperationCreatedFromCorridor](SurfaceOperationCreatedFromCorridor.md)\
    [Autodesk.Civil.DatabaseServicesSurfaceOperationDeleteGridPoint](SurfaceOperationDeleteGridPoint.md)\
    [Autodesk.Civil.DatabaseServicesSurfaceOperationDeleteLine](SurfaceOperationDeleteLine.md)\
    [Autodesk.Civil.DatabaseServicesSurfaceOperationDeleteMultipleGridPoints](SurfaceOperationDeleteMultipleGridPoints.md)\
    [Autodesk.Civil.DatabaseServicesSurfaceOperationDeleteMultipleLines](SurfaceOperationDeleteMultipleLines.md)\
    [Autodesk.Civil.DatabaseServicesSurfaceOperationDeleteMultipleTinVertices](SurfaceOperationDeleteMultipleTinVertices.md)\
    [Autodesk.Civil.DatabaseServicesSurfaceOperationDeleteTinVertex](SurfaceOperationDeleteTinVertex.md)\
    [Autodesk.Civil.DatabaseServicesSurfaceOperationMinimizeFlatAreas](SurfaceOperationMinimizeFlatAreas.md)\
    [Autodesk.Civil.DatabaseServicesSurfaceOperationModifyGridPointElevation](SurfaceOperationModifyGridPointElevation.md)\
    [Autodesk.Civil.DatabaseServicesSurfaceOperationModifyMultipleGridPointsElevation](SurfaceOperationModifyMultipleGridPointsElevation.md)\
    [Autodesk.Civil.DatabaseServicesSurfaceOperationModifyMultipleTinVerticesElevation](SurfaceOperationModifyMultipleTinVerticesElevation.md)\
    [Autodesk.Civil.DatabaseServicesSurfaceOperationModifyTinVertexElevation](SurfaceOperationModifyTinVertexElevation.md)\
    [Autodesk.Civil.DatabaseServicesSurfaceOperationMoveTinVertex](SurfaceOperationMoveTinVertex.md)\
    [Autodesk.Civil.DatabaseServicesSurfaceOperationPasteSurface](SurfaceOperationPasteSurface.md)\
    [Autodesk.Civil.DatabaseServicesSurfaceOperationRaise](SurfaceOperationRaise.md)\
    [Autodesk.Civil.DatabaseServicesSurfaceOperationSimplify](SurfaceOperationSimplify.md)\
    [Autodesk.Civil.DatabaseServicesSurfaceOperationSmooth](SurfaceOperationSmooth.md)\
    [Autodesk.Civil.DatabaseServicesSurfaceOperationSwapEdge](SurfaceOperationSwapEdge.md)\
    [Autodesk.Civil.DatabaseServicesSurfaceOperationTransformBy](SurfaceOperationTransformBy.md)\
