List of pipe network parts (pipes and structures) used for a particular drawing.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            [Autodesk.Civil.DatabaseServicesDBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)\
              [Autodesk.Civil.DatabaseServices.StylesStyleBase](StyleBase.md)\
                Autodesk.Civil.DatabaseServices.StylesPartsList\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class PartsList : StyleBase
```

#### VB

```
Public NotInheritable Class PartsList
	Inherits StyleBase
```

#### C++

```
public ref class PartsList sealed : public StyleBase
```

The PartsList type exposes the following members.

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
|  | [ItemInt32](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/e77df6d6-cf49-2366-1d2a-ab25ba6e3680.htm) |  |
|  | [ItemString](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/c2fa9117-68c4-23de-a7c4-ee3bd665c19c.htm) |  |
|  | [ModifiedBy](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ba8986c2-24cf-5f8f-8eff-4ed49b9fbc13.htm) | Gets the "Modified by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/95ddfb29-1f21-cb76-e3d5-a3a94d376332.htm) | Sets the "Name" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [PartFamilyCount](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f1edfb06-5897-6565-48f8-e8114389731d.htm) | Gets the count of part families under this parts list. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [AddPartFamilyByDescription](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/de18b385-f510-9eea-fe39-700041e03bc9.htm) | Adds a part family referenced by unique description of current active catalog to this parts list. |
|  | [AddPartFamilyByGuid](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/daa269ac-6869-12cb-d693-b7d8daecc4fa.htm) | Adds a part family referenced by unique GUID of current active catalog to this parts list. A parts list can only hold parts from the same catalog. |
|  | [CopyAsSibling](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/df096840-3077-60d3-8091-c960eaad5cfd.htm) | Copy the current style and add it to the parent node as a sibling.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [ExportTo(Database, StyleConflictResolverType)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/2efdddc4-7813-8c83-fa66-315b3a895ca7.htm) | Exports the current style to another drawing.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [GetAvailablePartFamilies](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/cf0912f0-c237-1dd3-c294-621f621d559b.htm) | Gets available part families of the current active catalog. |
|  | [GetPartFamilyIdsByDomain](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/44cd5318-14f0-35ea-85d8-4267894cd27b.htm) | Gets the object id collection of part families of specified domain under this parts list. |
|  | [RemovePartFamily(ObjectId)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/02c11626-a6aa-5473-c962-076dd3fef91b.htm) | Remove a part family referenced by its object id from this parts list |
|  | [RemovePartFamily(String)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/acee415e-1a15-fd66-8c43-3f7bf4117457.htm) | Remove a part family referenced by unique description from this parts list. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
