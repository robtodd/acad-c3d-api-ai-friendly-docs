This class represents a single SectionView data band.

## Inheritance Hierarchy

SystemObject\
  [Autodesk.Civil.DatabaseServices.StylesBandSetItem](../Autodesk.Civil.DatabaseServices.Styles/BandSetItem.md)\
    [Autodesk.Civil.DatabaseServices.StylesSectionViewBandSetItem](../Autodesk.Civil.DatabaseServices.Styles/SectionViewBandSetItem.md)\
      Autodesk.Civil.DatabaseServicesSectionViewBandItem\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public class SectionViewBandItem : SectionViewBandSetItem
```

#### VB

```
Public Class SectionViewBandItem
	Inherits SectionViewBandSetItem
```

#### C++

```
public ref class SectionViewBandItem : public SectionViewBandSetItem
```

The SectionViewBandItem type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [BandStyleId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/127586b5-9ff4-b763-7a79-d84e52944c06.htm) | Gets the style ObjectId for the band.  (Inherited from [SectionViewBandSetItem](../Autodesk.Civil.DatabaseServices.Styles/SectionViewBandSetItem.md)) |
|  | [BandType](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/32d2950f-10a4-937e-d516-48c48a0b215e.htm) | Gets the data band type.  (Inherited from [BandSetItem](../Autodesk.Civil.DatabaseServices.Styles/BandSetItem.md)) |
|  | [Gap](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/75742f6f-3eda-831c-f64e-dc1ec9ec6c13.htm) | Gets or sets the distance between the current data band and the adjacent view grid or data band.  (Inherited from [BandSetItem](../Autodesk.Civil.DatabaseServices.Styles/BandSetItem.md)) |
|  | [LabelAtEndOffset](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b2dc8ddb-b57b-e950-c1c2-6b2b62cbd0e2.htm) | Gets or sets a boolean value that specifies whether the labels are shown at end offset of the band.  (Inherited from [SectionViewBandSetItem](../Autodesk.Civil.DatabaseServices.Styles/SectionViewBandSetItem.md)) |
|  | [LabelAtStartOffset](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/3a65145c-ee58-3203-a3d5-5badd293c3bd.htm) | Gets or sets a boolean value that specifies whether the labels are shown at start offset of the band.  (Inherited from [SectionViewBandSetItem](../Autodesk.Civil.DatabaseServices.Styles/SectionViewBandSetItem.md)) |
|  | [Location](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b376a22b-b935-0ad3-436a-a42cced328c5.htm) | Gets the position of the band, either the top or bottom of the view.  (Inherited from [BandSetItem](../Autodesk.Civil.DatabaseServices.Styles/BandSetItem.md)) |
|  | [MajorInterval](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2f0060f4-61f4-4159-8d69-ce0227915c43.htm) | Gets or sets the band major interval distances for views.  (Inherited from [SectionViewBandSetItem](../Autodesk.Civil.DatabaseServices.Styles/SectionViewBandSetItem.md)) |
|  | [MinorInterval](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/c3d87d65-d504-de0a-0463-b0c1d910550c.htm) | Gets or sets the band minor interval distances for views.  (Inherited from [SectionViewBandSetItem](../Autodesk.Civil.DatabaseServices.Styles/SectionViewBandSetItem.md)) |
|  | [SampleLineId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/c1ea3cc7-256e-d859-1559-5fd399856a08.htm) | Gets the parent SampleLine of current SectionView. |
|  | [Section1Id](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/7c5a0934-bf41-76f6-86c1-ea14f5d43db6.htm) | Gets or sets the ObjectId of Section1 that supplies the data for the band. |
|  | [Section2Id](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f8142f07-b5a6-68eb-5548-738d36199f13.htm) | Gets or sets the ObjectId of Section2 that supplies the data for the band. |
|  | [ShowLabels](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/e58dcdeb-cb89-96f7-c9b9-cc49d3587580.htm) | Gets or sets a boolean value that specifies whether the labels are shown on the band.  (Inherited from [BandSetItem](../Autodesk.Civil.DatabaseServices.Styles/BandSetItem.md)) |
|  | [StaggerLabel](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/fd0c218b-c52a-3b2e-c210-72c29fbda371.htm) | Gets or sets the location of the label staggering line.  (Inherited from [BandSetItem](../Autodesk.Civil.DatabaseServices.Styles/BandSetItem.md)) |
|  | [StaggerLineHeight](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/4597e60a-5707-8334-19fc-020d1bef4688.htm) | Gets or sets the height of the label stagger line.  1. Thrown when the Band type is not ProfileData or SectionData. 2. Thrown when the StaggerLabel is NAMESPACE\_CIVILSTYLE::StaggerLabelType::None.   (Inherited from [BandSetItem](../Autodesk.Civil.DatabaseServices.Styles/BandSetItem.md)) |
|  | [Weeding](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5e5a99bc-d28a-e0a3-cd7c-d1adc3688941.htm) | Gets or sets a double value that specifies the label exclusion distance.  (Inherited from [BandSetItem](../Autodesk.Civil.DatabaseServices.Styles/BandSetItem.md)) |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
