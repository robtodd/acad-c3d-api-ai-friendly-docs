Specifies default display and other characteristics for grading features when they are created.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            [Autodesk.Civil.DatabaseServicesDBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)\
              [Autodesk.Civil.DatabaseServices.StylesStyleBase](StyleBase.md)\
                Autodesk.Civil.DatabaseServices.StylesGradingStyle\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class GradingStyle : StyleBase
```

#### VB

```
Public NotInheritable Class GradingStyle
	Inherits StyleBase
```

#### C++

```
public ref class GradingStyle sealed : public StyleBase
```

The GradingStyle type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f85d82b8-ee0e-aad0-e206-59b3ca466dfb.htm) | Gets the Application associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [CenterMarker](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/7bd1faf2-9c03-59ea-ab31-e6b90008ab31.htm) | Gets or Sets the MarkerSizeType enum value that specifies the size of the marker and how it is calculated. |
|  | [CreateBy](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1179ac4a-7c00-621c-b8e6-095957e502c4.htm) | Gets or Sets the "Created by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateCreated](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/cf920906-27f1-f000-c883-c653a0f53715.htm) | Gets the "Date created" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateModified](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a71dd911-26ea-71ab-9d32-14b339d8ab33.htm) | Gets the "Date modified" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Description](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/382b5594-e8ce-5125-679e-79053902c674.htm) | Gets or sets the description.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/872a64f4-e143-849d-43bd-302528e0cbac.htm) | Gets the Document associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [FixedSize](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/28a0f885-6b81-6edf-63c7-44e6f723abf6.htm) | Gets or sets the marker size that is specified in the current drawing units (usually feet or meters). |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1a75c963-badb-6408-4c7d-4ced62451b84.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [ModifiedBy](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ba8986c2-24cf-5f8f-8eff-4ed49b9fbc13.htm) | Gets the "Modified by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/95ddfb29-1f21-cb76-e3d5-a3a94d376332.htm) | Sets the "Name" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [PercentageOfScreen](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/dadbae58-0fce-d9ec-199b-d66fefa7b842.htm) | Gets or sets the current zoom level of the marker size. |
|  | [PlottedSize](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b3542de7-fb1f-090e-d088-3d42a32ba7f8.htm) | Gets or sets the marker size that is based on the current drawing scale(inches or millimeters). |
|  | [SlopePatternStyleId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f3222ef5-7ae5-d475-3199-7b3e77691206.htm) | Gets or sets the object id of the slope pattern style for the grading style. |
|  | [SlopePatternStyleName](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/dedc0859-d342-0d24-4c63-f14e05181c67.htm) | Gets or sets the name of the slope pattern style for the grading style. |
|  | [SlopeRangeMax](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/330d42ef-c7a4-bd67-3ec9-dc49d4e9196f.htm) | Gets or sets the maximum value of the slope value. |
|  | [SlopeRangeMin](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/9ed1e150-b659-d7e3-52fc-5964a11f209d.htm) | Gets or sets the minimum value of the slope value. |
|  | [UseSlopePatternStyle](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/01c06ef2-c278-5bfd-c038-b52425c6ac29.htm) | Gets or sets a bool value that specifies whether use a slope pattern style for the grading style. |
|  | [UseSlopeRange](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/0d912ed5-0bcc-5003-657a-b2bb41c2e503.htm) | Gets or sets a bool value that specifies whether the slope pattern is applied to a limited range of slope values. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [CopyAsSibling](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/df096840-3077-60d3-8091-c960eaad5cfd.htm) | Copy the current style and add it to the parent node as a sibling.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [ExportTo(Database, StyleConflictResolverType)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2efdddc4-7813-8c83-fa66-315b3a895ca7.htm) | Exports the current style to another drawing.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [GetDisplayStyleModel](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/686a3023-95f3-c82d-013b-949f0c74d08d.htm) | Gets the DisplayStyle object that specifies the grading component Model display color, layer, linetype, etc. |
|  | [GetDisplayStylePlan](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2c706efb-f98d-8712-f910-d5f1277248da.htm) | Gets the DisplayStyle object that specifies the grading component Plan display color, layer, linetype, etc. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
