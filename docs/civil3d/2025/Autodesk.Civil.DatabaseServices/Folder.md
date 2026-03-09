This class encapsulates folder in the current drawing.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            [Autodesk.Civil.DatabaseServicesDBObject](DBObject.md)\
              Autodesk.Civil.DatabaseServicesFolder\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public class Folder : DBObject
```

#### VB

```
Public Class Folder
	Inherits DBObject
```

#### C++

```
public ref class Folder : public DBObject
```

The Folder type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f85d82b8-ee0e-aad0-e206-59b3ca466dfb.htm) | Gets the Application associated with the DBObject. Not implemented.  (Inherited from [DBObject](DBObject.md)) |
|  | [Description](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/382b5594-e8ce-5125-679e-79053902c674.htm) | Gets or sets the description.  (Inherited from [DBObject](DBObject.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/872a64f4-e143-849d-43bd-302528e0cbac.htm) | Gets the Document associated with the DBObject. Not implemented.  (Inherited from [DBObject](DBObject.md)) |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1a75c963-badb-6408-4c7d-4ced62451b84.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [DBObject](DBObject.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5c5690ac-8373-64e2-d70e-2f2c8e729eb8.htm) | Gets or sets the name.  (Inherited from [DBObject](DBObject.md)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [AddEntity](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/caf55547-1196-c37a-d6ac-36a67ebf30fb.htm) | Adds the Entity specified by entityId to the folder |
|  | [CreateFolder](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/8b69abcf-5434-f926-3478-007f0d30048a.htm) | Creates a child folder with the input folder name, return the created child folder ObjectId |
|  | [DeleteFolder](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/84b0c6b0-2aa1-822a-8458-48a3f50e507d.htm) | Deletes the folder |
|  | [GetFolder](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/e3a0f99d-1e12-598b-1bd2-1cce6202e9dc.htm) | Gets child folder ObjectId by name or path |
|  | [GetParent](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/81f88fb1-3120-40a3-4b5b-4d95df804ce4.htm) | Gets the parent folder ObjectId |
|  | [GetPath](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f277fc0b-c779-80eb-ff91-a5e481372e74.htm) | Gets a String containing the path relative to the root folder |
|  | [GetSubFolders](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/32f1be0b-4daa-516f-814d-ec27ca4f9d6f.htm) | Gets the ObjectIdCollection of Sub Folders |
|  | [RenameFolder](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6bf8142f-0206-c28d-ff7d-8ebf00c89566.htm) | Renames the folder |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
