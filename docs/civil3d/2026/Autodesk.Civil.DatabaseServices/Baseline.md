A 3D path defined by an alignment and a profile.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]\
    [Autodesk.Civil.DatabaseServicesBaseBaseline](BaseBaseline.md)\
      Autodesk.Civil.DatabaseServicesBaseline\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class Baseline : BaseBaseline
```

#### VB

```
Public NotInheritable Class Baseline
	Inherits BaseBaseline
```

#### C++

```
public ref class Baseline sealed : public BaseBaseline
```

The Baseline type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [AlignmentId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/577f56de-c56c-35d6-58b9-01fb950e7ce7.htm) | Gets the ObjectId of the referenced [Alignment](Alignment.md) object.  (Overrides [BaseBaselineAlignmentId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1bbc97e5-542b-e0b7-550c-7bdc558edeb7.htm)) |
|  | [AppliedAssemblyDouble](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f3d00a7a-b690-82cf-4854-112db3ca2f01.htm) | **Obsolete.**  Gets the AppliedAssembly by station. |
|  | [AppliedAssemblyInt32](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8048f320-f312-8741-c31c-bfa39fef5670.htm) | **Obsolete.**  Gets the [AppliedAssembly](AppliedAssembly.md) instance at the specified index. |
|  | [baselineGUID](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f8ca666f-d6a5-fa58-4e75-97f7207121d0.htm) | **Obsolete.**  This property has been deprecated use [BaselineGuid](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4dfd99ae-964f-8e13-7280-01a3efd02601.htm) instead.  (Overrides [BaseBaselinebaselineGUID](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8aeb70ef-8ffd-3d5f-91b7-bba4d2b27def.htm)) |
|  | [BaselineGuid](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4dfd99ae-964f-8e13-7280-01a3efd02601.htm) | Gets the Guid of Baseline.  (Overrides [BaseBaselineBaselineGuid](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/db718448-67f2-a36c-5146-14671028d3ec.htm)) |
|  | [BaselineRegions](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0d9b9664-4ba0-345c-aa74-413db598b045.htm) | Gets the collection of baseline regions for this Baseline. |
|  | [BaselineType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/90cc006a-4707-a192-56f0-2769830b5c77.htm) | (Overrides [BaseBaselineBaselineType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a293334e-abaf-c519-b246-ab84a3800a7a.htm)) |
|  | [CorridorId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6a13cd89-db1e-f862-45ec-38260419c586.htm) | Gets the ObjectId of the Corridor object associated with this baseline.  (Inherited from [BaseBaseline](BaseBaseline.md)) |
|  | [DirectionAtStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ac89fe35-600e-4c17-13db-5c4017ca6d86.htm) | **Obsolete.**  (Inherited from [BaseBaseline](BaseBaseline.md)) |
|  | [EndStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/698d8419-747f-717c-8353-ecddf87f20b7.htm) | Returns the end station value for the baseline.  (Inherited from [BaseBaseline](BaseBaseline.md)) |
|  | [FeatureLineId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c016a142-3555-c580-9ada-cc16215f95aa.htm) | Gets the ID of the Feature Line this baseline is associated with.  (Inherited from [BaseBaseline](BaseBaseline.md)) |
|  | [IsProcessed](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/18fe1d15-542f-ac6b-1404-aadfae1495bc.htm) | **Obsolete.**  This property has been deprecated use [NeedsProcessing](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1ae48994-2a76-0f24-ee6f-07a3f5e7df69.htm) instead. |
|  | [MainBaselineFeatureLines](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d0f9da82-9b15-6ec1-b132-0b115cbd3f65.htm) | Gets the main baseline FeatureLine collection. |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0dee75bc-5ca8-7b42-fb15-266a58056975.htm) | Gets or sets the baseline name. |
|  | [NeedsProcessing](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1ae48994-2a76-0f24-ee6f-07a3f5e7df69.htm) | Gets or sets whether the baseline is built when the corridor is rebuilt. |
|  | [OffsetBaselineFeatureLinesCol](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a716534f-8458-fb12-3e73-ffe264895f6d.htm) | Gets the offset baseline FeatureLine collection. |
|  | [ProfileId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8d8d996a-55f7-c455-5632-2ee1f3e8195b.htm) | Gets the ObjectId for the referenced [Profile](Profile.md) object.  (Overrides [BaseBaselineProfileId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a1358c1e-8b82-f362-4a41-000577a85594.htm)) |
|  | [StartStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b8eeb644-ad5e-a7c1-fccb-5715b37a7d7b.htm) | Returns the start station value for the baseline.  (Inherited from [BaseBaseline](BaseBaseline.md)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [ExportSolids](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/df717953-ca05-ae95-02b8-cf9e3584d2d0.htm) | Export solids from the corridor baseline and save to target database. |
|  | [ExportTransitions](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4b5dd37b-57a9-7a10-38f6-8016e0b658d6.htm) | Export transitions into a csv file. |
|  | [GetAppliedAssemblyAtIndex](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9cace62f-b643-95cb-6061-2caa8bd4b048.htm) | Gets the AppliedAssembly by index. |
|  | [GetAppliedAssemblyAtStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b01aeefa-7582-1904-6704-74acd82e31ce.htm) | Gets the AppliedAssembly by station. |
|  | [GetDirectionAtStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b52f962a-a7dc-84f6-3051-8cb305a82e2d.htm) | This method returns a Vector3d indicating the direction at the specified station.  (Inherited from [BaseBaseline](BaseBaseline.md)) |
|  | [GetTargets](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/61b60853-88c6-0dbb-517c-378307eaed11.htm) | Gets the targets information. |
|  | [getTransitions](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fdcab6f1-6eaa-8d34-f273-d40390ded505.htm) | Gets the transitions in the baseline. |
|  | [ImportTransitions](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ceb851f6-be5b-88f6-c335-5bc7bcec13a0.htm) | Import transitions from a csv file. The imported transitions will be applied to baseline automatically. |
|  | [IsFeatureLineBased](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9df95d47-7e4b-4b5b-ebdd-a7136181f204.htm) | Indicates whether the specific baseline of corridor is feature line based or not.  (Overrides [BaseBaselineIsFeatureLineBased](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f48397e1-142e-adaf-905e-e3c0598e0a85.htm)) |
|  | [SetAlignmentAndProfile](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ade191f6-9d6c-d5aa-617d-cccdd56e4326.htm) | Sets the Alignment and Profile objects associated with this baseline.  (Inherited from [BaseBaseline](BaseBaseline.md)) |
|  | [SetFeatureLine](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0f652308-af75-1fff-4aa3-aa5a87fac33f.htm) | Sets the feature line object associated with this baseline. |
|  | [SetTargets](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e2fd3bac-f6c3-b37d-a1ba-4a06fea126c0.htm) | Sets the target information. The pass in updatedTargets should be got from method GetTargets(). |
|  | [SetTransitions](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/69a8dd13-e295-991f-ce7f-63faf3d407aa.htm) | Sets the transitions to the baseline. |
|  | [SortedStations](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e475de98-e68e-654b-d26b-0f7167172f93.htm) | Returns an array of doubles with the baseline stations sorted. Note: This method doesn't work for DREF corridor, in this case, you should first get the applies asemblies and then call Stations() to achieve the similar result.  (Overrides [BaseBaselineSortedStations](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/76588375-0437-f087-eb74-ae720b80d9ab.htm)) |
|  | [StationOffsetElevationToXYZ](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/28344d90-000b-fe9c-57e4-c51644bf5d4f.htm) | Returns a world coordinate (in the format X/Y/Z) from a SOE baseline coordinate (Station/Offset/Elevation).  (Inherited from [BaseBaseline](BaseBaseline.md)) |
|  | [UpdateStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/013cef0e-c2bb-6195-7400-685954e90832.htm) | Forces the corridor to rebuild at some station. |

## Remarks

A corridor is defined by one or multiple baselines which serve as
anchors for assemblies.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)

[Baseline class](BaseBaseline.md)

[OffsetBaseline class](OffsetBaseline.md)

[HardcodedOffsetBaseline class](HardcodedOffsetBaseline.md)
