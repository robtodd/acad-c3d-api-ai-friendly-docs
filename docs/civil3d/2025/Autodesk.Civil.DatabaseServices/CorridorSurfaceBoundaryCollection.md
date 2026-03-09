Collection of corridor surface boundary (CorridorSurfaceBoundary) objects.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]\
    Autodesk.Civil.DatabaseServicesCorridorSurfaceBoundaryCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class CorridorSurfaceBoundaryCollection : [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>],
	IEnumerable<CorridorSurfaceBoundary>
```

#### VB

```
Public NotInheritable Class CorridorSurfaceBoundaryCollection
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
	Implements IEnumerable(Of CorridorSurfaceBoundary)
```

#### C++

```
public ref class CorridorSurfaceBoundaryCollection sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>],
	IEnumerable<CorridorSurfaceBoundary^>
```

The CorridorSurfaceBoundaryCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [CorridorId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/cef7f404-88c5-0dd2-5dc7-485bd51fa56e.htm) | Gets the ID of the parent Corridor. |
|  | [Count](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6eabefd5-6992-07ca-652a-d12082667b42.htm) | Gets the number of CorridorSurfaceBoundary objects in the collection. |
|  | [ItemInt32](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/8f40c754-2ce2-c207-f0af-91b8556e6a28.htm) |  |
|  | [ItemString](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ef1e3f6d-08a0-3d27-7966-74b39905dab2.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Add(String)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/591dcc83-8e20-c19b-4640-657e7a4c064a.htm) | Adds an empty outside boundary with the given boundary name. |
|  | [Add(String, ObjectId)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/21f95e64-e08e-f0d2-292b-1413d0f1946c.htm) | Adds an outside boundary with the given boundary name and polyline. |
|  | [Add(String, Point3dCollection)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b93a069e-4d75-5efc-c8f2-5f78bfdec7b5.htm) | Adds an outside boundary with the given boundary name and polygon points. |
|  | [Add(String, String)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/d26f7737-f3b7-4941-5970-65e955df1dfb.htm) | Adds an outside boundary with the given boundary name and feature line code. |
|  | [AddCorridorExtentsBoundary](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/297e7bfd-fc1e-d74b-a71f-5a69b4defb5a.htm) | Adds corridor extents as outer boundary with the given boundary name. |
|  | [BoundaryNames](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/7b5df4b0-ad7c-89d5-3e4c-a6ff79cdb1ae.htm) | Gets an array of boundary names. |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/4470d1d6-faf3-8c01-23e2-8cb4949651c9.htm) | Implements the method declared in the IEnumerable<T> interface. This method return an enumerator which can be use to enumerate this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/806ca848-e851-c373-6fb5-931f6225d490.htm) | Implements the method declared in the IEnumerable interface. This method return an enumerator which can be used to enumerate this collection. |
|  | [Remove(CorridorSurfaceBoundary)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/122a2f6c-12f7-9e26-53c3-9dd1bfd1a758.htm) | Removes the given CorridorSurfaceBoundary object. |
|  | [Remove(String)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/98b7e187-b09c-7386-ab8b-dfb2959f417c.htm) | Removes a CorridorSurfaceBoundary object with the given name. |
|  | [RemoveAt](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f3d31986-aab1-b7d4-be08-f10ae38c24e4.htm) | Removes a CorridorSurfaceBoundary object by index. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
