A calculated link is a collection of calculated points (CalculatedPoint) which are connected to form a line. Calculated shapes (CalculatedShape) are made up of calculated links.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]\
    Autodesk.Civil.DatabaseServicesCalculatedLinkCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class CalculatedLinkCollection : [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>],
	IEnumerable<CalculatedLink>
```

#### VB

```
Public NotInheritable Class CalculatedLinkCollection
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
	Implements IEnumerable(Of CalculatedLink)
```

#### C++

```
public ref class CalculatedLinkCollection sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>],
	IEnumerable<CalculatedLink^>
```

The CalculatedLinkCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [CorridorId](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/56c1d422-e0fa-4e0f-0df3-7b4cb94e85b8.htm) | Gets the ID of the parent Corridor. |
|  | [Count](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ba916dda-7249-0079-2d25-db54d69a4462.htm) | Gets the number of CalculatedLink objects in this collection. |
|  | [Item](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/96fb7c14-e844-382b-36f5-a794bcfa6fd7.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Add](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/cb4e94b4-574f-c66b-6ba6-2bf1d9ee78f4.htm) | Adds a link with two specified points. |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/7a74d56c-6d12-7020-9173-717e96b861ed.htm) | Implement the method declare in IEnumerable<T> interface. This method return an enumertor which can be use to enumerate this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/053501c8-f1ee-b0c5-c179-58847fba569d.htm) | Implement the method declare in IEnumerable interface. This method return an enumerator which can be use to enumerate this collection. |
|  | [Remove](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/4a55a280-a4bc-494b-f5b8-659769f60688.htm) | Removes a specified link from the collection. |
|  | [RemoveAt](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/96187684-a85b-c495-41f7-25acf553de5a.htm) | Removes a link specified by index from the collection. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
