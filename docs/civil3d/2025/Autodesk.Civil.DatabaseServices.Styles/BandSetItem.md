This class encapsulates a single view data band, serves as a base class for the band item in the profile/section view.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServices.StylesBandSetItem\
    [Autodesk.Civil.DatabaseServices.StylesProfileViewBandSetItem](ProfileViewBandSetItem.md)\
    [Autodesk.Civil.DatabaseServices.StylesSectionViewBandSetItem](SectionViewBandSetItem.md)\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public abstract class BandSetItem
```

#### VB

```
Public MustInherit Class BandSetItem
```

#### C++

```
public ref class BandSetItem abstract
```

The BandSetItem type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [BandStyleId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/40f2fd49-c04e-c41b-0724-c225444065f2.htm) | Gets the style ObjectId for the band. |
|  | [BandType](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/32d2950f-10a4-937e-d516-48c48a0b215e.htm) | Gets the data band type. |
|  | [Gap](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/75742f6f-3eda-831c-f64e-dc1ec9ec6c13.htm) | Gets or sets the distance between the current data band and the adjacent view grid or data band. |
|  | [Location](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b376a22b-b935-0ad3-436a-a42cced328c5.htm) | Gets the position of the band, either the top or bottom of the view. |
|  | [MajorInterval](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/e007c007-a216-8209-98bf-23510e26b8a5.htm) | Gets or sets the band major interval distances for views. |
|  | [MinorInterval](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/7f5137bd-8263-0491-cb6b-3776b66e8a27.htm) | Gets or sets the band minor interval distances for views. |
|  | [ShowLabels](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/e58dcdeb-cb89-96f7-c9b9-cc49d3587580.htm) | Gets or sets a boolean value that specifies whether the labels are shown on the band. |
|  | [StaggerLabel](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/fd0c218b-c52a-3b2e-c210-72c29fbda371.htm) | Gets or sets the location of the label staggering line. |
|  | [StaggerLineHeight](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/4597e60a-5707-8334-19fc-020d1bef4688.htm) | Gets or sets the height of the label stagger line.  1. Thrown when the Band type is not ProfileData or SectionData. 2. Thrown when the StaggerLabel is NAMESPACE\_CIVILSTYLE::StaggerLabelType::None. |
|  | [Weeding](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5e5a99bc-d28a-e0a3-cd7c-d1adc3688941.htm) | Gets or sets a double value that specifies the label exclusion distance. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
