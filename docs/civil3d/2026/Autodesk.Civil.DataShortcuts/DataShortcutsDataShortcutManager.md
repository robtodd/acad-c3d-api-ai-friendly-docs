## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DataShortcutsDataShortcutsDataShortcutManager\
\
\
**Namespace:** [Autodesk.Civil.DataShortcuts](_index.md)\
**Assembly:** AeccDataShortcutMgd (in AeccDataShortcutMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public class DataShortcutManager : IDisposable
```

#### VB

```
Public Class DataShortcutManager
	Implements IDisposable
```

#### C++

```
public ref class DataShortcutManager : IDisposable
```

The DataShortcutsDataShortcutManager type exposes the following members.

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [CreatePartialReferenceSurface](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b00b6497-2ab8-b693-af38-371388495815.htm) | Creates a partial reference surface with a specified boundary in the host drawing according to the host database, source drawing file name, surface name, and boundary object ID. |
|  | [CreateReference](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6d9b0abc-ef2a-2a36-f112-eaa9c1d4b70f.htm) | Create Data Reference entity at host drawing according to index of entity in data shortcut project. |
|  | [Dispose](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0fb61dd9-9af6-c233-5fef-06b129f9ed0f.htm) | Releases all resources used by the DataShortcutsDataShortcutManager |
|  | [GetCurrentlySelectedItemsIndexList](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/13756b9e-0c3e-0af5-e4ed-11dd834622c8.htm) |  |
|  | [GetDependentItemsIndexList](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f4d2cb32-c430-6df5-d8a0-7d3cea20804a.htm) |  |
|  | [GetDirectChildrenItemsIndexList](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1ebe5609-3abc-97e5-a778-263d8f6b640a.htm) |  |
|  | [GetExportableItemAt](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e4307a3c-bf37-009b-4be9-09fd87b26951.htm) | This method is used to get the information of an exportable object. Not only itself, but also its parent, direct children, recursive children and dependent objects. |
|  | [GetExportableItemsCount](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c878dbf9-f765-4326-ecc0-c9105fb27e11.htm) |  |
|  | [GetItemNameAt](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/db5dafcc-12d0-a101-d7b1-290db873d505.htm) |  |
|  | [GetParentItemIndex](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/75e11e7d-e7c7-f7d2-9f27-e252025515f1.htm) |  |
|  | [GetPublishedItemAt](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/97d660ad-b059-56a6-465f-d65ab5b97db8.htm) | This method is used to get the information of a Data Shortcut from current Data Shortcut project. API users can get the information: what is the name of the Data Shortcut, where is the expected source drawing and whether it is broken or not. |
|  | [GetPublishedItemsCount](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/63b2e013-f486-d387-83f2-c3f64e32ccce.htm) | This method is used to get the number of all Data Shortcuts from current Data Shortcut project. |
|  | [GetRecursiveChildrenItemsIndexList](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/429bd377-2653-81c9-bb91-927ed270dbc5.htm) |  |
|  | [HasExpired](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ea38ae72-7faa-f134-d01d-306c99d77cff.htm) |  |
|  | [IsItemAtIndexAlreadyPublished](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d2743d8e-fa38-5844-9189-ebe723ff7f1d.htm) |  |
|  | [RepairBrokenDataShortcut(Int32, String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6f24474f-1fb8-f8a3-39ba-ad9f624faab9.htm) | This method is used to repair the broken Data Shortcut. A broken Data Shortcut is the one which source drawing or source entity can not be found. This method only try to repair the specified broken Data Shortcut. |
|  | [RepairBrokenDataShortcut(Int32, String, Boolean)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3ea80756-6dbb-f65c-55d8-1418326aca4f.htm) | This method is used to repair the broken Data Shortcut. A broken Data Shortcut is the one which source drawing or source entity can not be found. If autoRepairOther == true and the specified broken Data Shortcut can be repaired successfully, we will try to repair all other broken Data Shortcuts with the same source drawing. |
|  | [SetSelectItemAtIndex](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ce7bb287-6e31-d4b9-52a4-a811357d4776.htm) |  |

## See Also

#### Reference

[Autodesk.Civil.DataShortcuts Namespace](_index.md)
