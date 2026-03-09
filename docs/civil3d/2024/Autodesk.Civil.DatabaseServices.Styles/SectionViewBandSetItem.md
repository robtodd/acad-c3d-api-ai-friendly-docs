Encapsulates a single section view data band.

## Inheritance Hierarchy

SystemObject\
  [Autodesk.Civil.DatabaseServices.StylesBandSetItem](BandSetItem.md)\
    Autodesk.Civil.DatabaseServices.StylesSectionViewBandSetItem\
      [Autodesk.Civil.DatabaseServicesSectionViewBandItem](../Autodesk.Civil.DatabaseServices/SectionViewBandItem.md)\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public class SectionViewBandSetItem : BandSetItem
```

#### VB

```
Public Class SectionViewBandSetItem
	Inherits BandSetItem
```

#### C++

```
public ref class SectionViewBandSetItem : public BandSetItem
```

The SectionViewBandSetItem type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [BandStyleId](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/127586b5-9ff4-b763-7a79-d84e52944c06.htm) | Gets the style ObjectId for the band.  (Overrides [BandSetItemBandStyleId](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/40f2fd49-c04e-c41b-0724-c225444065f2.htm)) |
|  | [BandType](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/32d2950f-10a4-937e-d516-48c48a0b215e.htm) | Gets the data band type.  (Inherited from [BandSetItem](BandSetItem.md)) |
|  | [Gap](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/75742f6f-3eda-831c-f64e-dc1ec9ec6c13.htm) | Gets or sets the distance between the current data band and the adjacent view grid or data band.  (Inherited from [BandSetItem](BandSetItem.md)) |
|  | [LabelAtEndOffset](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/b2dc8ddb-b57b-e950-c1c2-6b2b62cbd0e2.htm) | Gets or sets a boolean value that specifies whether the labels are shown at end offset of the band. |
|  | [LabelAtStartOffset](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/3a65145c-ee58-3203-a3d5-5badd293c3bd.htm) | Gets or sets a boolean value that specifies whether the labels are shown at start offset of the band. |
|  | [Location](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/b376a22b-b935-0ad3-436a-a42cced328c5.htm) | Gets the position of the band, either the top or bottom of the view.  (Inherited from [BandSetItem](BandSetItem.md)) |
|  | [MajorInterval](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/2f0060f4-61f4-4159-8d69-ce0227915c43.htm) | Gets or sets the band major interval distances for views.  (Overrides [BandSetItemMajorInterval](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/e007c007-a216-8209-98bf-23510e26b8a5.htm)) |
|  | [MinorInterval](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/c3d87d65-d504-de0a-0463-b0c1d910550c.htm) | Gets or sets the band minor interval distances for views.  (Overrides [BandSetItemMinorInterval](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/7f5137bd-8263-0491-cb6b-3776b66e8a27.htm)) |
|  | [ShowLabels](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/e58dcdeb-cb89-96f7-c9b9-cc49d3587580.htm) | Gets or sets a boolean value that specifies whether the labels are shown on the band.  (Inherited from [BandSetItem](BandSetItem.md)) |
|  | [StaggerLabel](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/fd0c218b-c52a-3b2e-c210-72c29fbda371.htm) | Gets or sets the location of the label staggering line.  (Inherited from [BandSetItem](BandSetItem.md)) |
|  | [StaggerLineHeight](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/4597e60a-5707-8334-19fc-020d1bef4688.htm) | Gets or sets the height of the label stagger line.  1. Thrown when the Band type is not ProfileData or SectionData. 2. Thrown when the StaggerLabel is NAMESPACE\_CIVILSTYLE::StaggerLabelType::None.   (Inherited from [BandSetItem](BandSetItem.md)) |
|  | [Weeding](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/5e5a99bc-d28a-e0a3-cd7c-d1adc3688941.htm) | Gets or sets a double value that specifies the label exclusion distance.  (Inherited from [BandSetItem](BandSetItem.md)) |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
