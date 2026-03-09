The ProfileCriteria collection class represents the collection of all criteria in the hatch area. Criteria define the profiles that set the upper and lower boundaries of the hatch area.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbGraphProfile>]\
    Autodesk.Civil.DatabaseServicesProfileCriteriaCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class ProfileCriteriaCollection : [T:Autodesk.Civil.CivilWrapper<AeccDbGraphProfile>],
	IEnumerable<ProfileCriteria>
```

#### VB

```
Public NotInheritable Class ProfileCriteriaCollection
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbGraphProfile>]
	Implements IEnumerable(Of ProfileCriteria)
```

#### C++

```
public ref class ProfileCriteriaCollection sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbGraphProfile>],
	IEnumerable<ProfileCriteria^>
```

The ProfileCriteriaCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Count](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0474b857-2302-3f3b-b227-e718b2a48384.htm) | Gets the number of ProfileCriteria objects in the collection. |
|  | [Item](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/889b6aa2-cdbc-64ec-f4f5-debdca4cd5d6.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Add](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7d86b788-b7e5-18b5-2479-469f766e1e0d.htm) | Adds an Autodesk.Civil.DatabaseServices.ProfileCriteria to the collection. |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/627692d0-a908-2e6c-aba3-8cde5519c97a.htm) | Implements the method declared in the IEnumerable interface. This method returns an enumerator for this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0a314ecb-c55d-aed3-ec81-9b57d88c1fd4.htm) | Implements the method declared in the IEnumerable interface. This method returns an enumerator for this collection. |
|  | [RemoveAt](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7c3cffae-8d4f-464d-d03e-f8612c6561d8.htm) | Removes an Autodesk.Civil.DatabaseServices.ProfileCriteria from the collection. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
