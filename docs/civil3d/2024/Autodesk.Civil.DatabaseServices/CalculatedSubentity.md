Parent class for the CalculatedShape, CalculatedLink and CalculatedPoint interfaces.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]\
    Autodesk.Civil.DatabaseServicesCalculatedSubentity\
      [Autodesk.Civil.DatabaseServicesCalculatedLink](CalculatedLink.md)\
      [Autodesk.Civil.DatabaseServicesCalculatedPoint](CalculatedPoint.md)\
      [Autodesk.Civil.DatabaseServicesCalculatedShape](CalculatedShape.md)\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public abstract class CalculatedSubentity : [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
```

#### VB

```
Public MustInherit Class CalculatedSubentity
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
```

#### C++

```
public ref class CalculatedSubentity abstract : public [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
```

The CalculatedSubentity type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [CorridorCodes](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/41c9f4e4-6eec-a352-ac01-289ecf7b97df.htm) | Gets the collection of CorridorCode objects. |
|  | [CorridorId](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/169bf8c9-5a58-a49e-c8e2-89a00de46e6e.htm) | Gets the ObjectId of the parent Corridor. |
|  | [SubassemblyBelongedTo](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/07e2835a-286b-bd47-3a82-32f9de9de750.htm) | Gets the AppliedSubassembly this calculated subentity belongs to. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
