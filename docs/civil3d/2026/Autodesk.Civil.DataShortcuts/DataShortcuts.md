## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DataShortcutsDataShortcuts\
\
\
**Namespace:** [Autodesk.Civil.DataShortcuts](_index.md)\
**Assembly:** AeccDataShortcutMgd (in AeccDataShortcutMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public class DataShortcuts : IDisposable
```

#### VB

```
Public Class DataShortcuts
	Implements IDisposable
```

#### C++

```
public ref class DataShortcuts : IDisposable
```

The DataShortcuts type exposes the following members.

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [AssociateDSProject(String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e833889f-7d25-8e4a-3915-fb7157b56b86.htm) | Associate a data shortcut project to current drawing. Current drawing will be saved after associating. The caller will set working folder to parent directory of the project path corresponding to the project id. The caller will set input project to active project. Please manually right-click "Refresh" under the "Data Shortcuts" node in C3D's "Prospector". |
|  | [AssociateDSProject(String, String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3eb07275-729e-c621-bc4f-411e792152db.htm) | Associate a data shortcut project to the input drawing file. Input drawing file will be saved after associating. The caller will set working folder to parent directory of the project path corresponding to the project id. The caller will set input project to active project. Please manually right-click "Refresh" under the "Data Shortcuts" node in C3D's "Prospector". |
|  | [AssociateDSProject(String, Database, Boolean)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6724e65f-a444-6f87-af30-e9e6a191c2ea.htm) | Associate a data shortcut project to the input drawing. The caller will set working folder to parent directory of the project path corresponding to the project id. The caller will set input project to active project. Please manually right-click "Refresh" under the "Data Shortcuts" node in C3D's "Prospector". |
|  | [CreateDataShortcutManager](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9aca1200-9226-9b42-4ddb-0d8d334706bf.htm) |  |
|  | [CreatePartialReferenceSurface](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/43aa1d97-9b37-1776-5160-a44ece08c216.htm) | Creates a partial reference surface with a specified boundary in the host drawing according to the host database, source drawing file name, surface name, and boundary object ID. |
|  | [CreateProjectFolder(String, Boolean)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4e179382-286c-3d73-16f3-236d16fa669e.htm) | Create a project folder with the given name. If the current project is set, please manually right-click "Refresh" under the "Data Shortcuts" node in C3D's "Prospector". |
|  | [CreateProjectFolder(String, String, Boolean)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e2cd5e39-c3b7-4f1d-9e02-83972e7c069a.htm) | Create a project folder with the given name and description. If the current project is set, please manually right-click "Refresh" under the "Data Shortcuts" node in C3D's "Prospector". |
|  | [CreateProjectFolder(String, String, String, Boolean)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5a24f0f7-760f-8f66-0132-c69c4b80d810.htm) | Create a project folder with the given name, description, and template path. If the current project is set, please manually right-click "Refresh" under the "Data Shortcuts" node in C3D's "Prospector". |
|  | [CreateReference(Database, Database, String, DataShortcutEntityType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6c8230e0-d8db-44a3-6079-b6d152962f02.htm) | Create Data Reference entity at host drawing according to host database, source database entity name of source drawing and Data Shortcut entity type. |
|  | [CreateReference(Database, String, String, DataShortcutEntityType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/07940801-80dc-1259-96d1-0554bd2c0664.htm) | Create Data Reference entity at host drawing according to host database, source drawing file name, entity name and Data Shortcut entity type. |
|  | [Dispose](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d2d70ffb-3835-1655-66b3-5c24bc226f4e.htm) | Releases all resources used by the DataShortcuts |
|  | [GetAllProjectFolders](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8cf4c939-ed4c-fa73-97a8-9a4b6cf7b72a.htm) |  |
|  | [GetAssociateShortcutProjectIdFromDrawing](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e49d17d7-517f-39ca-6d64-bfaade550527.htm) | Get associated project id according to input drawing. |
|  | [GetCurrentProjectFolder](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/afd554b4-c4fb-feb6-7517-9166920c8e7c.htm) |  |
|  | [GetDescriptionDataShorcutProjectFolder](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6b7d5210-a8bc-1a74-0e58-e9aec79c586d.htm) |  |
|  | [GetDescriptionDataShorcutProjectFolder(String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/53d9e65b-28f5-b525-016c-3b205580474b.htm) |  |
|  | [GetDSProjectId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ac862123-9b9b-41fb-4281-f5f856a5e89b.htm) | Get data shortcut project id according to project path. The caller will set working folder to parent directory of the project path. |
|  | [GetOtherProjectFolders](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/72c1a3cd-c702-eff0-4718-e09915dc73df.htm) |  |
|  | [GetWorkingFolder](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/054819aa-cee1-e20b-b255-d70f51386936.htm) |  |
|  | [RepairBrokenDRef(ObjectId, String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e30b3246-ee87-9449-dbd4-a33e1624cc01.htm) | A reference entity was broken means its referenced drawing or entity was not found. Update the broken reference entity's referenced drawing path with the target drawing path to fix the broken issue in host drawing. |
|  | [RepairBrokenDRef(ObjectId, String, Boolean)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/37be45f7-89d3-60df-6ee4-d3b5ee803402.htm) | A reference entity was broken means its referenced drawing or entity was not found. Update the broken reference entity's referenced drawing path with the target drawing path to fix the broken issue in host drawing. If autoRepairOther == true and the specified broken DRef can be repaired successfully, we will try to repair all other broken reference entities with the same source drawing. |
|  | [SaveDataShortcutManager](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c48d9cf8-b1e8-ce19-184c-b92a1d412089.htm) |  |
|  | [SetCurrentProjectFolder](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e20a7153-b8ae-30df-b275-a7381cab7b69.htm) |  |
|  | [SetWorkingFolder](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/aae9d148-3494-8d5d-ff3e-c0e2df61a191.htm) |  |
|  | [UpdatePartialReferenceSurface](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cd86a864-9aad-9d7a-597e-37f95ef5529f.htm) | Updates a partial reference surface in the host database after the user edits (adds, deletes, or changes) the reference boundary. |
|  | [Validate](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/38937c76-bb08-9474-6cac-5b7f04142cd3.htm) |  |

## See Also

#### Reference

[Autodesk.Civil.DataShortcuts Namespace](_index.md)
