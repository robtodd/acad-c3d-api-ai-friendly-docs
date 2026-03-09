A segment of a baseline, specified by alignment stations for the start and end point. In a corridor, each baseline region uses a single assembly type.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]\
    Autodesk.Civil.DatabaseServicesBaselineRegion\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class BaselineRegion : [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
```

#### VB

```
Public NotInheritable Class BaselineRegion
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
```

#### C++

```
public ref class BaselineRegion sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
```

The BaselineRegion type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [AppliedAssemblies](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7afa33e6-fd0a-c267-5f99-9510563bf2b9.htm) | Gets the collection of AppliedAssembly objects associated with this BaselineRegion. |
|  | [AppliedAssemblySetting](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/53e7c964-6c1c-894c-8246-5779dc0a24d8.htm) | Gets the information of the way to apply assembly. |
|  | [AssemblyId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d1188659-1881-c11f-6797-fb2573f7ae2a.htm) | Gets or sets the ObjectId of the Assembly associated with this BaselineRegion. |
|  | [CorridorId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/565408d9-9046-58ab-6860-2149c0e9238d.htm) | Gets the ObjectId of the Corridor this BaselineRegion is associated with. |
|  | [EndStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e95a63ac-aeb2-b541-44c6-4892459b3305.htm) | Gets or sets the number of the end station for this BaselineRegion. |
|  | [IsProcessed](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/015b0789-7293-0b1f-b6a9-1b3731deb41b.htm) | **Obsolete.** Gets whether this BaselineRegion is processed. |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3b342fe6-8bde-3dbb-c625-d7a1f3554b21.htm) | Gets or sets the name of the BaselineRegion. |
|  | [NeedsProcessing](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bd8fb159-c2ae-f5f8-c0bb-64c08611ec27.htm) | Gets or sets whether this BaselineRegion is built during corridor rebuild. |
|  | [OffsetBaselines](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7a436daa-8d35-ca91-ef3f-1a885dd495d7.htm) | Gets the collection of OffsetBaseline objects associated with this BaselineRegion. |
|  | [RegionGUID](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fceca923-c967-0840-3657-7f8130699c78.htm) | Gets the GUID of BaselineRegion object. |
|  | [StartStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a2581715-9692-849e-7322-e3a4da385cf4.htm) | Gets or sets the number of the start station for this BaselineRegion. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [AdditionalStations](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6fa34a92-b74a-45d4-b54c-8ccc6f4712e3.htm) |  |
|  | [AddStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6958df1a-ce30-7285-d3d2-8816079025bb.htm) | Adds a station to the BaselineRegion. |
|  | [ClearAdditionalStations](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/577853f0-8ad6-6598-8940-51dc570bdfb0.htm) |  |
|  | [DeleteStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b217c818-33a3-2e09-75b8-8e3cfb56a54c.htm) | Removes a station from the BaselineRegion. |
|  | [ExportSolids(ExportCorridorSolidsParams, Database)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/581279f9-08dd-df5d-e2c5-45deabd45ae7.htm) | Export solids from a specified range in the corridor region and save to target database. |
|  | [ExportSolids(ExportCorridorSolidsParams, Double, Double, Database)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0d59d694-c23b-5b0c-c8a2-c1ebd5edb854.htm) | Export solids from a specified range in the corridor region and save to target database. |
|  | [GetOverriddenStations](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2b56a1e6-ced8-26c6-fb7f-30020d3e453f.htm) | Gets the information of the overridden stations. |
|  | [GetTargets](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/005b740d-1c96-5f5e-a6a8-822cce931374.htm) | Gets the targets information. |
|  | [Match](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6a060e28-e750-3932-7faf-11ff6fd0e24a.htm) | Match the assembly, frequency parameters and target from sourceRegion. |
|  | [Merge](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b8716411-f733-f93f-1e67-69c36b598e8d.htm) | Merges the regions in the range specified by first and last region into current region. |
|  | [RemoveOverriddenStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fde85cc2-2947-68e9-b9db-d52990b25d6b.htm) | Removes a overridden station from region. |
|  | [SetTargets](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4eb490b3-440a-ad2c-fc3b-7608057a0845.htm) | Sets the target information. The pass in updatedTargets should be got from method GetTargets(). |
|  | [SortedStations](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/20500cde-9128-41e4-bba8-96753f2f6994.htm) |  |
|  | [Split](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/84367fe6-4647-bc97-ce86-5c76a6ac2bf5.htm) | Splits the baseline region. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
