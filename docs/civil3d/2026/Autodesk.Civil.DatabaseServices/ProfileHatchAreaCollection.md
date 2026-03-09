The ProfileHatchAreaCollection class represents the collection of all hatch area definitions in the ProfileView. A ProfileHatchArea defines the appearance of cut or fill areas in a ProfileView.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbGraphProfile>]\
    Autodesk.Civil.DatabaseServicesProfileHatchAreaCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class ProfileHatchAreaCollection : [T:Autodesk.Civil.CivilWrapper<AeccDbGraphProfile>],
	IEnumerable<ProfileHatchArea>
```

#### VB

```
Public NotInheritable Class ProfileHatchAreaCollection
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbGraphProfile>]
	Implements IEnumerable(Of ProfileHatchArea)
```

#### C++

```
public ref class ProfileHatchAreaCollection sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbGraphProfile>],
	IEnumerable<ProfileHatchArea^>
```

The ProfileHatchAreaCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Count](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/587a7774-0d3c-704f-7aca-c8e06f95758b.htm) | Gets the number of ProfileHatchArea objects in the collection. |
|  | [ItemInt32](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/79a2a29f-72c1-0031-fd72-2326d49769c1.htm) |  |
|  | [ItemString](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5c26200a-55de-07a6-a2b2-498fac8b3022.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Add](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3ef2d90c-5b5d-315c-71d0-cba91bc1f27c.htm) | Adds an Autodesk.Civil.DatabaseServices.ProfileHatchArea to the collection. |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/67dbc1a0-e373-cff3-878d-abf26307cb65.htm) | Implements the method declared in the IEnumerable interface. This method returns an enumerator for this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2ffed07a-9020-c6c9-1ce3-e711e92ad2aa.htm) | Implements the method declared in the IEnumerable interface. This method returns an enumerator for this collection. |
|  | [Remove](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c818975e-84b6-f6b1-0a3c-db9112c36cae.htm) | Removes an Autodesk.Civil.DatabaseServices.ProfileHatchArea by the hatch area name from the collection. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
