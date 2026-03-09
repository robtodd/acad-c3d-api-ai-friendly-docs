A collection of StationEquation objects.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbAlignment>]\
    Autodesk.Civil.DatabaseServicesStationEquationCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class StationEquationCollection : [T:Autodesk.Civil.CivilWrapper<AeccDbAlignment>],
	IEnumerable<StationEquation>
```

#### VB

```
Public NotInheritable Class StationEquationCollection
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbAlignment>]
	Implements IEnumerable(Of StationEquation)
```

#### C++

```
public ref class StationEquationCollection sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbAlignment>],
	IEnumerable<StationEquation^>
```

The StationEquationCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Count](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/855409e5-51a5-57dc-3091-44c814ebf347.htm) | Gets the number of StationEquation objects in the collection. |
|  | [Item](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/fe4077be-cff7-c3fb-1226-aa4a907f0c73.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Add](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/3361e363-e135-446b-4b3b-ad7fe5431e2d.htm) | Adds a station equation into the alignment. |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/53fab3dd-6522-bb38-6366-4e322b95f20e.htm) | Implement the method declare in IEnumerable<T> interface. This method return an enumerator which can be use to enumerate this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/0b92f48f-2310-9d43-620e-eba8b22f20f7.htm) | Implement the method declare in IEnumerable interface. This method return an enumerator which can be use to enumerate this collection. |
|  | [GetStationEquation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/04d3f51d-1907-4be4-4a53-2ee5e451f452.htm) | Gets the StationEquation object in the collection by raw station back. |
|  | [Remove(Double)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/284aa67e-3c7d-86a2-8f37-08a8a445f690.htm) | Removes a station equation from the collection by raw station back. |
|  | [Remove(Int32)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/c8ca9e15-0f37-d9e6-2463-2e6e44d6a76b.htm) | Removes a station equation from the collection at the given index. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
