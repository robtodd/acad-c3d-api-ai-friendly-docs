This class encapsulates a collction of point groups in the current drawing.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesPointGroupCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public class PointGroupCollection : IEnumerable<ObjectId>
```

#### VB

```
Public Class PointGroupCollection
	Implements IEnumerable(Of ObjectId)
```

#### C++

```
public ref class PointGroupCollection : IEnumerable<ObjectId>
```

The PointGroupCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [AllPointsPointGroupId](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/b1ae6abd-dbd8-bc7c-f797-9308d929bb58.htm) | Gets the ObjectId of the "\_All Points" PointGroup. |
|  | [Count](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/d3dab505-a6dc-abd1-a7ed-e12216d764c3.htm) | Gets the number of PointGroup objects in the collection. |
|  | [DrawOrder](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f75bb49e-8121-e147-f95c-1bd9f0ad87ae.htm) | Gets or sets the draw priority collection for the PointGroups. |
|  | [ItemInt32](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/0874dccc-5c5b-154b-c6fb-a303a5e8cdb5.htm) |  |
|  | [ItemString](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/1f75636d-0609-7f22-847d-3b5cdb9c6d6b.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Add](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/450628d7-9b17-586d-b877-e67d50447dd9.htm) | Adds a new PointGroup with a given name. |
|  | [Contains(ObjectId)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/b114c99f-3ed2-8a03-604c-30b6c63cae05.htm) | Gets whether the collection contains a PointGroup with the given ObjectId. |
|  | [Contains(String)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/4e291242-8450-1a42-1c0a-181c18511f7b.htm) | Gets whether the collection contains a PointGroup with the given name. |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/eee49429-b213-a5a9-9dd4-9bf2a575331d.htm) | Implements the method declared in the IEnumerable<T> interface. This method returns an enumerator that can be use to enumerate this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/da3829ec-1a39-97a5-83b9-d6ad6c6dfe3b.htm) | Implement the method declared in the IEnumerable interface. This method returns an enumerator that can be use to enumerate this collection. |
|  | [GetOutOfDatePointGroupIds](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/37e8c182-7b55-8d16-d5c3-bfdfbab46e29.htm) | Gets an ObjectIdCollection that contains all the PointGroups that are out of date. |
|  | [GetPointGroups](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/b3f202ef-4170-f551-81ee-91ba7e82fdc0.htm) | Gets the collection of all PointGroups in the specified database. |
|  | [Remove(ObjectId)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/91b94ed4-560b-3e39-ac4c-248caf8df7a7.htm) | Removes a PointGroup by ObjectId. |
|  | [Remove(String)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/4db0be7d-1d97-f373-17cb-5b12cce6d50f.htm) | Removes a PointGroup by name. |
|  | [RemoveAt](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/fbd68698-4be9-d1cb-3a78-ab4db7875b2a.htm) | Removes a PointGroup by index. |
|  | [UpdateAllPointGroups](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/bd7ca311-6604-63d2-cac4-231fa86e6f8a.htm) | Updates all the PointGroups in the current collection. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
