The base class for graphic override.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbGraph>]\
    Autodesk.Civil.DatabaseServicesGraphOverride\
      [More](#fullInheritance)\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public abstract class GraphOverride : [T:Autodesk.Civil.CivilWrapper<AeccDbGraph>]
```

#### VB

```
Public MustInherit Class GraphOverride
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbGraph>]
```

#### C++

```
public ref class GraphOverride abstract : public [T:Autodesk.Civil.CivilWrapper<AeccDbGraph>]
```

The GraphOverride type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Draw](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/93866e8b-48aa-c35d-a64e-dbda9a28b14b.htm) | Gets or sets whether this entity will be drawn in the graph. |
|  | [OverrideStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/686ee7af-4fa3-5faf-5b91-9b62fb9c9554.htm) | Gets or sets the override style of the entity. |
|  | [OverrideStyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5dafe05e-2c18-5ee0-efcd-08c27aca1260.htm) | Gets or sets the override style of the entity. |
|  | [UseOverrideStyle](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6f37bf64-736f-a050-7f0c-20dd913df2a5.htm) | Gets or sets whether to override style for the display of the entity. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbGraph>]\
    Autodesk.Civil.DatabaseServicesGraphOverride\
      [Autodesk.Civil.DatabaseServicesPipeOverride](PipeOverride.md)\
      [Autodesk.Civil.DatabaseServicesPressureAppurtenanceOverride](PressureAppurtenanceOverride.md)\
      [Autodesk.Civil.DatabaseServicesPressureFittingOverride](PressureFittingOverride.md)\
      [Autodesk.Civil.DatabaseServicesPressurePipeOverride](PressurePipeOverride.md)\
      [Autodesk.Civil.DatabaseServicesProfileOverride](ProfileOverride.md)\
      [Autodesk.Civil.DatabaseServicesSectionOverride](SectionOverride.md)\
      [Autodesk.Civil.DatabaseServicesStructureOverride](StructureOverride.md)\
