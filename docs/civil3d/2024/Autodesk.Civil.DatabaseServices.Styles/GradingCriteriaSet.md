A set of multiple related GradingCriteria objects.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            [Autodesk.Civil.DatabaseServicesDBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)\
              [Autodesk.Civil.DatabaseServices.StylesStyleBase](StyleBase.md)\
                Autodesk.Civil.DatabaseServices.StylesGradingCriteriaSet\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class GradingCriteriaSet : StyleBase
```

#### VB

```
Public NotInheritable Class GradingCriteriaSet
	Inherits StyleBase
```

#### C++

```
public ref class GradingCriteriaSet sealed : public StyleBase
```

The GradingCriteriaSet type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f85d82b8-ee0e-aad0-e206-59b3ca466dfb.htm) | Gets the Application associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [Count](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/34e0b11c-4da2-93a6-c62f-250689a21158.htm) | Gets the number of grading criteria in the current grading criteria set. |
|  | [CreateBy](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/1179ac4a-7c00-621c-b8e6-095957e502c4.htm) | Gets or Sets the "Created by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateCreated](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/cf920906-27f1-f000-c883-c653a0f53715.htm) | Gets the "Date created" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateModified](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/a71dd911-26ea-71ab-9d32-14b339d8ab33.htm) | Gets the "Date modified" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Description](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/382b5594-e8ce-5125-679e-79053902c674.htm) | Gets or sets the description.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/872a64f4-e143-849d-43bd-302528e0cbac.htm) | Gets the Document associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/1a75c963-badb-6408-4c7d-4ced62451b84.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [ItemInt32](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/aa434e7b-8a55-0781-86b3-fc449ba3ba7c.htm) |  |
|  | [ItemString](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f213c293-737a-b795-219b-612fd4630666.htm) |  |
|  | [ModifiedBy](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ba8986c2-24cf-5f8f-8eff-4ed49b9fbc13.htm) | Gets the "Modified by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/95ddfb29-1f21-cb76-e3d5-a3a94d376332.htm) | Sets the "Name" string for the style. (Inherited from [StyleBase](StyleBase.md)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [AddCriteria](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/6ccfbda9-09ff-390e-6671-6aa3b2c2e70f.htm) | Add a new grading criteria to the current set. |
|  | [CopyAsSibling](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/df096840-3077-60d3-8091-c960eaad5cfd.htm) | Copy the current style and add it to the parent node as a sibling.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [ExportTo(Database, StyleConflictResolverType)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/2efdddc4-7813-8c83-fa66-315b3a895ca7.htm) | Exports the current style to another drawing.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [GradingCriteriaIds](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/d7a53104-bfce-49d8-4ac3-a9307b252bfe.htm) | Gets the objectId collection of all grading criteria objects in the set. |
|  | [MoveCriteria(ObjectId, ObjectId)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/18a5fe91-fbe8-494b-b740-a6ea29c03ae2.htm) | Move a grading criteria from the current grading criteria set to another set by object id. |
|  | [MoveCriteria(String, String)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/9d13146a-9df9-bb23-88b5-784674ff8ed0.htm) | Move a grading criteria from the current grading criteria set to another set by name. |
|  | [RemoveCriteria(Int32)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/55b56e6c-d3b6-1674-4e5a-42388aea5e9a.htm) | Removes a grading criteria by index from the current grading criteria set. |
|  | [RemoveCriteria(String)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/06437a0a-d407-07b8-3a8a-443489b2b4eb.htm) | Removes a grading criteria by name from the current grading criteria set. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
