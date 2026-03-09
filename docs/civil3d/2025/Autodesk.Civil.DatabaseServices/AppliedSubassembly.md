An AppliedSubassemby object. An AppliedSubassembly is a series of points, links, and shapes that make up part of an AppliedAssembly (corridor cross section).

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]\
    Autodesk.Civil.DatabaseServicesAppliedSubassembly\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class AppliedSubassembly : [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
```

#### VB

```
Public NotInheritable Class AppliedSubassembly
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
```

#### C++

```
public ref class AppliedSubassembly sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
```

The AppliedSubassembly type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [BaselineHookedTo](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/e2f2b812-56a8-b262-5ffd-6b25f8748c71.htm) | Gets the hooked Baseline. |
|  | [CorridorId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/4a261a9b-7c5e-4ccb-4ced-4252f5415645.htm) | Gets the ID of the parent Corridor object. |
|  | [Links](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/8af83c93-15d5-ed21-0c29-44c36afadf43.htm) | Gets the collection of CalculatedLinks in this AppliedSubssembly. |
|  | [OriginStationOffsetElevationToBaseline](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/4ee88a41-a5e9-e024-abda-7697cea95198.htm) | Gets the origin SOE coordinate to Baseline. |
|  | [Parameters](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/032cb7fc-51e2-8394-4836-ce5d81d1ed9f.htm) | Gets the parameter collection. |
|  | [Points](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/7c4dc731-1575-57ec-12fe-0dcdff31b4a1.htm) | Gets the collection of CalculatedPoints in this AppliedSubssembly. |
|  | [Shapes](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a15a159d-0596-7436-44d8-c4816ffe2e04.htm) | Gets the collection of CalculatedShapes in this AppliedSubssembly. |
|  | [SubassemblyId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/73e0a3e2-7ed9-4f61-b4fc-c153d75806f1.htm) | Gets the ID of this AppliedSubassembly. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Contains](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/0facd191-a601-6042-e4bb-d9ce6a5dd4d1.htm) | Check if the parameter exists by specified key name. |
|  | [GetParameterT](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/c4cf2c95-c2a1-21fb-8097-234082e259e9.htm) | Gets the parameter by specified key name. |

## Remarks

An AppliedSubassembly is an instance of a subassembly template within a specific applied assembly.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
