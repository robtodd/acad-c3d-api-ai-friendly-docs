The class to describe superelevation object style.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            [Autodesk.Civil.DatabaseServicesDBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)\
              [Autodesk.Civil.DatabaseServices.StylesStyleBase](StyleBase.md)\
                Autodesk.Civil.DatabaseServices.StylesSuperelevationViewStyle\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class SuperelevationViewStyle : StyleBase
```

#### VB

```
Public NotInheritable Class SuperelevationViewStyle
	Inherits StyleBase
```

#### C++

```
public ref class SuperelevationViewStyle sealed : public StyleBase
```

The SuperelevationViewStyle type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f85d82b8-ee0e-aad0-e206-59b3ca466dfb.htm) | Gets the Application associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [AxisBottomMajorTickInterval](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a935f79b-a39f-87d9-d0a8-042cf66724b8.htm) | Gets or sets the value to specify the spacing of major ticks on the horizontal axis at bottom. |
|  | [AxisTopMajorTickInterval](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/85317c09-5edc-7e0b-1169-f24fee4bb824.htm) | Gets or sets the value to specify the spacing of major ticks on the horizontal axis at top. |
|  | [CreateBy](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1179ac4a-7c00-621c-b8e6-095957e502c4.htm) | Gets or Sets the "Created by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateCreated](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cf920906-27f1-f000-c883-c653a0f53715.htm) | Gets the "Date created" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateModified](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a71dd911-26ea-71ab-9d32-14b339d8ab33.htm) | Gets the "Date modified" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Description](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/382b5594-e8ce-5125-679e-79053902c674.htm) | Gets or sets the description.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/872a64f4-e143-849d-43bd-302528e0cbac.htm) | Gets the Document associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1a75c963-badb-6408-4c7d-4ced62451b84.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [ModifiedBy](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ba8986c2-24cf-5f8f-8eff-4ed49b9fbc13.htm) | Gets the "Modified by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/95ddfb29-1f21-cb76-e3d5-a3a94d376332.htm) | Sets the "Name" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [UseFullHeightTick](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ba1561f3-50cd-6717-6150-f901130eb47e.htm) | Gets or sets the full height tick. |
|  | [UseSmallTicksAtBottom](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/55099dcc-5ba3-f948-c5f1-0ded9421427b.htm) | Gets or sets the value to specify whether to select the tick location at bottom. |
|  | [UseSmallTicksAtMiddle](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/eac88eb6-f4f8-0fe8-e2d9-906a729a83ae.htm) | Gets or sets the value to specify whether to select the tick location at middle. |
|  | [UseSmallTicksAtTop](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f01dc933-2580-9a6f-4b73-43b6dfc5379d.htm) | Gets or sets the value to specify whether to select the tick location at top. |
|  | [VerticalUnitHeight](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/01c5c0b1-d9e1-2f14-10d7-f61be6e9fd8e.htm) | Gets or sets the vertical unit height for the view. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [CopyAsSibling](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/df096840-3077-60d3-8091-c960eaad5cfd.htm) | Copy the current style and add it to the parent node as a sibling.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [ExportTo(Database, StyleConflictResolverType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2efdddc4-7813-8c83-fa66-315b3a895ca7.htm) | Exports the current style to another drawing.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [GetDisplayStylePlan](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b4fa7ce5-0db3-ba87-997a-160bbd08c329.htm) | Gets the DisplayStyle object that specifies plan display properties for the superelevation component. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
