The CalculatedLink class.

A CalculatedLink joins two CalculatedPoint objects, and is a component
of an AppliedSubassembly object, which in turn
makes up an AppliedAssembly object that defines the profile of a Corridor.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]\
    [Autodesk.Civil.DatabaseServicesCalculatedSubentity](CalculatedSubentity.md)\
      Autodesk.Civil.DatabaseServicesCalculatedLink\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class CalculatedLink : CalculatedSubentity
```

#### VB

```
Public NotInheritable Class CalculatedLink
	Inherits CalculatedSubentity
```

#### C++

```
public ref class CalculatedLink sealed : public CalculatedSubentity
```

The CalculatedLink type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [CalculatedPoints](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/253f5bee-c036-010b-8b9f-16f4a03d25ca.htm) | Gets the collection of CalculatedPoints associated with the CalculatedLink. |
|  | [CorridorCodes](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f8d44a67-1bf5-e200-8306-145b579ee01b.htm) | Gets the collection of codes associated with the CalculatedLink.  (Overrides [CalculatedSubentityCorridorCodes](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/41c9f4e4-6eec-a352-ac01-289ecf7b97df.htm)) |
|  | [CorridorId](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/169bf8c9-5a58-a49e-c8e2-89a00de46e6e.htm) | Gets the ObjectId of the parent Corridor.  (Inherited from [CalculatedSubentity](CalculatedSubentity.md)) |
|  | [DrawOverride](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/be0be6df-c7bf-e22b-7e49-f6413a04014e.htm) | Gets the draw override type of the CalculatedLink (CorridorLinkDrawOverride enumeration). |
|  | [SubassemblyBelongedTo](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/07e2835a-286b-bd47-3a82-32f9de9de750.htm) | Gets the AppliedSubassembly this calculated subentity belongs to.  (Inherited from [CalculatedSubentity](CalculatedSubentity.md)) |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
