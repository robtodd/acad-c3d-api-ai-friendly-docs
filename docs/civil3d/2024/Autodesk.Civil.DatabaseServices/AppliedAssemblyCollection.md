The collection of assembly cross sections placed at intervals along corridor baselines.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]\
    Autodesk.Civil.DatabaseServicesAppliedAssemblyCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class AppliedAssemblyCollection : [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>],
	IEnumerable<AppliedAssembly>
```

#### VB

```
Public NotInheritable Class AppliedAssemblyCollection
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
	Implements IEnumerable(Of AppliedAssembly)
```

#### C++

```
public ref class AppliedAssemblyCollection sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>],
	IEnumerable<AppliedAssembly^>
```

The AppliedAssemblyCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [CorridorId](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/d200f794-3555-ee93-04ca-0bd2dd736907.htm) | Gets the ID of the parent Corridor. |
|  | [Count](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/bc4e22b9-37fb-ff19-f5be-bc70c8f1ce17.htm) | Gets the number of AppliedAssembly objects in the collection. |
|  | [Item](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/65f5ddce-be5c-4397-feb5-208baa75ad79.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/7979d047-a898-992e-f34f-95faaf5dda14.htm) | Implement the method declare in IEnumerable<T> interface. This method return an enumertor which can be use to enumerate this collection. |
|  | [GetItemAt](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/c5b4daf9-0a47-eefd-3d26-ccaf3ebef47a.htm) | Gets the AppliedAssembly object nearest the specified station. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/03aba25f-cd6d-ca2f-3b8f-1b8ddb1fde23.htm) | Implements the method declared in the IEnumerable interface. This method returns an enumerator for this collection. |
|  | [Stations](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f1dae130-f780-1004-8295-1d161211563f.htm) | Gets a list of stations in the collection. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
