Settings that specify defaults for Points Creation.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        Autodesk.Civil.SettingsSettingsCmdCreatePointsSettingsCmdPointsCreation\
\
\
**Namespace:** [Autodesk.Civil.Settings](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class SettingsCmdPointsCreation : TreeOidWrapper
```

#### VB

```
Public NotInheritable Class SettingsCmdPointsCreation
	Inherits TreeOidWrapper
```

#### C++

```
public ref class SettingsCmdPointsCreation sealed : public TreeOidWrapper
```

The SettingsCmdCreatePointsSettingsCmdPointsCreation type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [DefaultDescription](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/9417494b-4621-2d44-a2c9-f6ba8a40c7f4.htm) | Gets or sets the description that is automatically assigned by the point creation commands when Prompt For Descriptions is set to Automatic. |
|  | [DefaultElevation](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ab8e6636-44de-595d-18e9-cfad6fd4d48f.htm) | Gets or sets the elevation automatically assigned by the point creation commands when the Prompt For Elevations setting is set to Automatic. |
|  | [DisableDescriptionKeys](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/312fa095-13c5-799f-d137-5dc4942e5fa8.htm) | Gets or sets whether description key matching occurs during point creation. |
|  | [EchoCoordinatesToCommandLine](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/96b7397d-ba2d-3eea-d1a9-ebfb58da3ce6.htm) | Gets or sets whether description key matching occurs during point creation. |
|  | [GeographicCoordinates](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/56c6a26f-b402-289e-1b0a-3c6fd4dccf4a.htm) | Gets or sets the order in which geographic coordinates are displayed on the command line during point creation. |
|  | [GridCoordinates](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/6e5d43e6-d5e2-e328-de99-fc86f94d6cf8.htm) | Gets or sets the order in which grid coordinates are displayed on the command line during point creation. |
|  | [LocalCoordinates](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/9f8792bd-b93a-7037-5196-88cbf4eb6f69.htm) | Gets or sets the order and format used to display local coordinates on the command line during point creation. |
|  | [MatchOnDescriptionParameters](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/656aff1d-18af-ce21-8732-8bbf82b2bad5.htm) | Gets or sets whether parameters are used in description key matching to rotate and scale the point symbol. |
|  | [PromptForDescriptions](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/b44f5310-fe31-bb84-e71a-0ffff478b0ca.htm) | Gets or sets how descriptions are assigned during point creation. |
|  | [PromptForElevations](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/cc9816b0-1436-aae1-044f-6eeda108681b.htm) | Gets or sets how elevations are assigned point creation. |
|  | [PromptForPointNames](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/bb1ba4fa-379c-b221-7fdf-064c7d1fc8d7.htm) | Gets or sets how point names are entered during point creation. |

## See Also

#### Reference

[Autodesk.Civil.Settings Namespace](_index.md)
