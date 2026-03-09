The collection of SectionViewGroup in SampleLineGroup.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesSectionViewGroupCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public class SectionViewGroupCollection : IEnumerable<SectionViewGroup>
```

#### VB

```
Public Class SectionViewGroupCollection
	Implements IEnumerable(Of SectionViewGroup)
```

#### C++

```
public ref class SectionViewGroupCollection : IEnumerable<SectionViewGroup^>
```

The SectionViewGroupCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Count](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/1ee4ed6b-8873-ae9a-5e57-37f20ee34e30.htm) | Gets the number of SectionViewGroup objects in the collection. |
|  | [Item](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/64bb2b8f-7cce-bee1-cf66-64f84404562a.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Add(Point3d)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/e8451ee8-d107-e66e-7a50-e52c99cf26dd.htm) | Add a SectionViewGroup which will create multiple SectionViews for each SampleLine in SampleLineGroup. |
|  | [Add(Point3d, Double, Double, SectionViewGroupCreationRangeOptions, SectionViewGroupCreationPlacementOptions)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/66e1b6c0-0db5-7869-955b-433021a57053.htm) | Add a SectionViewGroup which will create multiple SectionViews within specified station range in Alignment. |
|  | [Add(Point3d, Double, Double, SectionViewGroupCreationRangeOptions, SectionViewGroupCreationPlacementOptions, SectionDisplayOptionCollection, ObjectId, ObjectId)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/43e05f11-5dcf-5445-fdfb-59235cc89a6a.htm) | Add a SectionViewGroup which will create multiple SectionViews within specified station range in Alignment. |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/2248167a-65cf-d32a-83db-41c536dcd956.htm) | Implement the method declare in IEnumerable<T> interface. This method return an enumerator which can be use to enumerate this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/47ed4931-3152-cecc-5aff-fdb5f7da0c48.htm) | Implement the method declare in IEnumerable interface. This method return an enumerator which can be use to enumerate this collection. |
|  | [Remove](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/7f912688-3dc2-b238-b7c9-9396cb5bfba1.htm) | Removes a SectionViewGroup from the collection. |
|  | [RemoveAt](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/d1719a5f-7735-98b7-de8f-a0acf2f0eeca.htm) | Removes a SectionViewGroup specified by index from the collection. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
