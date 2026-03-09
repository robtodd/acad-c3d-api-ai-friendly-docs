**Note: This API is now obsolete.**

An offset baseline is a secondary baseline within a corridor that is offset from the main baseline. The distance
between this kind offset baseline and the main baseline is a constant. These are used to create complicated corridor
structures or to attach assemblies to a point outside the main baseline of a corridor.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]\
    [Autodesk.Civil.DatabaseServicesBaseBaseline](BaseBaseline.md)\
      Autodesk.Civil.DatabaseServicesHardcodedOffsetBaseline\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
[ObsoleteAttribute("This class is no longer used in Civil.", false)]
public sealed class HardcodedOffsetBaseline : BaseBaseline
```

#### VB

```
<ObsoleteAttribute("This class is no longer used in Civil.", false)>
Public NotInheritable Class HardcodedOffsetBaseline
	Inherits BaseBaseline
```

#### C++

```
[ObsoleteAttribute(L"This class is no longer used in Civil.", false)]
public ref class HardcodedOffsetBaseline sealed : public BaseBaseline
```

The HardcodedOffsetBaseline type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [AlignmentId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/dfc101ce-dbde-6bea-e141-3a974c173403.htm) | Gets the ObjectId of the associated alignment.  (Overrides [BaseBaselineAlignmentId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1bbc97e5-542b-e0b7-550c-7bdc558edeb7.htm)) |
|  | [baselineGUID](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/8aeb70ef-8ffd-3d5f-91b7-bba4d2b27def.htm) | **Obsolete.**  This property has been deprecated use [BaselineGuid](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/db718448-67f2-a36c-5146-14671028d3ec.htm) instead.  (Inherited from [BaseBaseline](BaseBaseline.md)) |
|  | [BaselineGuid](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/db718448-67f2-a36c-5146-14671028d3ec.htm) | Gets the Guid of the Baseline.  (Inherited from [BaseBaseline](BaseBaseline.md)) |
|  | [BaselineType](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b3e10b9e-d29c-d8bc-d0b9-dcf91cad91fa.htm) | Returns the Baseline type.  (Overrides [BaseBaselineBaselineType](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a293334e-abaf-c519-b246-ab84a3800a7a.htm)) |
|  | [CorridorId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6a13cd89-db1e-f862-45ec-38260419c586.htm) | Gets the ObjectId of the Corridor object associated with this baseline.  (Inherited from [BaseBaseline](BaseBaseline.md)) |
|  | [DirectionAtStation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ac89fe35-600e-4c17-13db-5c4017ca6d86.htm) | **Obsolete.**  (Inherited from [BaseBaseline](BaseBaseline.md)) |
|  | [EndStation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/698d8419-747f-717c-8353-ecddf87f20b7.htm) | Returns the end station value for the baseline.  (Inherited from [BaseBaseline](BaseBaseline.md)) |
|  | [FeatureLineId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/c016a142-3555-c580-9ada-cc16215f95aa.htm) | Gets the ID of the Feature Line this baseline is associated with.  (Inherited from [BaseBaseline](BaseBaseline.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/0c6b72b9-ba2e-7746-3a8c-b868aee0beda.htm) | Gets the name of the HardcodedOffsetBaseline. |
|  | [OffsetElevationFromMainBaseline](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/dfcca755-86d2-030d-609d-c502e33afe34.htm) | Gets the offset elevation from the main Baseline. |
|  | [ProfileId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6b71f9e9-dec5-0bbd-4d73-173bd4acfb74.htm) | Gets the ObjectId of the associated Profile.  (Overrides [BaseBaselineProfileId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a1358c1e-8b82-f362-4a41-000577a85594.htm)) |
|  | [RelatedOffsetBaselineFeatureLines](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5b0a4191-89ff-193c-29f3-545e18c812cd.htm) | Gets related offset baseline feature lines. |
|  | [StartStation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b8eeb644-ad5e-a7c1-fccb-5715b37a7d7b.htm) | Returns the start station value for the baseline.  (Inherited from [BaseBaseline](BaseBaseline.md)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [GetDirectionAtStation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b52f962a-a7dc-84f6-3051-8cb305a82e2d.htm) | This method returns a Vector3d indicating the direction at the specified station.  (Inherited from [BaseBaseline](BaseBaseline.md)) |
|  | [IsFeatureLineBased](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/09d22b26-8fd0-9fa3-8816-c2d84a7042c3.htm) | Indicates whether the specific baseline of corridor is feature line based or not.  (Overrides [BaseBaselineIsFeatureLineBased](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f48397e1-142e-adaf-905e-e3c0598e0a85.htm)) |
|  | [SetAlignmentAndProfile](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ade191f6-9d6c-d5aa-617d-cccdd56e4326.htm) | Sets the Alignment and Profile objects associated with this baseline.  (Inherited from [BaseBaseline](BaseBaseline.md)) |
|  | [SortedStations](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/592d5b36-131c-b85f-bcf6-cfea0c473a95.htm) | Returns an array of all the station values for the Baseline.  (Overrides [BaseBaselineSortedStations](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/76588375-0437-f087-eb74-ae720b80d9ab.htm)) |
|  | [StationOffsetElevationToXYZ](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/28344d90-000b-fe9c-57e4-c51644bf5d4f.htm) | Returns a world coordinate (in the format X/Y/Z) from a SOE baseline coordinate (Station/Offset/Elevation).  (Inherited from [BaseBaseline](BaseBaseline.md)) |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
