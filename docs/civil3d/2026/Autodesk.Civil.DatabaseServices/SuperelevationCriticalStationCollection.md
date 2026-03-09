This class represents a collection of SuperelevationCriticalStation objects.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesSuperelevationCriticalStationCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class SuperelevationCriticalStationCollection : IEnumerable<SuperelevationCriticalStation>
```

#### VB

```
Public NotInheritable Class SuperelevationCriticalStationCollection
	Implements IEnumerable(Of SuperelevationCriticalStation)
```

#### C++

```
public ref class SuperelevationCriticalStationCollection sealed : IEnumerable<SuperelevationCriticalStation^>
```

The SuperelevationCriticalStationCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Count](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/25496562-f899-8a42-6e3f-e175e6e26984.htm) | Gets the number of SuperelevationCriticalStation objects in the collection. |
|  | [Item](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ce4142f7-e58f-06a9-7ef6-b1fe93076f8c.htm) |  |
|  | [ParentAlignmentId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3397564c-08c7-5e31-4e36-df525aa45699.htm) | Get the ObjectId of the parent alignment. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Add(Double, SuperelevationCriticalStationType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d26ff8b0-d82f-5585-dfea-4ad2514d64e2.htm) | **Obsolete.**  Adds a SuperelevationCriticalStation of the specified transition type at the specified station. |
|  | [Add(Double, SuperelevationCriticalStationType, SuperelevationAttainmentRegionType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/095b1949-6fd8-7f68-db5c-0300b6625dc4.htm) | Adds a SuperelevationCriticalStation of the specified transition type at the specified station. |
|  | [GetCriticalStationAt](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cbad9c58-b346-f99f-0297-adae6da0592a.htm) | Returns the SuperelevationCriticalStation object at the specified station value. |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f2ac3435-ce17-71e3-a174-07f705a0b4ae.htm) | Implements the method declared in the IEnumerable<T> interface. This method returns an enumerator for this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bd766e5e-7089-c843-a891-3c61c9ad3cbd.htm) | Implements the method declared in the IEnumerable interface. This method returns an enumerator for this collection. |
|  | [IsCriticalStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1a128dd4-7195-3b3f-ca00-ee872cf6984e.htm) | Returns whether there is a SuperelevationCriticalStation at the specified station value. |
|  | [RemoveAt](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/028b2bc4-73d9-6a54-160c-67f989d42f6f.htm) | Removes the SuperelevationCriticalStation object from the collection at a specified index. |

## Remarks

The SuperelevationCriticalStation objects in the collection are sorted by the station in each curve group. When one of the SuperelevationCriticalStation object's station value changes,
the collection sorts automactically by the station value, which means the index is not stable.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
