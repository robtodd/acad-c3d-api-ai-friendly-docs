Settings that specify the build options assigned when creating surfaces.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        Autodesk.Civil.SettingsSettingsCmdCreateSurfaceSettingsCmdBuildOptions\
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

The SettingsCmdCreateSurfaceSettingsCmdBuildOptions type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [AllowCrossingBreaklines](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/49128405-a9ff-ee97-46eb-5353b79eb448.htm) | Gets whether breaklines can cross each other. |
|  | [ConvertProximityBreaklinesToStandard](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/61c27c36-a65c-b6cf-0b10-7e5b6bc16629.htm) | Gets whether proximity breaklines are converted to standard breaklines when the surface is built. |
|  | [CopyDeletedDependentObjects](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/4a1d43eb-2dc3-bd57-dbc1-00705518a780.htm) | Gets whether a drawing object is copied to the surface definition item if the object is deleted. |
|  | [ElevationGreaterThan](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/75ea6025-72c4-30f0-cc43-ca0187c7b7df.htm) | Gets the elevations to exclude when the Exclude Elevations Greater Than property is set to Yes. |
|  | [ElevationLessThan](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/039c9565-02a6-887a-39e4-6424d84f8b0e.htm) | Gets the elevations to exclude when the Exclude Elevations Less Than property is set to Yes. |
|  | [ElevationToUse](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/071cde66-7550-370a-092b-2edd6e14fde9.htm) | Gets the elevation to use for the crossing breaklines. |
|  | [ExcludeElevationsGreaterThan](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/88cfe6f9-88a6-f81e-25b1-c8e27d024b08.htm) | Gets whether an elevation greater than a certain value should be excluded when the surface is built. |
|  | [ExcludeElevationsLessThan](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/4c18b0c5-82be-bc4e-8316-51add22ff9c5.htm) | Gets whether an elevation less than a certain value should be excluded when the surface is built. |
|  | [MaximumAngleBetweenAdjacentTINLines](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/46ff2056-dd4f-018f-6bd8-39daa42578f9.htm) | Gets the maximun angle between adjacent TIN lines. |
|  | [MaximumTriangleLength](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/17b7ab9c-efed-58cd-175a-308b5f0a8b16.htm) | Gets the triangle length to use when the Use Maximum Triangle Length property is set to Yes. |
|  | [UseMaximumAngle](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/1e5be9a0-28e7-c1f6-8cb6-fb9e3768b58b.htm) | Gets whether to use the maximum angle. |
|  | [UseMaximumTriangleLength](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/b19198f2-067e-2d66-f114-27f4661f40dc.htm) | Gets whether the surface triangles that exceed the length specified by the Maximum Triangle Length property are removed from the boundary of the surface. |

## See Also

#### Reference

[Autodesk.Civil.Settings Namespace](_index.md)
