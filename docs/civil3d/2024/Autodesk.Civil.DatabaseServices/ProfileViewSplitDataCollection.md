The class provides a collection for the profile view split data.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbGraphProfile>]\
    Autodesk.Civil.DatabaseServicesProfileViewSplitDataCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class ProfileViewSplitDataCollection : [T:Autodesk.Civil.CivilWrapper<AeccDbGraphProfile>],
	IEnumerable<ProfileViewSplitData>
```

#### VB

```
Public NotInheritable Class ProfileViewSplitDataCollection
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbGraphProfile>]
	Implements IEnumerable(Of ProfileViewSplitData)
```

#### C++

```
public ref class ProfileViewSplitDataCollection sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbGraphProfile>],
	IEnumerable<ProfileViewSplitData^>
```

The ProfileViewSplitDataCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Count](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/5aa3a218-0c9b-7e86-f5c1-a17c233b6e23.htm) | Gets the number of ProfileViewSplitData objects in the collection. |
|  | [Item](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/d156cc0b-6376-bb2a-6312-ad42d32482ee.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Add](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/65eaf38c-3168-f985-f7d4-adc6b5d0610e.htm) | Adds a new split location. |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f221e25b-9d35-cbbf-f5f9-30215a83d005.htm) | Implements the method declared in the IEnumerable interface. This method returns an enumerator for this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/5c80e0fa-6378-7c69-21d9-85cab62506aa.htm) | Implements the method declared in the IEnumerable interface. This method returns an enumerator for this collection. |
|  | [RemoveAt](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/aec45c06-77a7-0337-3999-c3bbeb2c0cac.htm) | Removes the split location from the collection. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
