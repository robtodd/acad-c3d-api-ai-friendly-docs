The style object specifying characteristics for profile view horizontal geometry data bands.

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
                  Autodesk.Civil.DatabaseServices.StylesHorizontalGeometryBandStyle\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class HorizontalGeometryBandStyle : BandStyle
```

#### VB

```
Public NotInheritable Class HorizontalGeometryBandStyle
	Inherits BandStyle
```

#### C++

```
public ref class HorizontalGeometryBandStyle sealed : public BandStyle
```

The HorizontalGeometryBandStyle type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f85d82b8-ee0e-aad0-e206-59b3ca466dfb.htm) | Gets the Application associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [BandHeight](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/84b41eea-74c4-5fd2-b058-4491ddf33409.htm) | Gets or sets the height of the band used in the title.  (Inherited from [BandStyle](BandStyle.md)) |
|  | [BandType](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/eb753aa0-4fd8-533a-8de5-0057df72a191.htm) | Gets the BandType enum value that specifies the type of data band data.  (Overrides [BandStyleBandType](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/de3e847b-69c1-979a-a0cb-0b31894e9940.htm)) |
|  | [CreateBy](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1179ac4a-7c00-621c-b8e6-095957e502c4.htm) | Gets or Sets the "Created by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [CurveLabelStyleId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f871ccf5-ba7e-9584-42fb-aa2a7d8da967.htm) | Gets the band horizontal label style id at the curve. |
|  | [CurveTickStyle](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ccdf96b0-0cf9-6b4e-4599-9c325a6a73ca.htm) | Gets the band horizontal tick style at the curve. |
|  | [DateCreated](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/cf920906-27f1-f000-c883-c653a0f53715.htm) | Gets the "Date created" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateModified](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a71dd911-26ea-71ab-9d32-14b339d8ab33.htm) | Gets the "Date modified" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Description](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/382b5594-e8ce-5125-679e-79053902c674.htm) | Gets or sets the description.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/872a64f4-e143-849d-43bd-302528e0cbac.htm) | Gets the Document associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1a75c963-badb-6408-4c7d-4ced62451b84.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [ModifiedBy](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ba8986c2-24cf-5f8f-8eff-4ed49b9fbc13.htm) | Gets the "Modified by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/95ddfb29-1f21-cb76-e3d5-a3a94d376332.htm) | Sets the "Name" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [OffsetFromBand](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/9985920f-4627-63a1-8ebf-4ff11198133d.htm) | Gets or sets the distance between the title box and the left side of the data band.  (Inherited from [BandStyle](BandStyle.md)) |
|  | [PointOfIntersectionLabelStyleId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/fdfeaa50-ee9c-dda0-b3bc-50b748398ef1.htm) | Gets the band horizontal geometry point of intersection label style id. |
|  | [PointOfIntersectionTickStyle](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/60856eff-cb23-3c2d-7660-9e5dcd59501a.htm) | Gets the band horizontal tick style at the point of intersection. |
|  | [SchematicLineType](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/7410733a-9027-d03e-ec98-cb94e35841ef.htm) | Gets the band horizontal line type at the schematic. |
|  | [SpiralLabelStyleId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b699f82b-4101-cf1c-7361-c9ffb293ab3c.htm) | Gets the band horizontal geometry spiral label style id at the horizontal. |
|  | [SpiralTickStyle](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f49e6317-8469-e518-8ad5-6ae0edb73a13.htm) | Gets the band horizontal tick style at the spiral. |
|  | [TangentLabelStyleId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/70c2881c-7ddd-2e87-7f4d-0a693297ada8.htm) | Gets the band horizontal label style id at the tangent. |
|  | [TangentTickStyle](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2a3b590f-c4ed-4d7e-a5e8-522a14862acb.htm) | Gets the band horizontal tick style at the tangent. |
|  | [Text](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6031053c-95f6-12f5-ae81-2bc8725705d5.htm) | Gets or sets the current title text.  (Inherited from [BandStyle](BandStyle.md)) |
|  | [TextBoxPosition](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1642fd9e-ddcf-1239-2c59-f975e742f425.htm) | Gets or sets the text box position of the band title.  (Inherited from [BandStyle](BandStyle.md)) |
|  | [TextBoxWidth](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/276beb82-4a0a-291e-6109-c5c69b0b37ea.htm) | Gets or sets the width of the box that contains the text of the band title.  (Inherited from [BandStyle](BandStyle.md)) |
|  | [TextHeight](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/aa9f9c21-215c-3181-1bad-94eba578fc53.htm) | Gets or sets the height of the band title text in plot units.  (Inherited from [BandStyle](BandStyle.md)) |
|  | [TextLocation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/209d10c9-eeab-7d74-23dd-694dfbf6cd8f.htm) | Gets or sets the band title text location.  (Inherited from [BandStyle](BandStyle.md)) |
|  | [TextStyle](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/8770dae6-00f7-c089-4b16-2e72e19a153b.htm) | Gets or sets the string name of the AutoCAD text style for the band.  (Inherited from [BandStyle](BandStyle.md)) |
|  | [TitleTextLabelStyleId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6d70fa94-42b7-d078-53fd-27a928a7572d.htm) | Gets the band profile data title text label style.  (Overrides [BandStyleTitleTextLabelStyleId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/7f67b3b7-8944-b33f-eebc-b412a47b978d.htm)) |
|  | [WeedingFactor](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f8c772bd-ee66-03eb-99fa-e96a7116c56b.htm) | Gets or sets the band weeding factor.  (Inherited from [BandStyle](BandStyle.md)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [CopyAsSibling](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/df096840-3077-60d3-8091-c960eaad5cfd.htm) | Copy the current style and add it to the parent node as a sibling.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [ExportTo(Database, StyleConflictResolverType)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2efdddc4-7813-8c83-fa66-315b3a895ca7.htm) | Exports the current style to another drawing.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [GetDisplayStylePlan](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/bb57d508-15b4-8763-a9c7-025fe2510607.htm) | Gets the DisplayStyle object that specifies plan display properties for the HorizontalGeometry component. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
