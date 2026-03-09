An offset baseline represents a secondary baseline following the main baseline at an offset.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]\
    [Autodesk.Civil.DatabaseServicesBaseBaseline](BaseBaseline.md)\
      Autodesk.Civil.DatabaseServicesOffsetBaseline\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class OffsetBaseline : BaseBaseline
```

#### VB

```
Public NotInheritable Class OffsetBaseline
	Inherits BaseBaseline
```

#### C++

```
public ref class OffsetBaseline sealed : public BaseBaseline
```

The OffsetBaseline type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [AlignmentId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/4f2ff3a1-8da9-e186-6dc9-42b84b4e64d9.htm) | Gets the ObjectId of the referenced [Alignment](Alignment.md) object.  (Overrides [BaseBaselineAlignmentId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1bbc97e5-542b-e0b7-550c-7bdc558edeb7.htm)) |
|  | [baselineGUID](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/8aeb70ef-8ffd-3d5f-91b7-bba4d2b27def.htm) | **Obsolete.**  This property has been deprecated use [BaselineGuid](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/db718448-67f2-a36c-5146-14671028d3ec.htm) instead.  (Inherited from [BaseBaseline](BaseBaseline.md)) |
|  | [BaselineGuid](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/db718448-67f2-a36c-5146-14671028d3ec.htm) | Gets the Guid of the Baseline.  (Inherited from [BaseBaseline](BaseBaseline.md)) |
|  | [BaselineType](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/326460fd-2dfc-4d81-ab72-dca16a23a04a.htm) | Gets the baseline type.  (Overrides [BaseBaselineBaselineType](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a293334e-abaf-c519-b246-ab84a3800a7a.htm)) |
|  | [CorridorId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6a13cd89-db1e-f862-45ec-38260419c586.htm) | Gets the ObjectId of the Corridor object associated with this baseline.  (Inherited from [BaseBaseline](BaseBaseline.md)) |
|  | [DirectionAtStation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ac89fe35-600e-4c17-13db-5c4017ca6d86.htm) | **Obsolete.**  (Inherited from [BaseBaseline](BaseBaseline.md)) |
|  | [EndStation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/53a2831a-5d0f-50e8-25fe-f169c7e7050c.htm) | Returns the end station value for the baseline. |
|  | [EndStationOnMainBaseline](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/9be45fb2-f22d-353c-1919-c5556b68652f.htm) | **Obsolete.**  Gets the end station on the main baseline. |
|  | [FeatureLineId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/c016a142-3555-c580-9ada-cc16215f95aa.htm) | Gets the ID of the Feature Line this baseline is associated with.  (Inherited from [BaseBaseline](BaseBaseline.md)) |
|  | [FeatureLineIdVertical](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/15cd6723-e9cc-b924-e08c-75b861a68d73.htm) | Gets the ID of the feature line that vertical baseline is associated with. |
|  | [Name](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/00a43a5b-86c9-8e8b-5918-a1d491b39a4d.htm) | Gets or sets the offset baseline name. |
|  | [OffsetGUID](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/c08786a3-cdf6-b178-296b-6ae47df010a5.htm) | Gets the GUID of the offset baseline. |
|  | [ProfileId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/979c8916-8753-566f-a192-79f2d4f82743.htm) | Gets the ObjectId for the referenced [Profile](Profile.md) object.  (Overrides [BaseBaselineProfileId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a1358c1e-8b82-f362-4a41-000577a85594.htm)) |
|  | [RelatedOffsetBaselineFeatureLines](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/d838a968-5bec-bbb7-4096-f396f43a00c4.htm) | Gets related offset Baseline FeatureLines. |
|  | [StartStation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/c7e2c347-18cb-99ff-b764-0acf757fe4c8.htm) | Returns the start station value for the main baseline. |
|  | [StartStationOnMainBaseline](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/9874d372-845c-d975-d888-bcb098548988.htm) | **Obsolete.**  Gets the start station on the main baseline. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [GetDirectionAtStation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b52f962a-a7dc-84f6-3051-8cb305a82e2d.htm) | This method returns a Vector3d indicating the direction at the specified station.  (Inherited from [BaseBaseline](BaseBaseline.md)) |
|  | [GetOffsetElevationFromMainBaselineStation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/d8215209-5825-a6e5-0c54-6022e698a30a.htm) | Returns the offset and elevation at the specified station. |
|  | [IsFeatureLineBased](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/454208fb-4a68-a7fe-27a4-6dbe96e4a987.htm) | Indicates whether the specific baseline of corridor is feature line based or not.  (Overrides [BaseBaselineIsFeatureLineBased](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f48397e1-142e-adaf-905e-e3c0598e0a85.htm)) |
|  | [MainBaselineStationToOffsetBaselineStation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/0ebe4128-2ca6-2f13-5727-f845e6cc4631.htm) | Returns the offset baseline station value from the specified main baseline station. |
|  | [OffsetBaselineStationToMainBaselineStation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/306d360a-e7f5-24d7-03a2-304c81b23066.htm) | Returns the main baseline station value from the specified offset baseline station. |
|  | [SetAlignmentAndProfile](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ade191f6-9d6c-d5aa-617d-cccdd56e4326.htm) | Sets the Alignment and Profile objects associated with this baseline.  (Inherited from [BaseBaseline](BaseBaseline.md)) |
|  | [SetFeatureLine](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/32296bf5-8452-9833-66b3-5ddf5840815d.htm) | Sets the feature line objects associated with this offset baseline. |
|  | [SortedStations](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/36ab9ff3-b351-076c-2e10-de461aa48b35.htm) | Gets the sorted stations for the baseline.Note: This method doesn't work for DREF corridor, in this case, you should first get the applies asemblies and then call Stations() to achieve the similar result.  (Overrides [BaseBaselineSortedStations](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/76588375-0437-f087-eb74-ae720b80d9ab.htm)) |
|  | [StationOffsetElevationToXYZ](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/28344d90-000b-fe9c-57e4-c51644bf5d4f.htm) | Returns a world coordinate (in the format X/Y/Z) from a SOE baseline coordinate (Station/Offset/Elevation).  (Inherited from [BaseBaseline](BaseBaseline.md)) |

## Remarks

Offset baselines are used to represent more complex structures in a Corridor or to set attachment points
for assemblies outside of the main baseline.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)

[BaseBaseline class](BaseBaseline.md)

[Baseline class](Baseline.md)
