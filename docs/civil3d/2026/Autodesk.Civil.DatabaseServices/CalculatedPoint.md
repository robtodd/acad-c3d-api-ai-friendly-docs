A CalculatedPoint is the basic component that defines the stucture of an AppliedSubassembly.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]\
    [Autodesk.Civil.DatabaseServicesCalculatedSubentity](CalculatedSubentity.md)\
      Autodesk.Civil.DatabaseServicesCalculatedPoint\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class CalculatedPoint : CalculatedSubentity
```

#### VB

```
Public NotInheritable Class CalculatedPoint
	Inherits CalculatedSubentity
```

#### C++

```
public ref class CalculatedPoint sealed : public CalculatedSubentity
```

The CalculatedPoint type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [CorridorCodes](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c5c7b623-ff3a-70ce-a5f0-27a6a101bd52.htm) | Gets the collection of codes associated with the CalculatedPoint.  (Overrides [CalculatedSubentityCorridorCodes](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/41c9f4e4-6eec-a352-ac01-289ecf7b97df.htm)) |
|  | [CorridorId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/169bf8c9-5a58-a49e-c8e2-89a00de46e6e.htm) | Gets the ObjectId of the parent Corridor.  (Inherited from [CalculatedSubentity](CalculatedSubentity.md)) |
|  | [NormalToBaseline](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4ec58e2e-0293-ebe0-3d4d-ea4cb93b4026.htm) | Gets the normal to baseline vector. |
|  | [NormalToSubassembly](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cca9f731-38bf-b8db-eaaf-89f587070863.htm) | Gets the normal to subassembly vector. |
|  | [StationOffsetElevationToBaseline](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/50983351-b7f2-0796-3950-d58b424ef7ac.htm) | Gets the Station (X), offset to baseline (Y) and elevation from baseline (Z) for the point. |
|  | [StationOffsetElevationToSubassembly](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5678375d-88c1-d84b-8aba-f7252ce79faf.htm) | Gets the Station (X), offset to subassembly (Y) and elevation from subassembly (Z) for the point. |
|  | [SubassemblyBelongedTo](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/07e2835a-286b-bd47-3a82-32f9de9de750.htm) | Gets the AppliedSubassembly this calculated subentity belongs to.  (Inherited from [CalculatedSubentity](CalculatedSubentity.md)) |
|  | [XYZ](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/440cda0c-3c51-fbfa-06e9-7a04da9e18f7.htm) | Get the world coordinates for the point |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
