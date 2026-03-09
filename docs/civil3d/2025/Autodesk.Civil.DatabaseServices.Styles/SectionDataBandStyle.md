The section data band style wrapper class.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            [Autodesk.Civil.DatabaseServicesDBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)\
              [Autodesk.Civil.DatabaseServices.StylesStyleBase](StyleBase.md)\
                [Autodesk.Civil.DatabaseServices.StylesBandStyle](BandStyle.md)\
                  Autodesk.Civil.DatabaseServices.StylesSectionDataBandStyle\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class SectionDataBandStyle : BandStyle
```

#### VB

```
Public NotInheritable Class SectionDataBandStyle
	Inherits BandStyle
```

#### C++

```
public ref class SectionDataBandStyle sealed : public BandStyle
```

The SectionDataBandStyle type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f85d82b8-ee0e-aad0-e206-59b3ca466dfb.htm) | Gets the Application associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [BandHeight](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/84b41eea-74c4-5fd2-b058-4491ddf33409.htm) | Gets or sets the height of the band used in the title.  (Inherited from [BandStyle](BandStyle.md)) |
|  | [BandType](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/146cb029-13b8-3141-a669-fffe82016fd7.htm) | Gets the BandType enum value that specifies the type of data band data.  (Overrides [BandStyleBandType](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/de3e847b-69c1-979a-a0cb-0b31894e9940.htm)) |
|  | [CenterlineLabelStyleId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/002e96f5-e795-1414-892d-5c9145c8301e.htm) | Gets the band section data label style id at the centerline. |
|  | [CenterlineTickStyle](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b3e3b2ee-7541-b695-559c-feddb0920960.htm) | Gets the band section data tick style at the centerline. |
|  | [CreateBy](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1179ac4a-7c00-621c-b8e6-095957e502c4.htm) | Gets or Sets the "Created by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateCreated](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/cf920906-27f1-f000-c883-c653a0f53715.htm) | Gets the "Date created" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateModified](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a71dd911-26ea-71ab-9d32-14b339d8ab33.htm) | Gets the "Date modified" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Description](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/382b5594-e8ce-5125-679e-79053902c674.htm) | Gets or sets the description.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/872a64f4-e143-849d-43bd-302528e0cbac.htm) | Gets the Document associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [GradeBreaksLabelStyleId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ce96a216-35b1-1a9b-a066-95dcadec6eda.htm) | Gets the band section data label style id at the grade breaks. |
|  | [GradeBreaksTickStyle](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2878c2bb-4c58-f37b-3d64-f6da323ffe56.htm) | Gets the band section data tick style at the grade breaks. |
|  | [IncrementalDistanceLabelStyleId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/585af48d-c51c-0557-a5ff-d66e3963f20d.htm) | Gets the band section data label style id at the incremental distance. |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1a75c963-badb-6408-4c7d-4ced62451b84.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [MajorIncrementLabelStyleId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5610711e-6586-2ea6-5e86-4e0a5b59c8f2.htm) | Gets the band section data label style id at the major increment. |
|  | [MajorIncrementTickStyle](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/7fc50dcc-1db2-ffe4-fd3e-9da01c089077.htm) | Gets the band section data tick style at the major increment. |
|  | [MinorIncrementLabelStyleId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6759a44d-6b82-4524-ff6c-2eef93c133ee.htm) | Gets the band section data label style id at the minor increment. |
|  | [MinorIncrementTickStyle](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/864ac1e3-144b-6b00-fb21-4273561da70c.htm) | Gets the band section data tick style at the minor increment. |
|  | [ModifiedBy](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ba8986c2-24cf-5f8f-8eff-4ed49b9fbc13.htm) | Gets the "Modified by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/95ddfb29-1f21-cb76-e3d5-a3a94d376332.htm) | Sets the "Name" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [OffsetFromBand](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/9985920f-4627-63a1-8ebf-4ff11198133d.htm) | Gets or sets the distance between the title box and the left side of the data band.  (Inherited from [BandStyle](BandStyle.md)) |
|  | [SampleLineVerticesLabelStyleId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/39fd81a0-f01b-c18b-9e3d-1d74cbf9dd57.htm) | Gets the band section data label style id at the sample line vertices. |
|  | [SampleLineVerticesTickStyle](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f88998d6-51ac-f061-0a54-3cd581603dda.htm) | Gets the band section data tick style at the sample line vertices. |
|  | [Text](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6031053c-95f6-12f5-ae81-2bc8725705d5.htm) | Gets or sets the current title text.  (Inherited from [BandStyle](BandStyle.md)) |
|  | [TextBoxPosition](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1642fd9e-ddcf-1239-2c59-f975e742f425.htm) | Gets or sets the text box position of the band title.  (Inherited from [BandStyle](BandStyle.md)) |
|  | [TextBoxWidth](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/276beb82-4a0a-291e-6109-c5c69b0b37ea.htm) | Gets or sets the width of the box that contains the text of the band title.  (Inherited from [BandStyle](BandStyle.md)) |
|  | [TextHeight](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/aa9f9c21-215c-3181-1bad-94eba578fc53.htm) | Gets or sets the height of the band title text in plot units.  (Inherited from [BandStyle](BandStyle.md)) |
|  | [TextLocation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/209d10c9-eeab-7d74-23dd-694dfbf6cd8f.htm) | Gets or sets the band title text location.  (Inherited from [BandStyle](BandStyle.md)) |
|  | [TextStyle](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/8770dae6-00f7-c089-4b16-2e72e19a153b.htm) | Gets or sets the string name of the AutoCAD text style for the band.  (Inherited from [BandStyle](BandStyle.md)) |
|  | [TitleTextLabelStyleId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2b91fd00-63b6-3a55-f74b-071b53e43853.htm) | Gets the band profile data title text label style.  (Overrides [BandStyleTitleTextLabelStyleId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/7f67b3b7-8944-b33f-eebc-b412a47b978d.htm)) |
|  | [WeedingFactor](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f8c772bd-ee66-03eb-99fa-e96a7116c56b.htm) | Gets or sets the band weeding factor.  (Inherited from [BandStyle](BandStyle.md)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [CopyAsSibling](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/df096840-3077-60d3-8091-c960eaad5cfd.htm) | Copy the current style and add it to the parent node as a sibling.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [ExportTo(Database, StyleConflictResolverType)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2efdddc4-7813-8c83-fa66-315b3a895ca7.htm) | Exports the current style to another drawing.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [GetDisplayStylePlan](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a52ccaa7-d85d-305f-8efb-4a40556a604a.htm) | Gets the DisplayStyle object that specifies plan display properties for the SectionData component. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
