The Corridor code collection class. The wrapped object could be AeccDbRoadwayState or AeccDbSubassembly.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbEntity>]\
    Autodesk.Civil.DatabaseServicesCodeCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class CodeCollection : [T:Autodesk.Civil.CivilWrapper<AeccDbEntity>],
	IEnumerable<string>
```

#### VB

```
Public NotInheritable Class CodeCollection
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbEntity>]
	Implements IEnumerable(Of String)
```

#### C++

```
public ref class CodeCollection sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbEntity>],
	IEnumerable<String^>
```

The CodeCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Count](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/56be8eb9-1081-47f3-8e20-dd249acef40b.htm) | Gets the count of codes in the collection |
|  | [Item](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/33ea2e46-1feb-1ee1-f602-c2c7bef9361d.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Add(String)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f33ae48a-cf6f-2d2a-d81f-0ae98a2f05f2.htm) | Adds a new code to the collection. |
|  | [Add(String)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/00dae64d-1a4e-4530-d143-790678018904.htm) | Adds new codes to the collection. |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2dedab33-2145-5b9d-7b05-cd4ee0e230e3.htm) | Implement the method declare in IEnumerable<T> interface. This method return an enumerator which can be use to enumerate this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/70b6ee94-7cad-8944-a728-021ec219c937.htm) | Implement the method declare in IEnumerable interface. This method return an enumerator which can be use to enumerate this collection. |
|  | [Remove](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/587db3a4-56b1-106e-ff80-bf625e454adc.htm) | Remove the code from collection. |
|  | [TryAdd(String)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/8fd6d569-e521-811b-3f1e-782bc2ead1d7.htm) | Adds a new code to the collection. |
|  | [TryAdd(String)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/3a3d37e8-add3-cf8a-d2fd-0dccc6ba235c.htm) | Adds new codes to the collection. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
