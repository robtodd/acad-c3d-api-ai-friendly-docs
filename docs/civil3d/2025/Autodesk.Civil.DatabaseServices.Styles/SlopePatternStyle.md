A style that defines the pattern that represents a slope in a grading style.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            [Autodesk.Civil.DatabaseServicesDBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)\
              [Autodesk.Civil.DatabaseServices.StylesStyleBase](StyleBase.md)\
                Autodesk.Civil.DatabaseServices.StylesSlopePatternStyle\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class SlopePatternStyle : StyleBase
```

#### VB

```
Public NotInheritable Class SlopePatternStyle
	Inherits StyleBase
```

#### C++

```
public ref class SlopePatternStyle sealed : public StyleBase
```

The SlopePatternStyle type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f85d82b8-ee0e-aad0-e206-59b3ca466dfb.htm) | Gets the Application associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [Count](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/06a35cc9-8b3d-62b1-2c4c-57438b9f6bb8.htm) | Gets slope pattern style components' count. |
|  | [CreateBy](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1179ac4a-7c00-621c-b8e6-095957e502c4.htm) | Gets or Sets the "Created by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateCreated](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/cf920906-27f1-f000-c883-c653a0f53715.htm) | Gets the "Date created" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateModified](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a71dd911-26ea-71ab-9d32-14b339d8ab33.htm) | Gets the "Date modified" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Description](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/382b5594-e8ce-5125-679e-79053902c674.htm) | Gets or sets the description.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/872a64f4-e143-849d-43bd-302528e0cbac.htm) | Gets the Document associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1a75c963-badb-6408-4c7d-4ced62451b84.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [Item](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b9dd13dc-1087-898c-0499-0e8f4688fa89.htm) |  |
|  | [MinDisplayLength](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/d97edccc-7c68-56db-bd81-7895a67aabe7.htm) | Gets or sets the minimum slope length on which to display the slope pattern. |
|  | [ModifiedBy](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ba8986c2-24cf-5f8f-8eff-4ed49b9fbc13.htm) | Gets the "Modified by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/95ddfb29-1f21-cb76-e3d5-a3a94d376332.htm) | Sets the "Name" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [PreviewFeatureLength](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5811881e-1b0f-e3aa-2eb8-308918489b1c.htm) | Gets or sets the length of the feature line to display. |
|  | [PreviewSlope](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1cd3083e-e28a-4878-100c-1127546b47b8.htm) | Gets or sets the slope value to display. |
|  | [PreviewSlopeLength](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/7789f71b-cf2c-d73f-49ca-c59f1d75ef53.htm) | Gets or sets the length of the slope to display. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [AddComponent](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/9466f6ee-08ba-6ff8-6c36-4406dfd0da03.htm) | Adds a new component using the default parameters in a specified position. |
|  | [CopyAsSibling](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/df096840-3077-60d3-8091-c960eaad5cfd.htm) | Copy the current style and add it to the parent node as a sibling.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [CopyComponent](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/0f486ffc-af3f-a655-a5b1-a0977539e377.htm) | Copy a component and insert into the slope pattern style. |
|  | [ExportTo(Database, StyleConflictResolverType)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2efdddc4-7813-8c83-fa66-315b3a895ca7.htm) | Exports the current style to another drawing.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [RemoveAt](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/c32f740b-a750-3a4c-7693-2d697521f02e.htm) | Removes the component from the collection by the specified index. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
