Specifies section view group plot style settings.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            [Autodesk.Civil.DatabaseServicesDBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)\
              [Autodesk.Civil.DatabaseServices.StylesStyleBase](StyleBase.md)\
                Autodesk.Civil.DatabaseServices.StylesGroupPlotStyle\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class GroupPlotStyle : StyleBase
```

#### VB

```
Public NotInheritable Class GroupPlotStyle
	Inherits StyleBase
```

#### C++

```
public ref class GroupPlotStyle sealed : public StyleBase
```

The GroupPlotStyle type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [AlignType](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/3abdb501-e4f3-8913-106b-2aa539948728.htm) | Gets or sets the GroupPlotAlignType enum value that specifies how the section views are aligned. |
|  | [Application](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f85d82b8-ee0e-aad0-e206-59b3ca466dfb.htm) | Gets the Application associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [CellSizeType](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5a15f9e5-164a-7da0-1ef9-17feac8eb26f.htm) | Gets or sets the GroupPlotCellSizeType enum value that specifies cell size as either uniform or uniform row/column. |
|  | [CreateBy](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1179ac4a-7c00-621c-b8e6-095957e502c4.htm) | Gets or Sets the "Created by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateCreated](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/cf920906-27f1-f000-c883-c653a0f53715.htm) | Gets the "Date created" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateModified](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a71dd911-26ea-71ab-9d32-14b339d8ab33.htm) | Gets the "Date modified" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Description](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/382b5594-e8ce-5125-679e-79053902c674.htm) | Gets or sets the description.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/872a64f4-e143-849d-43bd-302528e0cbac.htm) | Gets the Document associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [GapBetweenPages](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6ef0e595-04ea-2271-31df-bd2947374f74.htm) | Gets of sets the plotted distance between each successive page in a multiple section view plot. |
|  | [GridHorizontalMajor](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/aebfc3e7-1617-4352-dcd0-581b5c7ef5b3.htm) | Gets or Sets the value of horizontal major plot area grid. |
|  | [GridHorizontalMinor](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/7e891066-cc45-cfed-b673-f0b4061ee743.htm) | Gets or Sets the value of horizontal minor plot area grid. |
|  | [GridVerticalMajor](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/0c062e37-f0cd-ec25-f578-407896c159be.htm) | Gets or Sets the value of vertical major plot area grid. |
|  | [GridVerticalMinor](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/9ec3e6c6-29a3-4aa6-00d6-a5b0eb944903.htm) | Gets or Sets the value of vertical minor plot area grid. |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1a75c963-badb-6408-4c7d-4ced62451b84.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [MaximumInColumn](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/725abb88-64de-a45d-eea8-473cfb973b63.htm) | Gets or sets the maximum number of cross section views plotted in a column before moving on to the next column. |
|  | [MaximumInRow](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/dd782889-65ce-9b65-3df6-70ce30ef765b.htm) | Gets or sets the maximum number of cross section views plotted in a row before moving on to the next row. |
|  | [ModifiedBy](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ba8986c2-24cf-5f8f-8eff-4ed49b9fbc13.htm) | Gets the "Modified by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/95ddfb29-1f21-cb76-e3d5-a3a94d376332.htm) | Sets the "Name" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [PlotRule](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/e750938b-f314-5596-3ff0-0da1aae3571f.htm) | Gets or sets the SectionViewPlotRuleType enum value that specifies whether to plot the section views by column or row. |
|  | [SpaceColumn](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b53786d9-6def-4e0a-dc9b-7363622f6054.htm) | Gets or sets the minimum number of major grid lines between columns of section views. |
|  | [SpaceRow](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/26687552-e25e-dd05-420b-64b572e21623.htm) | Gets or sets the minimum number of major grid lines between rows of section views. |
|  | [StartCorner](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/0cb16e08-09f3-4bf5-da42-50bb7b1b7c4c.htm) | Gets or sets the GroupPlotStartCornerType enum value that specifies the starting corner type for plotting the section views. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [CopyAsSibling](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/df096840-3077-60d3-8091-c960eaad5cfd.htm) | Copy the current style and add it to the parent node as a sibling.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [ExportTo(Database, StyleConflictResolverType)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2efdddc4-7813-8c83-fa66-315b3a895ca7.htm) | Exports the current style to another drawing.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [GetDisplayPlan](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/dfeb4a52-2c49-4c79-7745-c7993b5b0b10.htm) | Gets the DisplayStyle object that specifies plan display properties for the SheetStyle component. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
