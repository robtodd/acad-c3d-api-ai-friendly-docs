The SurfaceGridStyle class.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbSurfaceStyle>]\
    [Autodesk.Civil.DatabaseServices.StylesSurfaceBaseStyle](SurfaceBaseStyle.md)\
      Autodesk.Civil.DatabaseServices.StylesSurfaceGridStyle\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class SurfaceGridStyle : SurfaceBaseStyle
```

#### VB

```
Public NotInheritable Class SurfaceGridStyle
	Inherits SurfaceBaseStyle
```

#### C++

```
public ref class SurfaceGridStyle sealed : public SurfaceBaseStyle
```

The SurfaceGridStyle type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [DisplayMode](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/82366b18-2cd4-ae49-962a-1fd9732cfee7.htm) | Gets or sets the Display3dType enum value that specifies the appearance of surface elevations.  (Inherited from [SurfaceBaseStyle](SurfaceBaseStyle.md)) |
|  | [ExaggerateElevationBy](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/fe58cc57-8d90-b35c-8c74-02e7fc28195a.htm) | Gets or sets the double value by which the surface object component elevation values are scaled.  (Inherited from [SurfaceBaseStyle](SurfaceBaseStyle.md)) |
|  | [FlattenToElevationBy](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/6797ec72-0722-53ff-bcc5-24477f115c96.htm) | Gets or sets the double value to which the surface object component is flattened, or projected.  (Inherited from [SurfaceBaseStyle](SurfaceBaseStyle.md)) |
|  | [PrimaryGridInterval](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/3838e8b2-dcab-e2db-8932-9c133e805922.htm) | Gets or sets the primary grid interval value in drawing linear units. |
|  | [PrimaryGridOrientation](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/7e51b827-b6d8-2d81-35b1-38605add5d10.htm) | Gets or sets the angle of orientation for the primary grid lines. |
|  | [SecondaryGridInterval](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/a78df015-8d0d-3159-3644-cb687a086405.htm) | Gets or sets the secondary grid interval value in drawing linear units. |
|  | [SecondaryGridOrientation](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/3ea7827b-fd72-5ca4-94e4-89be991877c8.htm) | Gets or sets the angle of orientation for the secondary grid lines. |
|  | [UsePrimaryGrid](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/a1c4b010-18c6-3d67-1606-f7aa14d6bd30.htm) | Gets or sets the boolean value specifying whether to display the surface's primary grid lines. |
|  | [UseSecondaryGrid](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/42bba3c3-e04e-5d0a-6ba0-774278fcb8a5.htm) | Gets or sets the boolean value specifying whether to display the surface's secondary grid lines. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
