This class encapsulates drawing object addition operations on a surface.

## Inheritance Hierarchy

SystemObject\
  SurfaceDefinitionBase[SurfaceOperationAddDrawingObject](SurfaceOperationAddDrawingObject.md)\
    Autodesk.Civil.DatabaseServicesSurfaceDefinitionDrawingObjects\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class SurfaceDefinitionDrawingObjects : SurfaceDefinitionBase<SurfaceOperationAddDrawingObject>
```

#### VB

```
Public NotInheritable Class SurfaceDefinitionDrawingObjects
	Inherits SurfaceDefinitionBase(Of SurfaceOperationAddDrawingObject)
```

#### C++

```
public ref class SurfaceDefinitionDrawingObjects sealed : public SurfaceDefinitionBase<SurfaceOperationAddDrawingObject^>
```

The SurfaceDefinitionDrawingObjects type exposes the following members.

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [AddFrom3DFaces(ObjectIdCollection, Boolean, String)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/0567f6b9-c6d2-160f-a7c5-6c3383dc0600.htm) | Creates surface point data from AutoCAD 3DFace objects. |
|  | [AddFrom3DFaces(Point3dCollection, IEnumerableKeyValuePairInt32, Int32, String)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2429bacd-6a70-ccfe-fc4e-109e15f10920.htm) | Creates point data from points and edge information. |
|  | [AddFromBlocks](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ba5b9cb8-9795-24e7-bfca-081bc2eb7d5b.htm) | Creates point data from AutoCAD Block Reference objects. |
|  | [AddFromLines](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/d73f6875-91c2-b92d-1cdb-cd4316076f13.htm) | Creates surface point data from AutoCAD Line objects. |
|  | [AddFromPoints](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f272b437-8928-16aa-fa1a-631092b94120.htm) | Creates surface point data from AutoCAD Point objects. |
|  | [AddFromPolyFaces](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/8ef46b24-88e1-643d-aada-0da94aff22a6.htm) | Creates surface point data from AutoCAD PolyFaceMesh objects. |
|  | [AddFromTexts](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/073f53cf-ee87-de3d-5e0a-5daafc1de98c.htm) | Creates surface point data from AutoCAD Text objects. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
