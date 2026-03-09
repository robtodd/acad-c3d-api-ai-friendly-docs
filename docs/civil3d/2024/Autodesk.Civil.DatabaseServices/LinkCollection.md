A collection of Link objects.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbEntity>]\
    Autodesk.Civil.DatabaseServicesLinkCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class LinkCollection : [T:Autodesk.Civil.CivilWrapper<AeccDbEntity>],
	IEnumerable<Link>
```

#### VB

```
Public NotInheritable Class LinkCollection
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbEntity>]
	Implements IEnumerable(Of Link)
```

#### C++

```
public ref class LinkCollection sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbEntity>],
	IEnumerable<Link^>
```

The LinkCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Count](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/4ed24bba-6451-d891-7d74-4ec42b699eae.htm) | Gets the number of links in the collection. |
|  | [Item](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/3bd6bfb9-65a7-41d6-2be1-934f9f31e62a.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Add(IPoint, String)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/1a799586-d890-f69e-e373-b16016c04de5.htm) | Add a link using the default Normal display mode. |
|  | [Add(IPoint, String)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/4e2b0ece-0dae-1fb4-d76e-f7a73ad1e191.htm) | Add a link using the default Normal display mode. |
|  | [Add(IPoint, IPoint, String)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/9160da1f-a782-dc7c-a6da-d2cbbae08807.htm) | Add a link. A link is defined by 2 points in most cases, using the default Normal display mode. |
|  | [Add(IPoint, IPoint, String)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/417a88a8-c84f-178a-30bf-fd2e1ea1a054.htm) | Add a link. In most cases using the default Normal display mode., a link is defined by 2 points . |
|  | [Add(IPoint, String, CorridorLinkDisplay)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/6b875d13-7dbb-af0b-289d-5fc81148727b.htm) | Add a link. |
|  | [Add(IPoint, String, CorridorLinkDisplay)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/4fb7d81f-c48e-5b1b-4641-367e719db854.htm) | Add a link. |
|  | [Add(IPoint, IPoint, String, CorridorLinkDisplay)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/041a72a9-8521-26d9-8510-f3efc67c33bc.htm) | Add a link. In most cases, a link is defined by 2 points. |
|  | [Add(IPoint, IPoint, String, CorridorLinkDisplay)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/360a68c6-a0fd-31fd-54f8-3c583be5e747.htm) | Add a link. In most cases, a link is defined by 2 points. |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/d5065c21-58ea-a29f-ec01-02ca925cc7ec.htm) | Implements the method declared in the IEnumerable<T> interface. This method return an enumerator which can be use to enumerate this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/3796a7d4-002d-afc8-3209-af3c89be5424.htm) | Implements the method declared in the IEnumerable interface. This method return an enumerator which can be used to enumerate this collection. |
|  | [Remove(Int32)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/b93bcbc4-d31d-8abc-1893-9eb8641a540b.htm) | Removes a link from the collection. |
|  | [Remove(Link)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/878a0011-d3e1-7f22-3b2d-0634eb5f5306.htm) | Removes a link from the collection. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
