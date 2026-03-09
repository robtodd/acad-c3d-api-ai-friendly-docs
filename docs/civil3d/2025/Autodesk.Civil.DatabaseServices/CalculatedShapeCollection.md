Collection of calculated shape (CalculatedShape) objects.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]\
    Autodesk.Civil.DatabaseServicesCalculatedShapeCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class CalculatedShapeCollection : [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>],
	IEnumerable<CalculatedShape>
```

#### VB

```
Public NotInheritable Class CalculatedShapeCollection
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
	Implements IEnumerable(Of CalculatedShape)
```

#### C++

```
public ref class CalculatedShapeCollection sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>],
	IEnumerable<CalculatedShape^>
```

The CalculatedShapeCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [CorridorId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/3f80b4ba-3d93-73d8-0182-f2cb33600137.htm) | Gets the ObjectId of the parent Corridor. |
|  | [Count](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/0b279318-cb41-6710-a9c8-8e7eaf7492c1.htm) | Gets the number of CorridorSurfaceBoundary objects in the collection. |
|  | [Item](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/377fc5e2-8ce2-8dbf-5a55-079066e599af.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/e75f4c8a-c232-4536-4960-754209ab24f9.htm) | Implement the method declare in IEnumerable<T> interface. This method return an enumertor which can be use to enumerate this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b59a9b67-22d9-4820-b7d3-9b03e9971970.htm) | Implement the method declare in IEnumerable interface. This method return an enumertor which can be use to enumerate this collection. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
