The base class for all baseline types.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]\
    Autodesk.Civil.DatabaseServicesBaseBaseline\
      [Autodesk.Civil.DatabaseServicesBaseline](Baseline.md)\
      [Autodesk.Civil.DatabaseServicesHardcodedOffsetBaseline](HardcodedOffsetBaseline.md)\
      [Autodesk.Civil.DatabaseServicesOffsetBaseline](OffsetBaseline.md)\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public abstract class BaseBaseline : [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
```

#### VB

```
Public MustInherit Class BaseBaseline
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
```

#### C++

```
public ref class BaseBaseline abstract : public [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
```

The BaseBaseline type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [AlignmentId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1bbc97e5-542b-e0b7-550c-7bdc558edeb7.htm) | Gets the ID of the Alignment this baseline is associated with. |
|  | [baselineGUID](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8aeb70ef-8ffd-3d5f-91b7-bba4d2b27def.htm) | **Obsolete.**  This property has been deprecated use [BaselineGuid](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/db718448-67f2-a36c-5146-14671028d3ec.htm) instead. |
|  | [BaselineGuid](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/db718448-67f2-a36c-5146-14671028d3ec.htm) | Gets the Guid of the Baseline. |
|  | [BaselineType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a293334e-abaf-c519-b246-ab84a3800a7a.htm) | Gets the baseline type. |
|  | [CorridorId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6a13cd89-db1e-f862-45ec-38260419c586.htm) | Gets the ObjectId of the Corridor object associated with this baseline. |
|  | [DirectionAtStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ac89fe35-600e-4c17-13db-5c4017ca6d86.htm) | **Obsolete.** |
|  | [EndStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/698d8419-747f-717c-8353-ecddf87f20b7.htm) | Returns the end station value for the baseline. |
|  | [FeatureLineId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c016a142-3555-c580-9ada-cc16215f95aa.htm) | Gets the ID of the Feature Line this baseline is associated with. |
|  | [ProfileId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a1358c1e-8b82-f362-4a41-000577a85594.htm) | Gets the ID of the Profile this baseline is associated with. |
|  | [StartStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b8eeb644-ad5e-a7c1-fccb-5715b37a7d7b.htm) | Returns the start station value for the baseline. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [GetDirectionAtStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b52f962a-a7dc-84f6-3051-8cb305a82e2d.htm) | This method returns a Vector3d indicating the direction at the specified station. |
|  | [IsFeatureLineBased](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f48397e1-142e-adaf-905e-e3c0598e0a85.htm) | Indicates whether the specific baseline of corridor is feature line based or not. |
|  | [SetAlignmentAndProfile](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ade191f6-9d6c-d5aa-617d-cccdd56e4326.htm) | Sets the Alignment and Profile objects associated with this baseline. |
|  | [SortedStations](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/76588375-0437-f087-eb74-ae720b80d9ab.htm) | Gets the sorted stations for the baseline.Note: This method doesn't work for DREF corridor, in this case, you should first get the applies asemblies and then call Stations() to achieve the similar result. |
|  | [StationOffsetElevationToXYZ](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/28344d90-000b-fe9c-57e4-c51644bf5d4f.htm) | Returns a world coordinate (in the format X/Y/Z) from a SOE baseline coordinate (Station/Offset/Elevation). |

## Remarks

A baseline is a 3D path defined by an alignment and a profile. A corridor is defined by
one or multiple baselines which serve as anchors for assemblies.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
