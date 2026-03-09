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
                  Autodesk.Civil.DatabaseServices.StylesSectionSegmentBandStyle\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class SectionSegmentBandStyle : BandStyle
```

#### VB

```
Public NotInheritable Class SectionSegmentBandStyle
	Inherits BandStyle
```

#### C++

```
public ref class SectionSegmentBandStyle sealed : public BandStyle
```

The SectionSegmentBandStyle type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f85d82b8-ee0e-aad0-e206-59b3ca466dfb.htm) | Gets the Application associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [BandHeight](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/84b41eea-74c4-5fd2-b058-4491ddf33409.htm) | Gets or sets the height of the band used in the title.  (Inherited from [BandStyle](BandStyle.md)) |
|  | [BandType](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a86c9e0f-f78e-8170-2b90-3fea69c99698.htm) | Gets the BandType enum value that specifies the type of data band data.  (Overrides [BandStyleBandType](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/de3e847b-69c1-979a-a0cb-0b31894e9940.htm)) |
|  | [CreateBy](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1179ac4a-7c00-621c-b8e6-095957e502c4.htm) | Gets or Sets the "Created by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateCreated](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/cf920906-27f1-f000-c883-c653a0f53715.htm) | Gets the "Date created" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateModified](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a71dd911-26ea-71ab-9d32-14b339d8ab33.htm) | Gets the "Date modified" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Description](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/382b5594-e8ce-5125-679e-79053902c674.htm) | Gets or sets the description.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/872a64f4-e143-849d-43bd-302528e0cbac.htm) | Gets the Document associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1a75c963-badb-6408-4c7d-4ced62451b84.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [ModifiedBy](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ba8986c2-24cf-5f8f-8eff-4ed49b9fbc13.htm) | Gets the "Modified by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/95ddfb29-1f21-cb76-e3d5-a3a94d376332.htm) | Sets the "Name" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [OffsetFromBand](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/9985920f-4627-63a1-8ebf-4ff11198133d.htm) | Gets or sets the distance between the title box and the left side of the data band.  (Inherited from [BandStyle](BandStyle.md)) |
|  | [SegmentLabelsTickStyle](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/0c9e0aca-5d8c-e48a-cd18-1d8d647392d4.htm) | Gets the band section data tick style at the segment labels. |
|  | [SegmentsLabelStyleId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a6dbd1cc-9968-cb7a-c0de-e9fa2d1745cf.htm) | Gets the band section data label style id at the segment labels. |
|  | [Text](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6031053c-95f6-12f5-ae81-2bc8725705d5.htm) | Gets or sets the current title text.  (Inherited from [BandStyle](BandStyle.md)) |
|  | [TextBoxPosition](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1642fd9e-ddcf-1239-2c59-f975e742f425.htm) | Gets or sets the text box position of the band title.  (Inherited from [BandStyle](BandStyle.md)) |
|  | [TextBoxWidth](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/276beb82-4a0a-291e-6109-c5c69b0b37ea.htm) | Gets or sets the width of the box that contains the text of the band title.  (Inherited from [BandStyle](BandStyle.md)) |
|  | [TextHeight](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/aa9f9c21-215c-3181-1bad-94eba578fc53.htm) | Gets or sets the height of the band title text in plot units.  (Inherited from [BandStyle](BandStyle.md)) |
|  | [TextLocation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/209d10c9-eeab-7d74-23dd-694dfbf6cd8f.htm) | Gets or sets the band title text location.  (Inherited from [BandStyle](BandStyle.md)) |
|  | [TextStyle](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/8770dae6-00f7-c089-4b16-2e72e19a153b.htm) | Gets or sets the string name of the AutoCAD text style for the band.  (Inherited from [BandStyle](BandStyle.md)) |
|  | [TitleTextLabelStyleId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/dc0a25c6-c2fe-eff3-d1c7-2f06497b3d63.htm) | Gets the band profile data title text label style.  (Overrides [BandStyleTitleTextLabelStyleId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/7f67b3b7-8944-b33f-eebc-b412a47b978d.htm)) |
|  | [WeedingFactor](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f8c772bd-ee66-03eb-99fa-e96a7116c56b.htm) | Gets or sets the band weeding factor.  (Inherited from [BandStyle](BandStyle.md)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [CopyAsSibling](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/df096840-3077-60d3-8091-c960eaad5cfd.htm) | Copy the current style and add it to the parent node as a sibling.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [ExportTo(Database, StyleConflictResolverType)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2efdddc4-7813-8c83-fa66-315b3a895ca7.htm) | Exports the current style to another drawing.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [GetDisplayStylePlan](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/023f79f8-fd1a-3327-e0c3-abef09a545d1.htm) | Gets the DisplayStyle object that specifies plan display properties for the SectionalSegment component. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
