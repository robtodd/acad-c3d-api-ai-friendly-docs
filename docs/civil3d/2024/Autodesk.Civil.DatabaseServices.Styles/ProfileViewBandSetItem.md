Encapsulates a single profile view data band.

## Inheritance Hierarchy

SystemObject\
  [Autodesk.Civil.DatabaseServices.StylesBandSetItem](BandSetItem.md)\
    Autodesk.Civil.DatabaseServices.StylesProfileViewBandSetItem\
      [Autodesk.Civil.DatabaseServicesProfileViewBandItem](../Autodesk.Civil.DatabaseServices/ProfileViewBandItem.md)\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public class ProfileViewBandSetItem : BandSetItem
```

#### VB

```
Public Class ProfileViewBandSetItem
	Inherits BandSetItem
```

#### C++

```
public ref class ProfileViewBandSetItem : public BandSetItem
```

The ProfileViewBandSetItem type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [BandStyleId](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/de07b49e-ae9c-18bd-2b02-fc481928e767.htm) | Gets the style ObjectId for the band.  (Overrides [BandSetItemBandStyleId](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/40f2fd49-c04e-c41b-0724-c225444065f2.htm)) |
|  | [BandType](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/32d2950f-10a4-937e-d516-48c48a0b215e.htm) | Gets the data band type.  (Inherited from [BandSetItem](BandSetItem.md)) |
|  | [Gap](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/75742f6f-3eda-831c-f64e-dc1ec9ec6c13.htm) | Gets or sets the distance between the current data band and the adjacent view grid or data band.  (Inherited from [BandSetItem](BandSetItem.md)) |
|  | [LabelAtEndStation](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/96559b92-1607-5179-1e95-65e29d2ebdb8.htm) | Gets or sets a boolean value that specifies whether the labels are shown at end station of the band. |
|  | [LabelAtStartStation](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/2beb6fe0-8dfa-c299-3a7c-3bf068a3f369.htm) | Gets or sets a boolean value that specifies whether the labels are shown at start station of the band. |
|  | [Location](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/b376a22b-b935-0ad3-436a-a42cced328c5.htm) | Gets the position of the band, either the top or bottom of the view.  (Inherited from [BandSetItem](BandSetItem.md)) |
|  | [MajorInterval](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f0d4fe19-6d0a-62c3-fc2e-3e0972a5ef42.htm) | Gets or sets the band major interval distances for views.  (Overrides [BandSetItemMajorInterval](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/e007c007-a216-8209-98bf-23510e26b8a5.htm)) |
|  | [MinorInterval](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/8358df38-f419-d244-e8d6-5a6a24fa7b05.htm) | Gets or sets the band minor interval distances for views.  (Overrides [BandSetItemMinorInterval](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/7f5137bd-8263-0491-cb6b-3776b66e8a27.htm)) |
|  | [ShowLabels](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/e58dcdeb-cb89-96f7-c9b9-cc49d3587580.htm) | Gets or sets a boolean value that specifies whether the labels are shown on the band.  (Inherited from [BandSetItem](BandSetItem.md)) |
|  | [StaggerLabel](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/fd0c218b-c52a-3b2e-c210-72c29fbda371.htm) | Gets or sets the location of the label staggering line.  (Inherited from [BandSetItem](BandSetItem.md)) |
|  | [StaggerLineHeight](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/4597e60a-5707-8334-19fc-020d1bef4688.htm) | Gets or sets the height of the label stagger line.  1. Thrown when the Band type is not ProfileData or SectionData. 2. Thrown when the StaggerLabel is NAMESPACE\_CIVILSTYLE::StaggerLabelType::None.   (Inherited from [BandSetItem](BandSetItem.md)) |
|  | [Weeding](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/5e5a99bc-d28a-e0a3-cd7c-d1adc3688941.htm) | Gets or sets a double value that specifies the label exclusion distance.  (Inherited from [BandSetItem](BandSetItem.md)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [GetHorizontalGeometryPointsOptions](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ca5f3675-d461-7a84-fbc7-dc7810135d8a.htm) | Gets a GeometryPointSelector containing the state of all AlignmentPointTypes that need to be labeled at the data band. |
|  | [GetVerticalGeometryPointsOptions](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/057f8617-4eb1-b7ce-5d41-9aa2f159b97b.htm) | Gets a GeometryPointSelector containing the state of all ProfilePointType that need to be labeled at the data band. |
|  | [SetHorizontalGeometryPointsOptions](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/a57d0197-b401-7ec7-3436-ba9ed20edc07.htm) | Sets the state of all AlignmentPointTypes that need to be labeled at the data band. |
|  | [SetVerticalGeometryPointsOptions](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/1e71d0b2-293f-b412-3101-b8d506ec8145.htm) | Sets the state of all ProfilePointType that need to be labeled at the data band. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
