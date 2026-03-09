Sets the style of a marker. Markers are used to mark locations along Alignment objects or survey figures (SurveyFigure), and can also used to indicate interferences in pipe networks (InterferenceChecks).

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            [Autodesk.Civil.DatabaseServicesDBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)\
              [Autodesk.Civil.DatabaseServices.StylesStyleBase](StyleBase.md)\
                [Autodesk.Civil.DatabaseServices.StylesMarkerStyleBase](MarkerStyleBase.md)\
                  Autodesk.Civil.DatabaseServices.StylesMarkerStyle\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public class MarkerStyle : MarkerStyleBase
```

#### VB

```
Public Class MarkerStyle
	Inherits MarkerStyleBase
```

#### C++

```
public ref class MarkerStyle : public MarkerStyleBase
```

The MarkerStyle type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f85d82b8-ee0e-aad0-e206-59b3ca466dfb.htm) | Gets the Application associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [CreateBy](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1179ac4a-7c00-621c-b8e6-095957e502c4.htm) | Gets or Sets the "Created by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [CustomMarkerStyle](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/40e33a48-f64b-bb18-af42-da0446859c7b.htm) | Gets or sets a long value specifying a custom marker style.  (Inherited from [MarkerStyleBase](MarkerStyleBase.md)) |
|  | [CustomMarkerSuperimposeStyle](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/48e10ca4-14b5-7112-ac50-579375ca2651.htm) | Gets or sets the CustomMarkerSuperimposeType enum value that specifies the shape superimposed on the custom point style marker as either none, a circle, a square, or both square and circle.  (Inherited from [MarkerStyleBase](MarkerStyleBase.md)) |
|  | [DateCreated](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cf920906-27f1-f000-c883-c653a0f53715.htm) | Gets the "Date created" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateModified](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a71dd911-26ea-71ab-9d32-14b339d8ab33.htm) | Gets the "Date modified" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Description](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/382b5594-e8ce-5125-679e-79053902c674.htm) | Gets or sets the description.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/872a64f4-e143-849d-43bd-302528e0cbac.htm) | Gets the Document associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1a75c963-badb-6408-4c7d-4ced62451b84.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [MarkerDisplayStyleModel](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9cb0d83c-8e02-0da5-c8c2-cf00c6423abf.htm) | **Obsolete.**  Gets the DisplayStyle property that specifies the point style marker Model display styles such as color, linetype, plotstyle, etc.  (Inherited from [MarkerStyleBase](MarkerStyleBase.md)) |
|  | [MarkerDisplayStylePlan](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/80899cf5-4919-0f10-db04-e9c20fa581a2.htm) | **Obsolete.**  Gets the DisplayStyle property that specifies the point style marker Plan display styles such as color, linetype, plotstyle, etc.  (Inherited from [MarkerStyleBase](MarkerStyleBase.md)) |
|  | [MarkerDisplayStyleProfile](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/125678e3-2fae-4619-e852-cbbbf2ac30db.htm) | **Obsolete.**  Gets the marker display style for profile views. |
|  | [MarkerDisplayStyleSection](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d689b215-fb4d-1d2f-70b7-9138f55a0113.htm) | **Obsolete.**  Gets the marker display style for section views. |
|  | [MarkerFixedScale](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0f5eed7e-af2d-9ab5-b947-a1ea69585aba.htm) | Gets or sets a fixed scale used to scale the point symbol.  (Inherited from [MarkerStyleBase](MarkerStyleBase.md)) |
|  | [MarkerRotationAngle](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/636a5516-2fd1-e63d-1b37-2dec2bc36b14.htm) | Gets or sets the marker's rotation angle.  (Inherited from [MarkerStyleBase](MarkerStyleBase.md)) |
|  | [MarkerSize](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7b581a12-f812-5e05-b31f-e388f7bdbd4a.htm) | Gets or sets the marker size in drawing units.  (Inherited from [MarkerStyleBase](MarkerStyleBase.md)) |
|  | [MarkerSymbolName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c236872e-fc64-e792-3aed-e9139abd45bf.htm) | Gets or sets a string value that represents the marker symbol block name.  (Inherited from [MarkerStyleBase](MarkerStyleBase.md)) |
|  | [MarkerType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/12c87870-40ec-4f18-eee7-93e601b668cc.htm) | Gets or sets the marker type (point, symbol, vertical line, or custom). |
|  | [ModifiedBy](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ba8986c2-24cf-5f8f-8eff-4ed49b9fbc13.htm) | Gets the "Modified by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/95ddfb29-1f21-cb76-e3d5-a3a94d376332.htm) | Sets the "Name" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Orientation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7805eb8e-b341-ec35-6750-2a46e9cef1cd.htm) | Gets or sets the MarkerOrientationType enum value that defines how the marker rotation angle is applied.  (Inherited from [MarkerStyleBase](MarkerStyleBase.md)) |
|  | [SizeType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ee9fbbcb-08a1-8c51-f52e-aa8013156c32.htm) | Gets or sets the MarkerSizeType enum value that defines how the marker is sized, such as relative to screen, fixed scale, etc.  (Inherited from [MarkerStyleBase](MarkerStyleBase.md)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [CopyAsSibling](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/df096840-3077-60d3-8091-c960eaad5cfd.htm) | Copy the current style and add it to the parent node as a sibling.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [ExportTo(Database, StyleConflictResolverType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2efdddc4-7813-8c83-fa66-315b3a895ca7.htm) | Exports the current style to another drawing.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [GetMarkerDisplayStyleModel](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/30168807-f6c3-8ffb-d156-263f870cbb57.htm) | Gets the DisplayStyle property that specifies the point style marker Model display styles such as color, linetype, plotstyle, etc.  (Inherited from [MarkerStyleBase](MarkerStyleBase.md)) |
|  | [GetMarkerDisplayStylePlan](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f3fd0465-a114-5fc3-8adc-fdc5612b8033.htm) | Gets the DisplayStyle property that specifies the point style marker Plan display styles such as color, linetype, plotstyle, etc.  (Inherited from [MarkerStyleBase](MarkerStyleBase.md)) |
|  | [GetMarkerDisplayStyleProfile](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/82ec6041-6987-5290-981d-560bfbf8b057.htm) | Gets the marker display style for profile views. |
|  | [GetMarkerDisplayStyleSection](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4fc78d27-02f2-f9b8-e7ae-0c33cd3d7deb.htm) | Gets the marker display style for section views. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
