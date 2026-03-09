Represents an AppliedAssembly object. An AppliedAssembly is a cross section of an existing corridor.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]\
    Autodesk.Civil.DatabaseServicesAppliedAssembly\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class AppliedAssembly : [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
```

#### VB

```
Public NotInheritable Class AppliedAssembly
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
```

#### C++

```
public ref class AppliedAssembly sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
```

The AppliedAssembly type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [AdjustedElevation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ff600fdf-7681-5469-5cae-59fa2491a551.htm) | Gets adjusted vertical alignment elevation. |
|  | [AssemblyId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1aef7bdd-aef9-faa5-8cc4-8856e1c1be8d.htm) | Gets the ID of this AppliedAssembly. |
|  | [CorridorId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6ae21b57-ab97-67e4-abc1-e88c19df0811.htm) | Gets the parent Corridor Id. |
|  | [Links](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/056231ec-c57c-d615-0a8e-d8bc974e5329.htm) | Gets the collection of CalculatedLinks in this AppliedAssembly. |
|  | [LinksByCode](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/89945de9-6379-4eb1-8c5a-24e4e72090ea.htm) | **Obsolete.**  Gets the collection of CalculatedLinks in this AppliedAssembly that have a particular code. |
|  | [Points](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/d0062f26-d892-5f6b-b55e-203c64775063.htm) | Gets the collection of CalculatedPoints in this AppliedAssembly. |
|  | [PointsByCode](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/3e211dae-77fb-5433-06a3-7a3a1ab4b508.htm) | **Obsolete.**  Gets the collection of CalculatedPoints in this AppliedAssembly that have a particular code. |
|  | [Shapes](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/9ba8c136-a548-8d7a-41f5-292137c5d3f2.htm) | Gets the collection of CalculatedShapes in this AppliedAssembly. |
|  | [ShapesByCode](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/96565796-12ff-7fbb-56d2-480f0d34eae7.htm) | **Obsolete.**  Gets the collection of CalculatedShapes in this AppliedAssembly that have a particular code. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [GetAppliedSubassemblies](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/bc6cd50e-fab7-4b60-544f-1f7bab6afdce.htm) | Gets the collection of AppliedAssemblies in this AppliedAssembly. |
|  | [GetLinksByCode](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ff19698c-ef38-846c-9dfa-da89a47691b0.htm) | Gets the collection of CalculatedLinks in this AppliedAssembly that have a particular code. |
|  | [GetPointsByCode](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6b4838d9-a5a4-9f3b-8af0-c2f163319b19.htm) | Gets the collection of CalculatedPoints in this AppliedAssembly that have a particular code. |
|  | [GetShapesByCode](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/65754f3d-dcc0-2f30-184f-a9fe5a3c2cf7.htm) | Gets the collection of CalculatedShapes in this AppliedAssembly that have a particular code. |

## Remarks

An applied assembly is an instance of an assembly template attached to a specific station along a corridor.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
