This class encapsulates the placement options for creating SectionViewGroup.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesSectionViewGroupCreationPlacementOptions\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public class SectionViewGroupCreationPlacementOptions
```

#### VB

```
Public Class SectionViewGroupCreationPlacementOptions
```

#### C++

```
public ref class SectionViewGroupCreationPlacementOptions
```

The SectionViewGroupCreationPlacementOptions type exposes the following members.

## Constructors

|  | Name | Description |
| --- | --- | --- |
|  | [SectionViewGroupCreationPlacementOptions](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5e0375f2-d200-1bda-4805-b9c29c74837b.htm) | Constructor for SectionViewGroupCreationPlacementOptions. |

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [LayoutName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a941b067-b565-9138-6356-463ca78f8ecf.htm) | Gets the layout name within template file path. |
|  | [PlacementOption](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bf475054-4ed0-27e8-0b22-127e4244e5bc.htm) | Gets the placement option type. |
|  | [TemplateFilePath](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/45947283-2b21-f47a-680d-4601f2791748.htm) | Gets the template file path. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [GetAvailableLayoutNames](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6855a2b3-3bed-9a8f-9b14-1bdc51475d34.htm) | Gets a string array that contains all the layouts of drawing in templateFilePath. |
|  | [UseDraftPlacement](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c6cfe90a-548e-a365-1c2c-a9b0ffeda97a.htm) | Make the section views in SectionViewGroup be created in a grid in model space without using a template. |
|  | [UseProductionPlacement](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4826c2b7-9b64-65df-937c-e0d811fac1f1.htm) | Specifies a drawing template with layout name for new SectionViewGroup which can be used for creating production-ready section sheets. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
