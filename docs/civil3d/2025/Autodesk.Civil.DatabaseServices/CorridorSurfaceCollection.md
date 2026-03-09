A collection of corridor surface (CorridorSurface) objects.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]\
    Autodesk.Civil.DatabaseServicesCorridorSurfaceCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class CorridorSurfaceCollection : [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>],
	IEnumerable<CorridorSurface>
```

#### VB

```
Public NotInheritable Class CorridorSurfaceCollection
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
	Implements IEnumerable(Of CorridorSurface)
```

#### C++

```
public ref class CorridorSurfaceCollection sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>],
	IEnumerable<CorridorSurface^>
```

The CorridorSurfaceCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [CorridorId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/3b7d859f-76c9-5103-8072-5e6758f90372.htm) | Gets the ObjectId of the parent Corridor. |
|  | [Count](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5aa0f9b3-d75a-7276-0eac-d2bf7d64285e.htm) | Gets the number of CorridorSurface objects in the collection. |
|  | [ItemInt32](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/4d32cad0-5c41-fa2d-d2b3-90d07ba56160.htm) |  |
|  | [ItemString](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/d3b7fa5e-a6a6-5105-e198-319f00674159.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Add(String)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/66afa6cb-5376-e888-4736-b5a473e4fcd2.htm) | Adds an empty corridor surface with name and default style. |
|  | [Add(String, ObjectId)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/195f4311-d91d-c984-e3ae-605b31652770.htm) | Adds an empty corridor surface with name and style. |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/93f838dc-9c28-a49e-2d6d-6d11dc4bb644.htm) | Implements the method declared in the IEnumerable<T> interface. This method return an enumerator which can be use to enumerate this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b30c3ab5-ce9b-711c-e8cb-631fc189c1ea.htm) | Implements the method declared in the IEnumerable interface. This method return an enumerator which can be used to enumerate this collection. |
|  | [Remove(CorridorSurface)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/d06c0cba-b0b7-fea1-3e68-8632e58815f5.htm) | Removes the given CorridorSurface. |
|  | [Remove(String)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/687a1c66-b0d1-2a9d-52ff-373085c2581d.htm) | Removes a CorridorSurface with the given name. |
|  | [RemoveAt](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/c42d1b08-5709-207a-394a-4b98f4885fbb.htm) | Removes a CorridorSurface by index. |
|  | [SurfaceNames](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/43878923-946f-adcd-174b-f4f5556dfd53.htm) | Gets an array of surface names from the collection. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
