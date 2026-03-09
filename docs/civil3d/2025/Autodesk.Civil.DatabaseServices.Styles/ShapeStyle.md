Used to control the visual style of various roadway shape objects. Also used to style ProfileView ProfileHatchArea objects. ShapeStyle objects defined for a drawing are kept in the
CivilDocument::Styles::ShapeStyles collection.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            [Autodesk.Civil.DatabaseServicesDBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)\
              [Autodesk.Civil.DatabaseServices.StylesStyleBase](StyleBase.md)\
                [Autodesk.Civil.DatabaseServices.StylesSubassemblySubentityStyle](SubassemblySubentityStyle.md)\
                  Autodesk.Civil.DatabaseServices.StylesShapeStyle\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class ShapeStyle : SubassemblySubentityStyle
```

#### VB

```
Public NotInheritable Class ShapeStyle
	Inherits SubassemblySubentityStyle
```

#### C++

```
public ref class ShapeStyle sealed : public SubassemblySubentityStyle
```

The ShapeStyle type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f85d82b8-ee0e-aad0-e206-59b3ca466dfb.htm) | Gets the Application associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [AreaFillHatchDisplayStyleModel](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/d36bd686-31ab-f158-f0d2-36390177f547.htm) | **Obsolete.** |
|  | [AreaFillHatchDisplayStylePlan](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5f08cbc5-90bc-087d-12f1-2315541ffd74.htm) | **Obsolete.** |
|  | [CreateBy](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1179ac4a-7c00-621c-b8e6-095957e502c4.htm) | Gets or Sets the "Created by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateCreated](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/cf920906-27f1-f000-c883-c653a0f53715.htm) | Gets the "Date created" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateModified](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a71dd911-26ea-71ab-9d32-14b339d8ab33.htm) | Gets the "Date modified" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Description](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/382b5594-e8ce-5125-679e-79053902c674.htm) | Gets or sets the description.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/872a64f4-e143-849d-43bd-302528e0cbac.htm) | Gets the Document associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1a75c963-badb-6408-4c7d-4ced62451b84.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [ModifiedBy](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ba8986c2-24cf-5f8f-8eff-4ed49b9fbc13.htm) | Gets the "Modified by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/95ddfb29-1f21-cb76-e3d5-a3a94d376332.htm) | Sets the "Name" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [StyleType](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/996c5f41-5302-7976-f279-0f70cceb8512.htm) | (Overrides [SubassemblySubentityStyleStyleType](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ee129300-c83f-60cf-189e-f9f77ee59fc1.htm)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [CopyAsSibling](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/df096840-3077-60d3-8091-c960eaad5cfd.htm) | Copy the current style and add it to the parent node as a sibling.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [ExportTo(Database, StyleConflictResolverType)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2efdddc4-7813-8c83-fa66-315b3a895ca7.htm) | Exports the current style to another drawing.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [GetDisplayStyleModel](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/025e0ae8-2655-1de3-f5d7-90ee8a1dd0df.htm) | Gets the DisplayStyle object that specifies model display properties. |
|  | [GetDisplayStylePlan](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/4268d632-3b36-ff04-22c6-4526c3cb7f04.htm) | Gets the DisplayStyle object that specifies plan display properties. |
|  | [GetDisplayStyleProfile](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/56d50104-c9cd-b713-103c-f55adc3d15e1.htm) | Gets the DisplayStyle object that specifies profile display properties. |
|  | [GetDisplayStyleSection](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/bedd680d-4d26-8606-ea3b-3d343f326430.htm) | Gets the DisplayStyle object that specifies section display properties. |
|  | [GetHatchDisplayStyleModel](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/17e611d5-b508-52e3-6f2b-6b217769335d.htm) | Gets the HatchDisplayStyle object that specifies model display properties. |
|  | [GetHatchDisplayStylePlan](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b3f6dc52-5fb1-fff4-d428-311480472ffa.htm) | Gets the HatchDisplayStyle object that specifies plan display properties. |
|  | [GetHatchDisplayStyleProfile](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b50c3769-6ead-cb62-9cff-99b510330083.htm) | Gets the HatchDisplayStyle object that specifies profile display properties. |
|  | [GetHatchDisplayStyleSection](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/cb560a20-f949-81ad-bb3b-846eca52fd4f.htm) | Gets the HatchDisplayStyle object that specifies section display properties. |

## Example

####

```
 1// Create a new shape style and change it so that it has
 2// an orange border and a yellow hatch fill.
 3objId = doc.Styles.ShapeStyles.Add("Style3");
 4ShapeStyle oShapeStyle = ts.GetObject(objId, OpenMode.ForWrite) as ShapeStyle;
 5// 50 = yellow
 6oShapeStyle.GetDisplayStylePlan(ShapeDisplayStyleType.AreaFill).Color = Color.FromColorIndex(ColorMethod.ByAci, 50);
 7oShapeStyle.GetDisplayStylePlan(ShapeDisplayStyleType.AreaFill).Visible = true;
 8//oShapeStyle. GetDisplayStylePlan(ShapeDisplayStyleType.Border). HatchType = HatchType.PreDefined;
 9// oShapeStyle.AreaFillHatchDisplayStylePlan.Pattern = "LINE";
10// 30 = orange
11oShapeStyle.GetDisplayStylePlan(ShapeDisplayStyleType.Border).Color = Color.FromColorIndex(ColorMethod.ByAci, 30);
12oShapeStyle.GetDisplayStylePlan(ShapeDisplayStyleType.Border).Visible = true;
13
14ts.Commit();
```

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
