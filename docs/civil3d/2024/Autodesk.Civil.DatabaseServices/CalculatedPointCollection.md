A collection of calculated point (CalculatedPoint) objects. Calculated points are used to define applied subassemblies.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]\
    Autodesk.Civil.DatabaseServicesCalculatedPointCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class CalculatedPointCollection : [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>],
	IEnumerable<CalculatedPoint>
```

#### VB

```
Public NotInheritable Class CalculatedPointCollection
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
	Implements IEnumerable(Of CalculatedPoint)
```

#### C++

```
public ref class CalculatedPointCollection sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>],
	IEnumerable<CalculatedPoint^>
```

The CalculatedPointCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [CorridorId](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/37146e56-9868-43a0-0001-550a3e571710.htm) | Gets the ObjectId of the parent Corridor. |
|  | [Count](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/30a89787-3b77-f048-c4cc-740d30a0d869.htm) | Gets the number of CalculatedPoint objects in the collection. |
|  | [Item](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/73de7c64-24a3-f60c-9366-7b9054b3f403.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Add](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/0d61211d-2f69-e143-ae81-245092583fc5.htm) | Adds a point at the midpoint of a specified link. |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/44f53c4a-46d5-6ff5-d8b2-b8f353a03794.htm) | Implement the method declare in IEnumerable<T> interface. This method return an enumerator which can be use to enumerate this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/323c09f5-77f1-399e-cde4-6059f4320ac0.htm) | Implement the method declare in IEnumerable interface. This method return an enumerator which can be use to enumerate this collection. |
|  | [Remove](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/62772793-ff9b-efb0-4ada-a0c5e9f002de.htm) | Removes a specified point from the collection. |
|  | [RemoveAt](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/6682d3e4-aaaa-ed7a-91a6-002f0e62d8e0.htm) | Removes a point specified by index from the collection. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
