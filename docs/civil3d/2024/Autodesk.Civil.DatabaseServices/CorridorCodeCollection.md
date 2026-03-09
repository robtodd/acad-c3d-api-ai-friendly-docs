A collection of strings containing corridor codes. A code is used to identify common calculated points in applied assemblies in a corridor. For example, a code can be used to identify the inside upper edge of a sidewalk in each assembly. Points that share a particular code can be connected to form feature lines (FeatureLine).

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]\
    Autodesk.Civil.DatabaseServicesCorridorCodeCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class CorridorCodeCollection : [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>],
	IEnumerable<string>
```

#### VB

```
Public NotInheritable Class CorridorCodeCollection
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
	Implements IEnumerable(Of String)
```

#### C++

```
public ref class CorridorCodeCollection sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>],
	IEnumerable<String^>
```

The CorridorCodeCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [CorridorId](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/1e1081fc-bfb7-20a1-4f54-13e368b7c5d7.htm) | Gets the ObjectId of the parent Corridor. |
|  | [Count](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ee702269-a538-82b3-9cc5-235b2324e2dd.htm) | Gets the number of Corridor code strings in the collection. |
|  | [Item](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/3ad6739b-ebd7-1eaf-14b5-6add1c82ce91.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Add](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/398a5a70-55ce-2d2e-ea44-19a9efa4d7ba.htm) | Adds a new code to the collection. |
|  | [Clear](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/3f0ddc16-1f35-2a00-f561-e178833159e7.htm) | Removes all code from the collection. |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/feef082a-8f89-1327-1d1a-02c1a493ee52.htm) | Implements the method declare in IEnumerable<T> interface. This method return an enumertor which can be use to enumerate this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/c83ab5f5-ec82-3ae8-72ac-e662625cd4c0.htm) | Implements the method declare in IEnumerable interface. This method return an enumertor which can be use to enumerate this collection. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
