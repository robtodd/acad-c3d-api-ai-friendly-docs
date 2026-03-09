This class encapsulates a point description key set.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            [Autodesk.Civil.DatabaseServicesDBObject](DBObject.md)\
              Autodesk.Civil.DatabaseServicesPointDescriptionKeySet\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public class PointDescriptionKeySet : DBObject
```

#### VB

```
Public Class PointDescriptionKeySet
	Inherits DBObject
```

#### C++

```
public ref class PointDescriptionKeySet : public DBObject
```

The PointDescriptionKeySet type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f85d82b8-ee0e-aad0-e206-59b3ca466dfb.htm) | Gets the Application associated with the DBObject. Not implemented.  (Inherited from [DBObject](DBObject.md)) |
|  | [Count](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/4915f777-3fe6-0e78-cabd-d525c0e9787a.htm) | Returns the number of PointDescriptionKey objects in the set. |
|  | [Description](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/382b5594-e8ce-5125-679e-79053902c674.htm) | Gets or sets the description.  (Inherited from [DBObject](DBObject.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/872a64f4-e143-849d-43bd-302528e0cbac.htm) | Gets the Document associated with the DBObject. Not implemented.  (Inherited from [DBObject](DBObject.md)) |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/1a75c963-badb-6408-4c7d-4ced62451b84.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [DBObject](DBObject.md)) |
|  | [Item](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f96bd436-a1c7-9d65-7f12-cd8fbce0ba60.htm) |  |
|  | [Name](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/5c5690ac-8373-64e2-d70e-2f2c8e729eb8.htm) | Gets or sets the name.  (Inherited from [DBObject](DBObject.md)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Add](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ada847b1-1ebf-784f-9cb8-d11bef9ee494.htm) | Adds a new PointDescriptionKey object to the PointDescriptionKeySet. |
|  | [Clear](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/bca34ad4-1701-f9df-8fa7-07bdd1530ca9.htm) | Removes all PointDescriptionKey objects from the PointDescriptionKeySet. |
|  | [Contains(ObjectId)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/bef90f7f-460c-2597-939a-33636ade6d3f.htm) | Determines whether an element specified by ObjectId is in the collection. |
|  | [Contains(String)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/6edd245a-6889-327f-1682-24473d83a03d.htm) | Determines whether an element specified by name is in the collection. |
|  | [GetPointDescriptionKeyIds](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/387fdf0f-bf69-f941-c7b0-07368ad8dd22.htm) | Gets the ObjectIdCollection of PointDescriptionKey objects in the drawing. |
|  | [Remove](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/d8313f0f-ec8d-d59f-ef58-86ad1c018dd2.htm) | Removes a PointDescriptionKey object from the PointDescriptionKeySet. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
