This class represents a collection of AlignmentRegion objects, and it is returned by the Regions property of the OffsetAlignmentInfo object.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbAlignment>]\
    Autodesk.Civil.DatabaseServicesAlignmentRegionCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class AlignmentRegionCollection : [T:Autodesk.Civil.CivilWrapper<AeccDbAlignment>],
	IEnumerable<AlignmentRegion>
```

#### VB

```
Public NotInheritable Class AlignmentRegionCollection
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbAlignment>]
	Implements IEnumerable(Of AlignmentRegion)
```

#### C++

```
public ref class AlignmentRegionCollection sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbAlignment>],
	IEnumerable<AlignmentRegion^>
```

The AlignmentRegionCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Count](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/c9014a0f-ed14-7a78-3a75-f49e5b567131.htm) | Gets the number of AlignmentRegion objects in the collection. |
|  | [Item](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/9f5bd05d-2582-a7e6-b442-8724897e5e1e.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/10fbe3dd-ce0a-97b7-147c-af40cf9ac4c1.htm) | Implements the method declared in the IEnumerable<T> interface. This method returns an enumerator for this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/b3fc46f2-fc1d-608d-4816-b60a41553462.htm) | Implements the method declared in the IEnumerable interface. This method returns an enumerator for this collection. |
|  | [MergeToNeighborRegion](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/4d1ad39c-8366-ea1c-d825-f2a455e3e3d5.htm) | **Obsolete.**  Merges the specified region to neighbor region. |
|  | [Remove](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/76c1f8aa-e027-df72-7fb3-4c0f264a74a5.htm) | Removes an AlignmentRegion from the collection, which in turn removes the region from the Offset Alignment. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
