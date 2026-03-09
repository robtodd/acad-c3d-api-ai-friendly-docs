Specifies the prompting behavior of transparent commands across all features.
The formats used to prompt for grade and slope values are set using the Grade and
Slope ambient settings.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        Autodesk.Civil.SettingsSettingsAmbientSettingsTransparentCommands\
\
\
**Namespace:** [Autodesk.Civil.Settings](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class SettingsTransparentCommands : TreeOidWrapper
```

#### VB

```
Public NotInheritable Class SettingsTransparentCommands
	Inherits TreeOidWrapper
```

#### C++

```
public ref class SettingsTransparentCommands sealed : public TreeOidWrapper
```

The SettingsAmbientSettingsTransparentCommands type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [PromptFor3DPoints](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2d33b9c3-c812-ff3a-7ff1-c17003e2334a.htm) | Specifies the prompt sequence (X,Y or X, Y, Z) when creating a point in 3D. True (prompt for 3D points), False (no Z prompt) |
|  | [PromptForEastingThenNorthing](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ec25e3c2-e2d8-a9bb-a8c8-b0b996fa3d24.htm) | Specifies whether commands prompt for the Easting before the Northing: True (Easting first),False (Northing first) |
|  | [PromptForLongitudeThenLatitude](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/94cc48a5-368f-4c11-c7f1-afe3dd5e4e55.htm) | Specifies whether commands prompt for the Longitude before the Latitude: False (Latitude first),True (Longitude first) |
|  | [PromptForYBeforeX](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/37339b98-c0c6-5c08-178f-816710d4105e.htm) | Specifies whether commands prompt for the Y coordinate before the X coordinate: True (Y first),False (X first) |

## See Also

#### Reference

[Autodesk.Civil.Settings Namespace](_index.md)
