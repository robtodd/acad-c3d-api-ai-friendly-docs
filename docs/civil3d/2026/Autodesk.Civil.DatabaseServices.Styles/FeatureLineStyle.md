Specifies default display and other characteristics for feature line features when they are created.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            [Autodesk.Civil.DatabaseServicesDBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)\
              [Autodesk.Civil.DatabaseServices.StylesStyleBase](StyleBase.md)\
                Autodesk.Civil.DatabaseServices.StylesFeatureLineStyle\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class FeatureLineStyle : StyleBase
```

#### VB

```
Public NotInheritable Class FeatureLineStyle
	Inherits StyleBase
```

#### C++

```
public ref class FeatureLineStyle sealed : public StyleBase
```

The FeatureLineStyle type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f85d82b8-ee0e-aad0-e206-59b3ca466dfb.htm) | Gets the Application associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [CreateBy](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1179ac4a-7c00-621c-b8e6-095957e502c4.htm) | Gets or Sets the "Created by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateCreated](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cf920906-27f1-f000-c883-c653a0f53715.htm) | Gets the "Date created" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateModified](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a71dd911-26ea-71ab-9d32-14b339d8ab33.htm) | Gets the "Date modified" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Description](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/382b5594-e8ce-5125-679e-79053902c674.htm) | Gets or sets the description.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/872a64f4-e143-849d-43bd-302528e0cbac.htm) | Gets the Document associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [FeatureLineDisplayStyleModel](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3e0e5029-d3eb-0f5d-aab9-2da1ef8dcd9d.htm) | **Obsolete.**  Gets the DisplayStyle property that specifies, for the feature line, such Model display styles as color, linetype, plotstyle, etc. |
|  | [FeatureLineDisplayStylePlan](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a74b81f0-10ff-204d-148c-2932f3e4add1.htm) | **Obsolete.**  Gets the DisplayStyle property that specifies, for the feature line, such Plan display styles as color, linetype, plotstyle, etc. |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1a75c963-badb-6408-4c7d-4ced62451b84.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [ModifiedBy](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ba8986c2-24cf-5f8f-8eff-4ed49b9fbc13.htm) | Gets the "Modified by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/95ddfb29-1f21-cb76-e3d5-a3a94d376332.htm) | Sets the "Name" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [ProfileBeginningVertexMarkerStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/240da7e4-eb17-9ade-117b-41c0b4574b4a.htm) | Gets or sets the object id of the profile beginning vertex marker style for the feature line style. |
|  | [ProfileBeginningVertexMarkerStyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e3f63e91-bfba-aff6-a3ef-02d91369387d.htm) | Gets or sets the name of the profile beginning vertex marker style for the feature line style. |
|  | [ProfileEndingVertexMarkerStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a8b216ab-3305-0a61-913f-9e32bb72e99e.htm) | Gets or sets the object id of the profile ending vertex marker style for the feature line style. |
|  | [ProfileEndingVertexMarkerStyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/817afde4-501e-976f-3519-87cec6950aa2.htm) | Gets or sets the name of the profile ending vertex marker style for the feature line style. |
|  | [ProfileInternalVertexMarkerStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/adbb4fef-2e77-984e-9a67-8cb3d55dfd78.htm) | Gets or sets the object id of the profile internal vertex marker style for the feature line style. |
|  | [ProfileInternalVertexMarkerStyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f64629de-3a92-4451-4676-63e5bc1d2dfd.htm) | Gets or sets the name of the profile internal vertex marker style for the feature line style. |
|  | [SectionMarkerDisplayStyleSection](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9b21f8ed-37c6-7660-beb3-ff5f8e41cb2b.htm) | **Obsolete.**  Gets the DisplayStyle property that specifies, for the section marker, such Section display styles as color, linetype, plotstyle, etc. |
|  | [SectionMarkerStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/480fbe78-2df7-7389-797a-245507c58416.htm) | Gets or sets the object id of the marker style for the feature line style. |
|  | [SectionMarkerStyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9f6519ee-8cc2-f7d1-a7d2-ce0e838d31be.htm) | Gets or sets the name of the marker style for the feature line style. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [CopyAsSibling](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/df096840-3077-60d3-8091-c960eaad5cfd.htm) | Copy the current style and add it to the parent node as a sibling.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [ExportTo(Database, StyleConflictResolverType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2efdddc4-7813-8c83-fa66-315b3a895ca7.htm) | Exports the current style to another drawing.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [GetDisplayStyleProfile](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/49d6f563-b146-bc94-9a6a-69fa5eb9cd07.htm) | Gets the DisplayStyle object that specifies profile display properties for the FeatureLine component. |
|  | [GetFeatureLineDisplayStyleModel](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/80bc3123-ef93-8185-757b-f1c865c2d452.htm) | Gets the DisplayStyle property that specifies, for the feature line, such Model display styles as color, linetype, plotstyle, etc. |
|  | [GetFeatureLineDisplayStylePlan](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4cd3bbb2-b9e0-0d71-8e9f-b29534de9ebb.htm) | Gets the DisplayStyle property that specifies, for the feature line, such Plan display styles as color, linetype, plotstyle, etc. |
|  | [GetSectionMarkerDisplayStyleSection](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/80342c58-64eb-8b6e-bef4-c67d36bd2287.htm) | Gets the DisplayStyle property that specifies, for the section marker, such Section display styles as color, linetype, plotstyle, etc. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
