Settings that specifies the defaults of build options.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        Autodesk.Civil.SettingsSettingsCmdVolumesDashboardSettingsCmdBuildOptions\
\
\
**Namespace:** [Autodesk.Civil.Settings](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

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

The SettingsCmdVolumesDashboardSettingsCmdBuildOptions type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [AllowCrossingBreaklines](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/83d681c8-9edd-b48f-5498-55666b9fb71a.htm) | Gets whether breaklines can cross each other. |
|  | [ConvertProximityBreaklinesToStandard](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f8aa2409-5edc-e732-3150-190b46acdcb0.htm) | Gets whether proximity breaklines are converted to standard breaklines when the surface is built. |
|  | [CopyDeletedDependentObjects](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/394044d6-5040-625a-7e1d-ac7b77eb62d6.htm) | Gets whether a drawing object is copied to the surface definition item if the object is deleted. |
|  | [ElevationGreaterThan](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/87cd8bae-9e14-1084-c24c-59ab34a286ba.htm) | Gets the elevations to exclude when the Exclude Elevations Greater Than property is set to Yes. |
|  | [ElevationLessThan](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/4c8ea1a3-c676-dff7-b05d-f6042c751a32.htm) | Gets the elevations to exclude when the Exclude Elevations Less Than property is set to Yes. |
|  | [ElevationToUse](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/eef63f43-7d4f-44e7-762e-8ea4c304c3d6.htm) | Gets the elevation to use for the crossing breaklines. |
|  | [ExcludeElevationsGreaterThan](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1f54ec7b-8781-6d0e-3c3b-d5a5e1ebf4df.htm) | Gets whether an elevation greater than a certain value should be excluded when the surface is built. |
|  | [ExcludeElevationsLessThan](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1c73a2b0-71d2-b526-43a1-8f6c23a4ffb6.htm) | Gets whether an elevation less than a certain value should be excluded when the surface is built. |
|  | [MaximumTriangleLength](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/9df0d605-d8b6-113d-90e3-6970625bd235.htm) | Gets the triangle length to use when the Use Maximum Triangle Length property is set to Yes. |
|  | [UseMaximumTriangleSideLength](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/34479955-a632-fe10-2989-f7f7092e21e3.htm) | Gets whether the surface triangles that exceed the length specified by the Maximum Triangle Length property are removed from the boundary of the surface. |

## See Also

#### Reference

[Autodesk.Civil.Settings Namespace](_index.md)
