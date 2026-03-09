Defines how a pipe appears in plan, profile, section, and 3D view.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            [Autodesk.Civil.DatabaseServicesDBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)\
              [Autodesk.Civil.DatabaseServices.StylesStyleBase](StyleBase.md)\
                Autodesk.Civil.DatabaseServices.StylesPipeStyle\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class PipeStyle : StyleBase
```

#### VB

```
Public NotInheritable Class PipeStyle
	Inherits StyleBase
```

#### C++

```
public ref class PipeStyle sealed : public StyleBase
```

The PipeStyle type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f85d82b8-ee0e-aad0-e206-59b3ca466dfb.htm) | Gets the Application associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [CreateBy](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1179ac4a-7c00-621c-b8e6-095957e502c4.htm) | Gets or Sets the "Created by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateCreated](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/cf920906-27f1-f000-c883-c653a0f53715.htm) | Gets the "Date created" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateModified](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a71dd911-26ea-71ab-9d32-14b339d8ab33.htm) | Gets the "Date modified" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Description](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/382b5594-e8ce-5125-679e-79053902c674.htm) | Gets or sets the description.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/872a64f4-e143-849d-43bd-302528e0cbac.htm) | Gets the Document associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1a75c963-badb-6408-4c7d-4ced62451b84.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [ModifiedBy](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ba8986c2-24cf-5f8f-8eff-4ed49b9fbc13.htm) | Gets the "Modified by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/95ddfb29-1f21-cb76-e3d5-a3a94d376332.htm) | Sets the "Name" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [PlanOption](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/3d40beef-c6a4-d431-3836-780b6c9a7669.htm) | Gets the object that defines the appearance of the pipe in a 2D plan view. |
|  | [ProfileOption](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/98571864-3bda-87f1-fc9b-c01483242afd.htm) | Gets the object that defines the appearance of the pipe in a profile view. |
|  | [SectionCrossingHatch](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/36a62004-3190-8e31-efd3-d734f95bab12.htm) | Gets or sets the PipeHatchOptions object that specifies the style for the inside walls of pipe crossings displayed in section view. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [CopyAsSibling](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/df096840-3077-60d3-8091-c960eaad5cfd.htm) | Copy the current style and add it to the parent node as a sibling.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [ExportTo(Database, StyleConflictResolverType)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2efdddc4-7813-8c83-fa66-315b3a895ca7.htm) | Exports the current style to another drawing.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [GetDisplayStyleModel](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/125520f4-2973-2588-355b-31b8aad6bcb2.htm) | Gets the DisplayStyle object that defines the Model style. |
|  | [GetDisplayStylePlan](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6b54c597-b702-5baa-f49c-64d54fe22a1d.htm) | Gets the DisplayStyle object that defines the Plan style for the component indicated by the specified PipeDisplayStylePlanType value. |
|  | [GetDisplayStyleProfile](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/93da11f0-64c2-3c83-6a4c-dd985a32a6f2.htm) | Gets the DisplayStyle object that defines the Profile style for the component indicated by the specified PipeDisplayStyleProfileType value. |
|  | [GetDisplayStyleSection](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/d915c92c-102b-5d2e-fb0d-a643112282fe.htm) | Gets the DisplayStyle object that defines the Section style for the component indicated by the specified PipeDisplayStyleSectionType value. |
|  | [GetHatchStylePlan](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/7fe1a0c4-5880-c050-5a35-eafa8bf87d8a.htm) | Gets the HatchDisplayStyle object that defines the Plan style. |
|  | [GetHatchStyleProfile](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/acba8599-1a8a-d9ac-aaeb-8710fac82826.htm) | Gets the HatchDisplayStyle object that defines the Profile style for the component indicated by the specified PipeHatchStyleProfileType value. |
|  | [GetHatchStyleSection](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f249866d-00a9-9478-511a-c4e8645c2e9a.htm) | Gets the HatchDisplayStyle object that defines the Section style. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
