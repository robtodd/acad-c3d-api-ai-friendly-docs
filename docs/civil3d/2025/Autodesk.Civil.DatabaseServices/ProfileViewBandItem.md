This class represents a single profile view data band.

## Inheritance Hierarchy

SystemObject\
  [Autodesk.Civil.DatabaseServices.StylesBandSetItem](../Autodesk.Civil.DatabaseServices.Styles/BandSetItem.md)\
    [Autodesk.Civil.DatabaseServices.StylesProfileViewBandSetItem](../Autodesk.Civil.DatabaseServices.Styles/ProfileViewBandSetItem.md)\
      Autodesk.Civil.DatabaseServicesProfileViewBandItem\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public class ProfileViewBandItem : ProfileViewBandSetItem
```

#### VB

```
Public Class ProfileViewBandItem
	Inherits ProfileViewBandSetItem
```

#### C++

```
public ref class ProfileViewBandItem : public ProfileViewBandSetItem
```

The ProfileViewBandItem type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Alignment2Id](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/20fcda75-303d-a225-b55c-46b0396fdbfa.htm) | Gets or sets the object id of alignment2. |
|  | [AlignmentId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/35f48779-1616-63f0-6b11-954998d833c8.htm) | Gets either the parent alignment of current profile view or the parent alignment of any superimposed profiles. |
|  | [BandStyleId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/de07b49e-ae9c-18bd-2b02-fc481928e767.htm) | Gets the style ObjectId for the band.  (Inherited from [ProfileViewBandSetItem](../Autodesk.Civil.DatabaseServices.Styles/ProfileViewBandSetItem.md)) |
|  | [BandType](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/32d2950f-10a4-937e-d516-48c48a0b215e.htm) | Gets the data band type.  (Inherited from [BandSetItem](../Autodesk.Civil.DatabaseServices.Styles/BandSetItem.md)) |
|  | [DataSourceId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/3507ff3a-6064-f1b4-96d9-7a14f506b218.htm) | Gets or sets the source object id of the data displayed in the band. |
|  | [Gap](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/75742f6f-3eda-831c-f64e-dc1ec9ec6c13.htm) | Gets or sets the distance between the current data band and the adjacent view grid or data band.  (Inherited from [BandSetItem](../Autodesk.Civil.DatabaseServices.Styles/BandSetItem.md)) |
|  | [LabelAtEndStation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/96559b92-1607-5179-1e95-65e29d2ebdb8.htm) | Gets or sets a boolean value that specifies whether the labels are shown at end station of the band.  (Inherited from [ProfileViewBandSetItem](../Autodesk.Civil.DatabaseServices.Styles/ProfileViewBandSetItem.md)) |
|  | [LabelAtStartStation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2beb6fe0-8dfa-c299-3a7c-3bf068a3f369.htm) | Gets or sets a boolean value that specifies whether the labels are shown at start station of the band.  (Inherited from [ProfileViewBandSetItem](../Autodesk.Civil.DatabaseServices.Styles/ProfileViewBandSetItem.md)) |
|  | [Location](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b376a22b-b935-0ad3-436a-a42cced328c5.htm) | Gets the position of the band, either the top or bottom of the view.  (Inherited from [BandSetItem](../Autodesk.Civil.DatabaseServices.Styles/BandSetItem.md)) |
|  | [MajorInterval](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f0d4fe19-6d0a-62c3-fc2e-3e0972a5ef42.htm) | Gets or sets the band major interval distances for views.  (Inherited from [ProfileViewBandSetItem](../Autodesk.Civil.DatabaseServices.Styles/ProfileViewBandSetItem.md)) |
|  | [MaterialName](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ddbe3823-e4ef-d795-69ec-4a4eb1e24d21.htm) | Gets or sets the name of material for which data is displayed in a sectional data band. |
|  | [MaxOffsetDistance](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b4eafa38-1186-9dab-5d47-f7afa45819bb.htm) | Gets or sets the max offset distance. |
|  | [MinorInterval](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/8358df38-f419-d244-e8d6-5a6a24fa7b05.htm) | Gets or sets the band minor interval distances for views.  (Inherited from [ProfileViewBandSetItem](../Autodesk.Civil.DatabaseServices.Styles/ProfileViewBandSetItem.md)) |
|  | [Profile1Id](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/040bd0d9-eab4-e95a-9571-14b36d24bfbb.htm) | Gets or sets the object id of profile1 that supplies the data for the band. |
|  | [Profile2Id](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/3180ba38-5e3b-cc6c-876b-517d3acd6b71.htm) | Gets or sets the object id of profile2 that supplies the data for the band. |
|  | [ShowLabels](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/e58dcdeb-cb89-96f7-c9b9-cc49d3587580.htm) | Gets or sets a boolean value that specifies whether the labels are shown on the band.  (Inherited from [BandSetItem](../Autodesk.Civil.DatabaseServices.Styles/BandSetItem.md)) |
|  | [StaggerLabel](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/fd0c218b-c52a-3b2e-c210-72c29fbda371.htm) | Gets or sets the location of the label staggering line.  (Inherited from [BandSetItem](../Autodesk.Civil.DatabaseServices.Styles/BandSetItem.md)) |
|  | [StaggerLineHeight](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/4597e60a-5707-8334-19fc-020d1bef4688.htm) | Gets or sets the height of the label stagger line.  1. Thrown when the Band type is not ProfileData or SectionData. 2. Thrown when the StaggerLabel is NAMESPACE\_CIVILSTYLE::StaggerLabelType::None.   (Inherited from [BandSetItem](../Autodesk.Civil.DatabaseServices.Styles/BandSetItem.md)) |
|  | [Weeding](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5e5a99bc-d28a-e0a3-cd7c-d1adc3688941.htm) | Gets or sets a double value that specifies the label exclusion distance.  (Inherited from [BandSetItem](../Autodesk.Civil.DatabaseServices.Styles/BandSetItem.md)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [GetHorizontalGeometryPointsOptions](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ca5f3675-d461-7a84-fbc7-dc7810135d8a.htm) | Gets a GeometryPointSelector containing the state of all AlignmentPointTypes that need to be labeled at the data band.  (Inherited from [ProfileViewBandSetItem](../Autodesk.Civil.DatabaseServices.Styles/ProfileViewBandSetItem.md)) |
|  | [GetVerticalGeometryPointsOptions](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/057f8617-4eb1-b7ce-5d41-9aa2f159b97b.htm) | Gets a GeometryPointSelector containing the state of all ProfilePointType that need to be labeled at the data band.  (Inherited from [ProfileViewBandSetItem](../Autodesk.Civil.DatabaseServices.Styles/ProfileViewBandSetItem.md)) |
|  | [SetHorizontalGeometryPointsOptions](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a57d0197-b401-7ec7-3436-ba9ed20edc07.htm) | Sets the state of all AlignmentPointTypes that need to be labeled at the data band.  (Inherited from [ProfileViewBandSetItem](../Autodesk.Civil.DatabaseServices.Styles/ProfileViewBandSetItem.md)) |
|  | [SetVerticalGeometryPointsOptions](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1e71d0b2-293f-b412-3101-b8d506ec8145.htm) | Sets the state of all ProfilePointType that need to be labeled at the data band.  (Inherited from [ProfileViewBandSetItem](../Autodesk.Civil.DatabaseServices.Styles/ProfileViewBandSetItem.md)) |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
