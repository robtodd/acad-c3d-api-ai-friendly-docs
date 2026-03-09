The class to describe CantView object style.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            [Autodesk.Civil.DatabaseServicesDBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)\
              [Autodesk.Civil.DatabaseServices.StylesStyleBase](StyleBase.md)\
                Autodesk.Civil.DatabaseServices.StylesCantViewStyle\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class CantViewStyle : StyleBase
```

#### VB

```
Public NotInheritable Class CantViewStyle
	Inherits StyleBase
```

#### C++

```
public ref class CantViewStyle sealed : public StyleBase
```

The CantViewStyle type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f85d82b8-ee0e-aad0-e206-59b3ca466dfb.htm) | Gets the Application associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [AxisBottomMajorTickInterval](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5c9950b8-4807-63d6-c22f-b4d36769a86b.htm) | Gets or sets the value to specify the spacing of major ticks on the horizontal axis at bottom. |
|  | [AxisTopMajorTickInterval](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6012514e-451d-333a-c300-6316f1fccd20.htm) | Gets or sets the value to specify the spacing of major ticks on the horizontal axis at top. |
|  | [CreateBy](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1179ac4a-7c00-621c-b8e6-095957e502c4.htm) | Gets or Sets the "Created by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateCreated](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/cf920906-27f1-f000-c883-c653a0f53715.htm) | Gets the "Date created" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateModified](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a71dd911-26ea-71ab-9d32-14b339d8ab33.htm) | Gets the "Date modified" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Description](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/382b5594-e8ce-5125-679e-79053902c674.htm) | Gets or sets the description.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/872a64f4-e143-849d-43bd-302528e0cbac.htm) | Gets the Document associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1a75c963-badb-6408-4c7d-4ced62451b84.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [ModifiedBy](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ba8986c2-24cf-5f8f-8eff-4ed49b9fbc13.htm) | Gets the "Modified by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/95ddfb29-1f21-cb76-e3d5-a3a94d376332.htm) | Sets the "Name" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [UseFullHeightTick](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/88f419d8-47f4-b36a-663a-3fcf239c94eb.htm) | Gets or sets the full height tick. |
|  | [UseSmallTicksAtBottom](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/7701868a-3a07-aa83-9e71-c77e6d82edad.htm) | Gets or sets the value to specify whether to select the tick location at bottom. |
|  | [UseSmallTicksAtMiddle](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/07da1a71-e1ef-330d-bfc2-5ed81079efb0.htm) | Gets or sets the value to specify whether to select the tick location at middle. |
|  | [UseSmallTicksAtTop](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/801a37ad-57f7-61a9-937a-3cd79dff5d83.htm) | Gets or sets the value to specify whether to select the tick location at top. |
|  | [VerticalExaggeration](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/25385595-2adf-3c37-eeaa-8b5ad8a9af5b.htm) | Gets or sets the vertical exaggeration for cant view. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [CopyAsSibling](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/df096840-3077-60d3-8091-c960eaad5cfd.htm) | Copy the current style and add it to the parent node as a sibling.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [ExportTo(Database, StyleConflictResolverType)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2efdddc4-7813-8c83-fa66-315b3a895ca7.htm) | Exports the current style to another drawing.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [GetDisplayStylePlan](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/92800670-7b55-f4b0-f6e2-e11cf0f82941.htm) | Gets the DisplayStyle object that specifies plan display properties for the Cant component. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
