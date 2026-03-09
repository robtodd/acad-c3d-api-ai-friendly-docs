A CalculatedShape is defined from links and defines a closed region that represents
materials used in a corridor model.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]\
    [Autodesk.Civil.DatabaseServicesCalculatedSubentity](CalculatedSubentity.md)\
      Autodesk.Civil.DatabaseServicesCalculatedShape\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class CalculatedShape : CalculatedSubentity
```

#### VB

```
Public NotInheritable Class CalculatedShape
	Inherits CalculatedSubentity
```

#### C++

```
public ref class CalculatedShape sealed : public CalculatedSubentity
```

The CalculatedShape type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Area](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/44ce4339-5bb3-047e-91f3-2c745f09c7db.htm) | Gets the area of the CalculatedShape. |
|  | [CalculatedLinks](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/74c814ec-91c9-35e3-7f1f-e0f9afd20772.htm) | Gets the collection of links that make up the CalculatedShape. |
|  | [CorridorCodes](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/d0502c96-1af5-6b17-0027-f6c75c188c6b.htm) | Gets the collection of codes associated with the CalculatedShape.  (Overrides [CalculatedSubentityCorridorCodes](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/41c9f4e4-6eec-a352-ac01-289ecf7b97df.htm)) |
|  | [CorridorId](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/169bf8c9-5a58-a49e-c8e2-89a00de46e6e.htm) | Gets the ObjectId of the parent Corridor.  (Inherited from [CalculatedSubentity](CalculatedSubentity.md)) |
|  | [SubassemblyBelongedTo](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/07e2835a-286b-bd47-3a82-32f9de9de750.htm) | Gets the AppliedSubassembly this calculated subentity belongs to.  (Inherited from [CalculatedSubentity](CalculatedSubentity.md)) |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
