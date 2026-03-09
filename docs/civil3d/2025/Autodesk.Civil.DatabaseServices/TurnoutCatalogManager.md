The TurnoutCatalogManager class, manage catalogs in the drawing.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesTurnoutCatalogManager\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class TurnoutCatalogManager
```

#### VB

```
Public NotInheritable Class TurnoutCatalogManager
```

#### C++

```
public ref class TurnoutCatalogManager sealed
```

The TurnoutCatalogManager type exposes the following members.

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [AddCatalog](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/7bb241a7-5970-fd4c-38df-489dcb15480d.htm) | Add catalog to the database. |
|  | [GetAllCatalogIds](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/8ad9b504-e787-1acc-b6e6-ddbca9cb70bd.htm) | Get all catalog ObjectIds from the database. |
|  | [GetCatalogByName](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b179708f-21a8-cdac-0dc8-3ac8914ce364.htm) | Get the catalog by name from the database. |
|  | [GetTurnoutCatalogManager](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/c4b5e57c-8aba-ab2d-86e4-a9c57c2e6d38.htm) |  |
|  | [RemoveAllUnusedCatalogs](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/9254c6b9-ab8e-a1ad-295b-a1b07a074494.htm) | Remove all unused catalogs from the database. |
|  | [RemoveCatalog](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/66e147fa-b4da-66fd-fea9-d84aaf60aeb6.htm) | Remove the catalog by catalog ObjectId. |
|  | [RemoveCatalogByName](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/50d72582-4974-582b-f0fb-64f64cf305a2.htm) | Remove the catalog by catalog name. |
|  | [UpdateCatalog](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/4cc855ed-078a-373c-600c-62b4e6deb0bf.htm) | Update the catalog by catalog file path. The new catalog requires to follow below conditions:  * The content is different. * The name is the same. * The unit is the same. * If the old catalog is in use, only support add models for the new catalog. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
