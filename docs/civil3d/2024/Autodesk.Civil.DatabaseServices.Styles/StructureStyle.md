Specifies display properties for all structure objects in the drawing.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            [Autodesk.Civil.DatabaseServicesDBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)\
              [Autodesk.Civil.DatabaseServices.StylesStyleBase](StyleBase.md)\
                Autodesk.Civil.DatabaseServices.StylesStructureStyle\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class StructureStyle : StyleBase
```

#### VB

```
Public NotInheritable Class StructureStyle
	Inherits StyleBase
```

#### C++

```
public ref class StructureStyle sealed : public StyleBase
```

The StructureStyle type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f85d82b8-ee0e-aad0-e206-59b3ca466dfb.htm) | Gets the Application associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [CreateBy](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/1179ac4a-7c00-621c-b8e6-095957e502c4.htm) | Gets or Sets the "Created by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateCreated](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/cf920906-27f1-f000-c883-c653a0f53715.htm) | Gets the "Date created" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateModified](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/a71dd911-26ea-71ab-9d32-14b339d8ab33.htm) | Gets the "Date modified" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Description](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/382b5594-e8ce-5125-679e-79053902c674.htm) | Gets or sets the description.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/872a64f4-e143-849d-43bd-302528e0cbac.htm) | Gets the Document associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/1a75c963-badb-6408-4c7d-4ced62451b84.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [ModelOption](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/2eb8661e-3b3c-f5d9-e029-89c9334af11b.htm) | Gets the object that defines the appearance of the Structure in a model view. |
|  | [ModifiedBy](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ba8986c2-24cf-5f8f-8eff-4ed49b9fbc13.htm) | Gets the "Modified by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/95ddfb29-1f21-cb76-e3d5-a3a94d376332.htm) | Sets the "Name" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [PlanOption](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/210cc2b5-4f43-ea67-9767-8b42285f0dda.htm) | Gets the object that defines the appearance of the Structure in a 2D plan view. |
|  | [ProfileOption](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/db1dcac2-cb81-8900-d3b6-e70408c5e92a.htm) | Gets the object that defines the appearance of the Structure in a profile view. |
|  | [SectionOption](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/3da6d42d-7682-116a-8206-f6467298981f.htm) | Gets the object that defines the appearance of the Structure in a section view. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [CopyAsSibling](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/df096840-3077-60d3-8091-c960eaad5cfd.htm) | Copy the current style and add it to the parent node as a sibling.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [ExportTo(Database, StyleConflictResolverType)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/2efdddc4-7813-8c83-fa66-315b3a895ca7.htm) | Exports the current style to another drawing.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [GetDisplayStyleModel](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/d4f52109-0c06-3d3f-61f5-c707b7881eb5.htm) | Gets the DisplayStyle object that defines the Model style. |
|  | [GetDisplayStylePlan](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/fd9fdd3f-7370-5c53-a39b-4890734c8263.htm) | Gets the DisplayStyle object that defines the Plan style for the component indicated by the specified StructureDisplayStylePlanType value. |
|  | [GetDisplayStyleProfile](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/1000ae0d-020a-e08d-f3aa-72b3061708d4.htm) | Gets the DisplayStyle object that defines the Profile style for the component indicated by the specified StructureDisplayStyleProfileType value. |
|  | [GetDisplayStyleSection](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/50456c6c-cf38-0354-1ad0-5085e17ed086.htm) | Gets the DisplayStyle object that defines the Section style for the component indicated by the specified StructureDisplayStyleSectionType value. |
|  | [GetHatchStylePlan](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/c79a5512-65e7-ae5e-2b7e-180c1ee2d634.htm) | Gets the HatchDisplayStyle object that defines the Plan style. |
|  | [GetHatchStyleProfile](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/bbb74b6d-34e1-a775-3247-cbeb45cfbb6c.htm) | Gets the HatchDisplayStyle object that defines the Profile style for the component indicated by the specified StructureHatchStyleProfileType value. |
|  | [GetHatchStyleSection](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/3ef919fa-fe4d-c8e4-6505-bac4ac5efb09.htm) | Gets the HatchDisplayStyle object that defines the Section style. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
