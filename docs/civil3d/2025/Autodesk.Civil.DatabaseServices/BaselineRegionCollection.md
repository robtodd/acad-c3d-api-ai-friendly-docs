A collection of baseline region (BaselineRegion) objects.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]\
    Autodesk.Civil.DatabaseServicesBaselineRegionCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class BaselineRegionCollection : [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>],
	IEnumerable<BaselineRegion>
```

#### VB

```
Public NotInheritable Class BaselineRegionCollection
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
	Implements IEnumerable(Of BaselineRegion)
```

#### C++

```
public ref class BaselineRegionCollection sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>],
	IEnumerable<BaselineRegion^>
```

The BaselineRegionCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [CorridorId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/4d688c96-28ac-5300-0113-03a597a0e27c.htm) | Gets the ObjectId of the parent Corridor. |
|  | [Count](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/76275b72-28fd-1496-4d2d-9cde8d0b3378.htm) | Gets the number of FeatureLines BaselineRegion in the collection. |
|  | [ItemGuid](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/7651a578-7f59-9c81-0862-2ae21e63cd5b.htm) |  |
|  | [ItemInt32](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/81ef2f55-4c39-8500-a42d-c07faaea6689.htm) |  |
|  | [ItemString](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/c14916a2-ca00-8449-bc9d-c633c020a1fc.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Add(String, ObjectId)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/aa36edb1-121a-6d7b-2b1d-4d8602082495.htm) | Adds a region with the given region name and assembly after the last region. |
|  | [Add(String, String)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b775be7a-ed00-4fca-2df1-97cb3a6a56c6.htm) | Adds a region with the given region name and assembly after the last region. |
|  | [Add(String, ObjectId, Double, Double)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f4e45099-5f75-dea1-5666-97dd1f79f35f.htm) | Adds a region at the specified start and end station with the given name and assembly. |
|  | [Add(String, String, Double, Double)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a7dbec31-f480-e459-466b-200b9c7beccb.htm) | Adds a region at the specified start and end station with the given name and assembly. |
|  | [AddRegion(String, ObjectId)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/47f429fb-d856-8f30-b66b-b351b98484b6.htm) | **Obsolete.**  Creates a region with the given region name and the assembly object id. |
|  | [AddRegion(String, String)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/3449def7-4dc5-fb09-ba60-2223efeb49ac.htm) | **Obsolete.**  Creates a region with the given name. |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/dbb90928-bcc1-85aa-cd01-8f4031f23244.htm) | Implement the method declare in IEnumerable<T> interface. This method return an enumertor which can be use to enumerate this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/496ef270-1975-5df9-57e7-0d28258dabb0.htm) | Implement the method declare in IEnumerable interface. This method return an enumertor which can be use to enumerate this collection. |
|  | [IndexOf](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/7393a2ad-893f-1c36-ea40-cb5ea53079de.htm) | Gets the specified region index in the collection. |
|  | [Remove(BaselineRegion)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/208cf622-b1fa-cdd5-d242-54a265298790.htm) | Removes the given region. |
|  | [Remove(String)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/667d6c0f-ec55-e3f1-b6e3-a4aec14cb28b.htm) | Removes a Region with the given region name. |
|  | [RemoveAt](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/e6b35727-4c90-65a8-58e7-3a789682a541.htm) | Removes a Region by index. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
