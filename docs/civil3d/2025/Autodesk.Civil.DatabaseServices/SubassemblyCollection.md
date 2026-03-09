A collection of Subassembly objects.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AcDbDatabase>]\
    Autodesk.Civil.DatabaseServicesSubassemblyCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class SubassemblyCollection : [T:Autodesk.Civil.CivilWrapper<AcDbDatabase>],
	IEnumerable<ObjectId>
```

#### VB

```
Public NotInheritable Class SubassemblyCollection
	Inherits [T:Autodesk.Civil.CivilWrapper<AcDbDatabase>]
	Implements IEnumerable(Of ObjectId)
```

#### C++

```
public ref class SubassemblyCollection sealed : public [T:Autodesk.Civil.CivilWrapper<AcDbDatabase>],
	IEnumerable<ObjectId>
```

The SubassemblyCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Count](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/47282f1e-7f30-238a-9ee6-d6420e8a6ada.htm) | Gets the number of Subassembly objects in the collection. |
|  | [ItemInt32](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/d8a478d6-9dbd-1906-1ce0-a7bc9b5b4b22.htm) |  |
|  | [ItemString](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/28e87e06-d982-bf4e-4e7d-f0ec990c34eb.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Add](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5fa3ebe0-474a-e944-de4c-c021d9377f5c.htm) | Adds a subassembly with the specified name, entity, mid-ordinate distance and link creation option. |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b4a682ae-e760-9f5b-a557-9efa4cfac50b.htm) | Implements the method declared in the IEnumerable<T> interface. This method returns an enumerator for this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6e0acd65-0bec-3aa1-3cca-debd6d784bff.htm) | Implements the method declared in the IEnumerable interface. This method returns an enumerator for this collection. |
|  | [GetSubassemblyIdsByName](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/bf0fe9f5-5856-a6bd-ffd6-1428a4d0c674.htm) | Gets subassembly id collection by name. |
|  | [ImportSACSubassembly](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/e04bd15d-fc96-d45a-a9c1-188c5e23c75b.htm) | Import a subassembly object from a SAC PKT file. |
|  | [ImportStockSubassembly](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/648aeb2b-8729-3cc2-beb6-0a2ce6f24b80.htm) | Imports a stock Subassembly object with its class name. |
|  | [ImportSubassembly](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/fc0d705c-9dd5-68dc-b67d-f62ad0024b75.htm) | Imports a Subassembly object from an atc file specified by its itemId. |
|  | [Remove](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/0488841e-4a94-dd44-c236-1d396a663792.htm) | Removes a subassembly by given subassembly id. |
|  | [RemoveAt](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ae148f4c-99ae-a117-0e41-b738369113b7.htm) | Removes a subassembly by index. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
