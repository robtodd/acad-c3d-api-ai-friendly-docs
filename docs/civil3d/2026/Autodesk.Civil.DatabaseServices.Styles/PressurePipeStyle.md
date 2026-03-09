This class defines how a pressure pipe appears in plan, profile and model view.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            [Autodesk.Civil.DatabaseServicesDBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)\
              [Autodesk.Civil.DatabaseServices.StylesStyleBase](StyleBase.md)\
                Autodesk.Civil.DatabaseServices.StylesPressurePipeStyle\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccPressurePipesMgd (in AeccPressurePipesMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class PressurePipeStyle : StyleBase
```

#### VB

```
Public NotInheritable Class PressurePipeStyle
	Inherits StyleBase
```

#### C++

```
public ref class PressurePipeStyle sealed : public StyleBase
```

The PressurePipeStyle type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f85d82b8-ee0e-aad0-e206-59b3ca466dfb.htm) | Gets the Application associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [CreateBy](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1179ac4a-7c00-621c-b8e6-095957e502c4.htm) | Gets or Sets the "Created by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateCreated](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cf920906-27f1-f000-c883-c653a0f53715.htm) | Gets the "Date created" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateModified](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a71dd911-26ea-71ab-9d32-14b339d8ab33.htm) | Gets the "Date modified" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Description](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/382b5594-e8ce-5125-679e-79053902c674.htm) | Gets or sets the description.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/872a64f4-e143-849d-43bd-302528e0cbac.htm) | Gets the Document associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1a75c963-badb-6408-4c7d-4ced62451b84.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [ModifiedBy](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ba8986c2-24cf-5f8f-8eff-4ed49b9fbc13.htm) | Gets the "Modified by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/95ddfb29-1f21-cb76-e3d5-a3a94d376332.htm) | Sets the "Name" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [PlanOption](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/120e4ca2-a34a-b398-9c9d-8a98930c27cf.htm) | Gets the object that defines the appearance of a pressure pipe in plan view. |
|  | [ProfileOption](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4a1de0ce-d7fb-313d-fa40-52c531319dff.htm) | Gets the object that defines the appearance of a pressure pipe in profile view. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [CopyAsSibling](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/df096840-3077-60d3-8091-c960eaad5cfd.htm) | Copy the current style and add it to the parent node as a sibling.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [ExportTo(Database, StyleConflictResolverType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2efdddc4-7813-8c83-fa66-315b3a895ca7.htm) | Exports the current style to another drawing.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [GetDisplayStyleModel](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a981f236-d832-9e74-214d-13713cd40722.htm) | Gets the DisplayStyle object that defines the Model style. |
|  | [GetDisplayStylePlan](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/70bd1f0c-048a-4875-6e18-f229f3742585.htm) | Gets the DisplayStyle object that defines the plan style. |
|  | [GetDisplayStyleProfile](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/83b030fc-814d-0312-fa20-7c49daa953fa.htm) | Gets the DisplayStyle object that defines the profile style. |
|  | [GetDisplayStyleSection](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e465fcb0-776b-6cfb-fa8b-9ef873b97b70.htm) | Gets the DisplayStyle object that defines the section style. |
|  | [GetHatchStylePlan](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0b55752d-335d-5a5f-58e5-a23df45981fa.htm) | Gets the HatchDisplayStyle object that defines the plan style. |
|  | [GetHatchStyleProfile](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1f9d12e6-1931-425b-b612-f363784fb341.htm) | Gets the HatchDisplayStyle object that defines the profile style. |
|  | [GetHatchStyleSection](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d57d8df4-1a84-fdec-5ef7-27cbfdbb8f95.htm) | Gets the HatchDisplayStyle object that defines the section style. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
