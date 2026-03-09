## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            [Autodesk.Civil.DatabaseServicesDBObject](DBObject.md)\
              Autodesk.Civil.DatabaseServicesCatchmentGroup\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class CatchmentGroup : DBObject
```

#### VB

```
Public NotInheritable Class CatchmentGroup
	Inherits DBObject
```

#### C++

```
public ref class CatchmentGroup sealed : public DBObject
```

The CatchmentGroup type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f85d82b8-ee0e-aad0-e206-59b3ca466dfb.htm) | Gets the Application associated with the DBObject. Not implemented.  (Inherited from [DBObject](DBObject.md)) |
|  | [Description](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/382b5594-e8ce-5125-679e-79053902c674.htm) | Gets or sets the description.  (Inherited from [DBObject](DBObject.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/872a64f4-e143-849d-43bd-302528e0cbac.htm) | Gets the Document associated with the DBObject. Not implemented.  (Inherited from [DBObject](DBObject.md)) |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/1a75c963-badb-6408-4c7d-4ced62451b84.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [DBObject](DBObject.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/5c5690ac-8373-64e2-d70e-2f2c8e729eb8.htm) | Gets or sets the name.  (Inherited from [DBObject](DBObject.md)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [AddCatchmentId](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ef745254-4d69-7d22-76cb-621a934d7373.htm) | Adds a catchment to this group. |
|  | [Create](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/40f5ba5c-789c-629c-ca77-1a50a76d8751.htm) | Creates a new catchment group and adds it to the database. Throws an error if a catchment group of the same name already exists |
|  | [GetAllCatchmentIds](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/eb501c15-39e7-13f7-8ee8-0bc9cf012ae2.htm) |  |
|  | [GetCatchmentId](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/29eb4a38-fb5d-2016-b9e4-6eed4dd2864b.htm) | Gets a catchment with the given name. Throws if it does not exist in this group. |
|  | [MoveCatchment](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/fbda9f4e-1590-2839-29ec-c2df4d30b61f.htm) | Moves a catchment to another catchment group. |
|  | [RemoveAllCatchments](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/8599aa8b-f08f-061e-6c35-3e1499768726.htm) | Deletes all catchments in this catchment group |
|  | [RemoveCatchmentId](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/344428e0-6282-fd80-27d3-24cdb0def932.htm) | Deletes a catchment and removes it from this group. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
