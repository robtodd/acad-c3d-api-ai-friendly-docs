Superelevation options settings class.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        Autodesk.Civil.SettingsSettingsAlignmentSettingsSuperelevationOptions\
\
\
**Namespace:** [Autodesk.Civil.Settings](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class SettingsSuperelevationOptions : TreeOidWrapper
```

#### VB

```
Public NotInheritable Class SettingsSuperelevationOptions
	Inherits TreeOidWrapper
```

#### C++

```
public ref class SettingsSuperelevationOptions sealed : public TreeOidWrapper
```

The SettingsAlignmentSettingsSuperelevationOptions type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [CorridorType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/38126c43-54b2-8cd6-7def-65b93ce9077d.htm) | Gets the type of roadway as Undivided (single carriage way) or Divided (dual carriage way). |
|  | [CrossSectionShape](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/06ac4d42-2c90-2e40-74f3-7a0e137e2ecd.htm) | Gets the cross sectional shape of the roadway as Planar . |
|  | [DividedCrownedMedianTreatment](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b5b18f5b-d468-763b-46e5-7548386ca7be.htm) | Gets the type of divided crowned median treatment. |
|  | [DividedCrownedPivotMethod](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/12f495a5-8119-18d5-8552-a393ecb7ce70.htm) | Gets the pivot type of divided crowned pivot method. |
|  | [DividedPlanarMedianTreatment](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/24fb05b1-873c-3a26-649c-cb6128c711ff.htm) | Gets the type of divided planar median treatment. |
|  | [DividedPlanarPivotMethod](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/50d6f835-06b5-e3f0-afac-6c0ed4265f1c.htm) | Gets the pivot type of divided planar pivot method. |
|  | [HighsideLocation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9e2d7d38-28ca-f78c-61cf-905c2b0e631c.htm) | Gets the default Highside Location for planar roads. |
|  | [InsideEdgeShoulderTreatmentInHighSide](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0e8f2b64-1498-679e-37ad-48e75c4511d5.htm) | Gets the method that is applied to the inside shoulder in high side during superelevation. |
|  | [InsideEdgeShoulderTreatmentInLowSide](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9466728f-9a2d-2f9a-b429-85b99821e934.htm) | Gets the method that is applied to the inside shoulder in low side during superelevation. |
|  | [InsideShoulderMethod](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/36872d25-3423-cb2f-5e2f-a17ad813ecc5.htm) | **Obsolete.**  Gets the method that is applied to the inside shoulder during superelevation. |
|  | [MaximumShoulderRollover](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/18eaa684-afd6-76bf-d37b-2f0858dfc081.htm) | Gets the percent slope value of the maximum shoulder rollover. |
|  | [NominalWidth](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0d7eb88d-1f03-6a93-5924-edb1d9fd09fe.htm) | Gets the typical width of the roadway from the superelevation pivot point to the outer edge-of-traveled way. |
|  | [NormalLaneSlope](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/17d9d444-2be2-e2b3-552d-d8aae68e5299.htm) | Gets the percent slope of the roadway lanes on tangent (unsuperelevated) tangents. |
|  | [NormalShoulderSlope](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/071b0e53-0c4a-955b-aee5-c5cc02e5c4c0.htm) | Gets the percent slope value of the roadway shoulders. |
|  | [OutsideEdgeShoulderTreatmentInHighSide](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d4e8c462-da8b-6908-a36a-a91b732981b0.htm) | Gets the method that is applied to the outside shoulder in high side during superelevation. |
|  | [OutsideEdgeShoulderTreatmentInLowSide](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3ac7c2da-e2ca-0de6-de53-0e60df6e577c.htm) | Gets the method that is applied to the outside shoulder in low side during superelevation. |
|  | [OutsideShoulderMethod](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ddc13fda-35bc-8db0-bd7b-17905ab2bdf9.htm) | **Obsolete.**  Gets the method that is applied to the outside shoulder during superelevation. |
|  | [StationRoundingOption](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/700d5f57-eba0-23f3-c524-4c470fb490b1.htm) | Gets the number of positions for station rounding. |
|  | [UndividedCrownedPivotMethod](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c6b4b323-0c06-43bc-0b1a-8a1e9cd6fffd.htm) | Gets the pivot type of undivided crowned pivot method. |
|  | [UndividedPlanarPivotMethod](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1f9d983d-a252-92a3-e785-e23eedac86f0.htm) | Gets the pivot type of undivided planar pivot method. |

## See Also

#### Reference

[Autodesk.Civil.Settings Namespace](_index.md)
