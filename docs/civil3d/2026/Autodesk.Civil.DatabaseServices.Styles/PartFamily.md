Each Part is a member of a PartFamily containing all size variations for a given part.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            [Autodesk.Civil.DatabaseServicesDBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)\
              Autodesk.Civil.DatabaseServices.StylesPartFamily\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class PartFamily : DBObject
```

#### VB

```
Public NotInheritable Class PartFamily
	Inherits DBObject
```

#### C++

```
public ref class PartFamily sealed : public DBObject
```

The PartFamily type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f85d82b8-ee0e-aad0-e206-59b3ca466dfb.htm) | Gets the Application associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [BoundingShape](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/17468910-662d-df30-af6c-fdbe469a32dd.htm) | Gets the bounding shape type if the part is Structure, or it's undefined. |
|  | [Description](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3a391004-0e1b-ab9b-2d06-7e1733af99f4.htm) | Gets the part family description  (Overrides [DBObjectDescription](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/382b5594-e8ce-5125-679e-79053902c674.htm)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/872a64f4-e143-849d-43bd-302528e0cbac.htm) | Gets the Document associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [Domain](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/374b009d-62f8-9869-62c9-524c8e966bc2.htm) | Gets the part domain |
|  | [GUID](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9c735d5e-6430-44ae-d679-1a125dbfa149.htm) | Gets the GUID of the part family |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1a75c963-badb-6408-4c7d-4ced62451b84.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [ItemInt32](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/279ca94e-2c11-b2fb-4475-14035e3aa726.htm) |  |
|  | [ItemString](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bb3b679a-1d90-59bb-c542-026215c50910.htm) |  |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5c5690ac-8373-64e2-d70e-2f2c8e729eb8.htm) | Gets or sets the name.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [PartSizeCount](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e779fe47-6808-9375-f5b7-49774c25bf62.htm) | Gets count of part sizes under this part family |
|  | [PartSizeFilter](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a78924bf-ed0f-5652-1871-8f82d59df116.htm) | **Obsolete.**  Gets the part size filter record through which you can set the corresponding properties to specify what part sizes you want to have under this part family. |
|  | [PartType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e2cf66c3-86c6-163b-af47-f3447a215e27.htm) | Gets the part type |
|  | [SweptShape](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c3306dc4-5744-175c-7adf-1858467c882d.htm) | Gets the swept shape type if the part is Pipe, or it's undefined. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [AddPartSize](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/44e75564-cb98-fa31-5575-902566f88bc7.htm) | Adds part one or more part sizes to this part family. |
|  | [RemovePartSize(Int32)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0dd2fbd5-90eb-f34b-146b-9a866399f09d.htm) | Remove a part size at given index from this parts family. |
|  | [RemovePartSize(ObjectId)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cf26a7a0-7280-2214-ef25-29a3107b287b.htm) | Remove a part size of given object id from this parts family. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
