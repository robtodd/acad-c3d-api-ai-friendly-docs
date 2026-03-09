Defines how a pipe interference appears in plan, profile, section, and 3D view.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            [Autodesk.Civil.DatabaseServicesDBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)\
              [Autodesk.Civil.DatabaseServices.StylesStyleBase](StyleBase.md)\
                Autodesk.Civil.DatabaseServices.StylesInterferenceStyle\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class InterferenceStyle : StyleBase
```

#### VB

```
Public NotInheritable Class InterferenceStyle
	Inherits StyleBase
```

#### C++

```
public ref class InterferenceStyle sealed : public StyleBase
```

The InterferenceStyle type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [AbsoluteModelSize](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/cdc98f7e-a118-4321-d0db-7d9295e7e70b.htm) | Gets or sets the absolute model size. |
|  | [Application](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f85d82b8-ee0e-aad0-e206-59b3ca466dfb.htm) | Gets the Application associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [CreateBy](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1179ac4a-7c00-621c-b8e6-095957e502c4.htm) | Gets or Sets the "Created by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateCreated](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/cf920906-27f1-f000-c883-c653a0f53715.htm) | Gets the "Date created" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateModified](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a71dd911-26ea-71ab-9d32-14b339d8ab33.htm) | Gets the "Date modified" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Description](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/382b5594-e8ce-5125-679e-79053902c674.htm) | Gets or sets the description.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/872a64f4-e143-849d-43bd-302528e0cbac.htm) | Gets the Document associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [DrawingScaleModelSize](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/fe2249bf-48b5-090b-2dee-5670b9fc01e1.htm) | Gets or sets the drawing scale model size. |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1a75c963-badb-6408-4c7d-4ced62451b84.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [MarkerStyle](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/4f039847-9966-217b-2358-7b4a030d21fa.htm) | Gets or sets the marker style. |
|  | [ModelOptions](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b096194a-9e50-4cc9-bbda-ca18f851b028.htm) | Gets or sets the model options, TrueSolid or Sphere. |
|  | [ModelSizeOptions](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2f05bdd3-17ca-1a75-a815-ca33fd774fec.htm) | Gets or sets the model size options, UseAbsoluteUnits or UseDrawingScale. |
|  | [ModelSizeType](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/d36b0a7e-aba8-76ab-96b2-df1534f3f04f.htm) | Gets or sets the interference size type, SolidExtents or UserDefined. |
|  | [ModifiedBy](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ba8986c2-24cf-5f8f-8eff-4ed49b9fbc13.htm) | Gets the "Modified by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/95ddfb29-1f21-cb76-e3d5-a3a94d376332.htm) | Sets the "Name" string for the style. (Inherited from [StyleBase](StyleBase.md)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [CopyAsSibling](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/df096840-3077-60d3-8091-c960eaad5cfd.htm) | Copy the current style and add it to the parent node as a sibling.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [ExportTo(Database, StyleConflictResolverType)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2efdddc4-7813-8c83-fa66-315b3a895ca7.htm) | Exports the current style to another drawing.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [GetDisplayStyleModel](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/4983b1b9-2608-e4da-5118-828d0cde6143.htm) | Gets the DisplayStyle object that defines the model style for the component indicated by the specified InterferenceDisplayStyleType value. |
|  | [GetDisplayStylePlan](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/0ac75b71-a2ac-0de1-18d4-0153c7a7cd77.htm) | Gets the DisplayStyle object that defines the Plan style for the component indicated by the specified InterferenceDisplayStyleType value. |
|  | [GetDisplayStyleSection](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6ece01bf-c05e-51a2-cb98-8ebd02b87934.htm) | Gets the DisplayStyle object that defines the Section style for the component indicated by the specified InterferenceDisplayStyleType value. |

## Example

####

```
 1ObjectId intStyleId;
 2intStyleId = doc.Styles.InterferenceStyles.Add("Interference style 01");
 3InterferenceStyle oIntStyle = ts.GetObject(intStyleId, OpenMode.ForWrite) as InterferenceStyle;
 4// Draw a symbol of a violet X with circle with a specified
 5// drawing size at the points of intersection.
 6oIntStyle.GetDisplayStylePlan(InterferenceDisplayStyleType.Symbol).Visible = true;
 7ObjectId markerStyleId = oIntStyle.MarkerStyle;
 8MarkerStyle oMarkerStyle = ts.GetObject(markerStyleId, OpenMode.ForWrite) as MarkerStyle;
 9oMarkerStyle.MarkerType = MarkerDisplayType.UseCustomMarker;
10oMarkerStyle.CustomMarkerStyle = CustomMarkerType.CustomMarkerX;
11oMarkerStyle.CustomMarkerSuperimposeStyle = CustomMarkerSuperimposeType.Circle;
12oMarkerStyle.MarkerDisplayStylePlan.Color = Color.FromColorIndex(ColorMethod.ByAci, 200);
13oMarkerStyle.MarkerDisplayStylePlan.Visible = true;
14oMarkerStyle.SizeType = MarkerSizeType.AbsoluteUnits;
15oMarkerStyle.MarkerSize = 5.5;
16
17// Hide any model display at intersection points.
18oIntStyle.GetDisplayStyleModel(InterferenceDisplayStyleType.Solid).Visible = false;
```

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
