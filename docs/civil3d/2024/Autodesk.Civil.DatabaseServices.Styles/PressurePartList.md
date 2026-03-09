This class defines the list of pressure network parts (pipes, fittings and appurtenances)
used to layout pressure networks.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            [Autodesk.Civil.DatabaseServicesDBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)\
              [Autodesk.Civil.DatabaseServices.StylesStyleBase](StyleBase.md)\
                Autodesk.Civil.DatabaseServices.StylesPressurePartList\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccPressurePipesMgd (in AeccPressurePipesMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class PressurePartList : StyleBase
```

#### VB

```
Public NotInheritable Class PressurePartList
	Inherits StyleBase
```

#### C++

```
public ref class PressurePartList sealed : public StyleBase
```

The PressurePartList type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f85d82b8-ee0e-aad0-e206-59b3ca466dfb.htm) | Gets the Application associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [Catalog](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/e3e0d5e7-1bd6-22ae-5f40-257e9d082401.htm) |  |
|  | [CatalogGuid](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/7f3c3f3c-3744-b31a-8336-59296a438987.htm) |  |
|  | [CreateBy](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/1179ac4a-7c00-621c-b8e6-095957e502c4.htm) | Gets or Sets the "Created by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateCreated](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/cf920906-27f1-f000-c883-c653a0f53715.htm) | Gets the "Date created" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateModified](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/a71dd911-26ea-71ab-9d32-14b339d8ab33.htm) | Gets the "Date modified" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Description](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/382b5594-e8ce-5125-679e-79053902c674.htm) | Gets or sets the description.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/872a64f4-e143-849d-43bd-302528e0cbac.htm) | Gets the Document associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/1a75c963-badb-6408-4c7d-4ced62451b84.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [ModifiedBy](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ba8986c2-24cf-5f8f-8eff-4ed49b9fbc13.htm) | Gets the "Modified by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/95ddfb29-1f21-cb76-e3d5-a3a94d376332.htm) | Sets the "Name" string for the style. (Inherited from [StyleBase](StyleBase.md)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [AddPart](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/794b85c4-848e-69ed-2452-466d503388c6.htm) |  |
|  | [CopyAsSibling](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/df096840-3077-60d3-8091-c960eaad5cfd.htm) | Copy the current style and add it to the parent node as a sibling.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [ExportTo(Database, StyleConflictResolverType)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/2efdddc4-7813-8c83-fa66-315b3a895ca7.htm) | Exports the current style to another drawing.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [GetAvailablePartLists](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/d33cf9d1-2615-53b7-127d-c98d6e5aa5ed.htm) |  |
|  | [GetCategories](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/344de44f-833d-8457-fb55-d84a0312c04b.htm) |  |
|  | [GetPart](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/20ecaca6-374b-4736-0184-a68cecf29d42.htm) |  |
|  | [GetPartCategories(PressurePartDomainType, PressurePartContextType)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/4f43e3be-a475-d5f5-d388-85c3c95b6bab.htm) |  |
|  | [GetPartCategories(PressurePartType, PressurePartContextType)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/0a661e95-368b-7855-ca3b-a4002323b7e8.htm) |  |
|  | [GetParts(PressurePartDomainType)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/cdbe555d-5e99-25b0-c856-b75d4a5b567c.htm) |  |
|  | [GetParts(PressurePartType)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ca3a1db8-f817-cd40-78e9-9aef9c8992b6.htm) |  |
|  | [GetPartTypes](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ed070c48-7420-4060-e404-2f1e897ad87f.htm) |  |
|  | [RemovePart](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/70abc315-cb4e-f321-7fe1-90ee01d26bd1.htm) |  |
|  | [UpdatePart](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/eaf4b821-13ff-5240-3e47-aee557e5f0ac.htm) |  |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
