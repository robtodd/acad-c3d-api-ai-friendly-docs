This class represents a collection of CANTCriticalStation objects.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesCANTCriticalStationCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class CANTCriticalStationCollection : IEnumerable<CANTCriticalStation>
```

#### VB

```
Public NotInheritable Class CANTCriticalStationCollection
	Implements IEnumerable(Of CANTCriticalStation)
```

#### C++

```
public ref class CANTCriticalStationCollection sealed : IEnumerable<CANTCriticalStation^>
```

The CANTCriticalStationCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Count](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/432ad4fd-61e2-8c0d-fa6c-40eae257d3e7.htm) | Gets the number of CANTCriticalStation objects in the collection. |
|  | [Item](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/e991dc15-4f4a-7227-eff7-f84e86b3d562.htm) |  |
|  | [ParentAlignmentId](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/0aaff62f-a9bd-5d37-763d-23f11b5bdd5d.htm) | Get the ObjectId of the parent alignment. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Add(Double, SuperelevationCriticalStationType)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/d870f9f1-d87b-05a9-43e3-303d95caf44c.htm) | **Obsolete.**  Adds a CANTCriticalStation of the specified transition type at the specified station. |
|  | [Add(Double, SuperelevationCriticalStationType, SuperelevationAttainmentRegionType)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/d780c815-2612-edaa-5521-ebdf4c3a587b.htm) | Adds a CANTCriticalStation of the specified transition type at the specified station. |
|  | [GetCriticalStationAt](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/e0162d1d-3f28-05e8-e349-f88575dbc7e0.htm) | Returns the CANTCriticalStation object at the specified station value. |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/1afe192f-9ddf-633a-be28-7544c1167067.htm) | Implements the method declared in the IEnumerable<T> interface. This method returns an enumerator for this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/166a3ddb-f594-f4ed-7785-17d5c629e682.htm) | Implements the method declared in the IEnumerable interface. This method returns an enumerator for this collection. |
|  | [IsCriticalStation](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/a6b8efdb-41af-5e79-f33f-5bdf2976368b.htm) | Returns whether there is a CANTCriticalStation at the specified station value. |
|  | [RemoveAt](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/66879654-4449-006c-d643-5c8a777b218f.htm) | Removes the CANTCriticalStation object from the collection at a specified index. |

## Remarks

The SuperelevationCriticalStation objects in the collection are sorted by the station in each curve group. When one of the CANTCriticalStation object's station value changes,
the collection sorts automactically by the station value, which means the index is not stable.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
