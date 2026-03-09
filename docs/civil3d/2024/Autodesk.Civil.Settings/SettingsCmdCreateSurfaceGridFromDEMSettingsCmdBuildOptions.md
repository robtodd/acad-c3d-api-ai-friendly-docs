Settings that specify the build options assigned when creating surfaces.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        Autodesk.Civil.SettingsSettingsCmdCreateSurfaceGridFromDEMSettingsCmdBuildOptions\
\
\
**Namespace:** [Autodesk.Civil.Settings](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class SettingsCmdBuildOptions : TreeOidWrapper
```

#### VB

```
Public NotInheritable Class SettingsCmdBuildOptions
	Inherits TreeOidWrapper
```

#### C++

```
public ref class SettingsCmdBuildOptions sealed : public TreeOidWrapper
```

The SettingsCmdCreateSurfaceGridFromDEMSettingsCmdBuildOptions type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [CopyDeletedDependentObjects](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/66827b27-cb3a-3ef4-ee64-9d77c34f8262.htm) | Gets whether a drawing object is copied to the surface definition item if the object is deleted. |
|  | [ElevationGreaterThan](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/dfb41839-0e0d-5eac-78f7-5d0c2d36a84e.htm) | Gets the elevations to exclude when the Exclude Elevations Greater Than property is set to Yes. |
|  | [ElevationLessThan](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/083789d0-751e-7275-b34d-7c28da26a3e9.htm) | Gets the elevations to exclude when the Exclude Elevations Less Than property is set to Yes. |
|  | [ExcludeElevationsGreaterThan](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/5b789885-1b00-d076-e686-06d43cc4dcec.htm) | Gets whether an elevation greater than a certain value should be excluded when the surface is built. |
|  | [ExcludeElevationsLessThan](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ad08083c-8a0c-5fe2-50df-b98a896a30a3.htm) | Gets whether an elevation less than a certain value should be excluded when the surface is built. |

## See Also

#### Reference

[Autodesk.Civil.Settings Namespace](_index.md)
