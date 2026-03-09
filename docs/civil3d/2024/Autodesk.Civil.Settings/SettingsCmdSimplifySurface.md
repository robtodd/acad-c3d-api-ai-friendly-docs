Settings for SimplifySurface command.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        [Autodesk.Civil.SettingsSettingsAmbient](SettingsAmbient.md)\
          [Autodesk.Civil.SettingsSettingsSurface](SettingsSurface.md)\
            Autodesk.Civil.SettingsSettingsCmdSimplifySurface\
\
\
**Namespace:** [Autodesk.Civil.Settings](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class SettingsCmdSimplifySurface : SettingsSurface
```

#### VB

```
Public NotInheritable Class SettingsCmdSimplifySurface
	Inherits SettingsSurface
```

#### C++

```
public ref class SettingsCmdSimplifySurface sealed : public SettingsSurface
```

The SettingsCmdSimplifySurface type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Acceleration](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/78cf1701-3680-c569-09f2-3d34f2870c95.htm) | Gets the Acceleration settings  (Inherited from [SettingsAmbient](SettingsAmbient.md)) |
|  | [Angle](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/513cfad2-d700-82c4-9889-8785e3afccdf.htm) | The Angle settings  (Inherited from [SettingsAmbient](SettingsAmbient.md)) |
|  | [Area](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/8bc8406c-2c23-419d-34be-b24e2f890ec1.htm) | The Area settings  (Inherited from [SettingsAmbient](SettingsAmbient.md)) |
|  | [ContourLabeling](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/8d554d6d-3e5f-ece5-80aa-bc12ccd31ffb.htm) | Gets the defaults assigned to surface labels.  (Inherited from [SettingsSurface](SettingsSurface.md)) |
|  | [Coordinate](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/d39a884c-f48a-7113-0f98-f1c724d7c96b.htm) | The Coordinate settings  (Inherited from [SettingsAmbient](SettingsAmbient.md)) |
|  | [Defaults](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/72859766-afe2-acfc-5891-5f9bacfc5daa.htm) | Gets the surface defaults setting.  (Inherited from [SettingsSurface](SettingsSurface.md)) |
|  | [DegreeOfCurvature](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ecefc1d9-a31c-758c-cf01-546e066815fa.htm) | Gets the DegreeOfCurvature settings  (Inherited from [SettingsAmbient](SettingsAmbient.md)) |
|  | [Dimension](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/c10ce273-4cf9-ab7b-088d-b60a7fd82c88.htm) | The Dimension settings  (Inherited from [SettingsAmbient](SettingsAmbient.md)) |
|  | [Direction](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/82e1632c-df0e-7a2e-dfda-3337bdf4afa3.htm) | The Direction settings  (Inherited from [SettingsAmbient](SettingsAmbient.md)) |
|  | [Distance](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/dc0172c3-df42-c311-3273-8c372158589d.htm) | The Distance settings  (Inherited from [SettingsAmbient](SettingsAmbient.md)) |
|  | [Elevation](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/376d409d-042f-46fe-6029-9f74db777b20.htm) | The Elevation settings  (Inherited from [SettingsAmbient](SettingsAmbient.md)) |
|  | [General](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/0f1894e6-1495-71f8-9267-8b8b0be23c2b.htm) | The General settings  (Inherited from [SettingsAmbient](SettingsAmbient.md)) |
|  | [Grade](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/0b11f165-8d8f-632c-f55e-0c3c8fa12539.htm) | Gets the Grade settings  (Inherited from [SettingsAmbient](SettingsAmbient.md)) |
|  | [GradeSlope](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ab7829f1-63bf-5f36-0bde-ee8637ca45d6.htm) | Gets the GradeSlope settings  (Inherited from [SettingsAmbient](SettingsAmbient.md)) |
|  | [GridCoordinate](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/702763f3-5c17-95f5-ece2-2a1fa2f7d769.htm) | Gets the GridCoordinate settings  (Inherited from [SettingsAmbient](SettingsAmbient.md)) |
|  | [Labeling](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/4676fa50-ba78-3f85-27bd-1555a853a582.htm) | Gets the Labeling settings  (Inherited from [SettingsAmbient](SettingsAmbient.md)) |
|  | [LatLong](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/a9f3417b-1212-1bfe-7872-1aa3a35e3e7c.htm) | Gets the LatLong settings  (Inherited from [SettingsAmbient](SettingsAmbient.md)) |
|  | [MaximumChangeInElevation](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/c3fb0017-5df8-1de6-1576-160a26a856f3.htm) | Gets the maximum allowed difference between the elevation of the original surface and the elevation of the simplified surface. |
|  | [PercentageOfPointsToRemove](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/4a2bf5b6-cf53-b4dc-3fff-7c7f4a71488d.htm) | Gets the percent of surface points to remove. |
|  | [Pressure](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/a20a2cb4-2c67-ec66-dc59-1acb9cf6a9cd.htm) | Gets the Pressure settings  (Inherited from [SettingsAmbient](SettingsAmbient.md)) |
|  | [RegionOptions](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/c2d577d1-476d-921e-7cd6-c983b2620c53.htm) | Gets the default option by which surfaces will be simplified. |
|  | [SimplifyMethod](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/b67fcf67-b1ae-314f-646e-9ead7e52d14e.htm) | Gets the default method by which surfaces will be simplified. |
|  | [Slope](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/e72e2db4-fb1f-fb20-0ebb-b171c3723a92.htm) | Gets the Slope settings  (Inherited from [SettingsAmbient](SettingsAmbient.md)) |
|  | [Speed](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/5f5ffa54-54e2-8f76-0cff-fc08f2a6956a.htm) | Gets the Speed settings  (Inherited from [SettingsAmbient](SettingsAmbient.md)) |
|  | [Station](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/68babebf-06b5-82dd-e44e-01714b926354.htm) | Gets the Station settings  (Inherited from [SettingsAmbient](SettingsAmbient.md)) |
|  | [Styles](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/65390e71-267e-c388-4792-a2d5baa76e19.htm) | Gets the default styles.assigned to surfaces and surface-related labels.  (Inherited from [SettingsSurface](SettingsSurface.md)) |
|  | [Time](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/e4e84d64-177d-7a7a-b357-800b04bc2049.htm) | The Time settings  (Inherited from [SettingsAmbient](SettingsAmbient.md)) |
|  | [TransparentCommands](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/04884e22-6cef-fa1d-1aa0-79ecf9d61e9f.htm) | Gets the TransparentCommands settings  (Inherited from [SettingsAmbient](SettingsAmbient.md)) |
|  | [Unitless](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/8fb9b522-1df2-292f-5b17-d3170b2c62d2.htm) | The Unitless settings  (Inherited from [SettingsAmbient](SettingsAmbient.md)) |
|  | [UseMaximumChangeInElevation](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/5d313534-4f8b-7cb1-dec5-96988c85194f.htm) | Gets whether you will set a default maximum change in elevation. |
|  | [UsePercentageOfPointsToRemove](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/21084955-3c42-372f-4806-5fc46f98d291.htm) | Gets whether simplify the image by removing a percent of surface points. |
|  | [Volume](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/3033a6d9-8997-92fb-3783-50a9569a1477.htm) | Gets the Volume settings  (Inherited from [SettingsAmbient](SettingsAmbient.md)) |

## See Also

#### Reference

[Autodesk.Civil.Settings Namespace](_index.md)
