The surface boundary style class

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbSurfaceStyle>]\
    [Autodesk.Civil.DatabaseServices.StylesSurfaceBaseStyle](SurfaceBaseStyle.md)\
      Autodesk.Civil.DatabaseServices.StylesSurfaceBoundaryStyle\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class SurfaceBoundaryStyle : SurfaceBaseStyle
```

#### VB

```
Public NotInheritable Class SurfaceBoundaryStyle
	Inherits SurfaceBaseStyle
```

#### C++

```
public ref class SurfaceBoundaryStyle sealed : public SurfaceBaseStyle
```

The SurfaceBoundaryStyle type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [DatumElevation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a9f16c05-fea2-7dbd-4467-132bd5d598a9.htm) | Gets or sets the datum elevation. |
|  | [DisplayExteriorBoundaries](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/37cb0a83-d367-d769-7d1a-c283d1021c3d.htm) | Gets or sets the boolean value that determines whether exterior surface boundaries are displayed. |
|  | [DisplayInteriorBoundaries](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b218380f-cc99-e09a-e970-9f063f6a0ba5.htm) | Gets or sets the boolean value that determines whether interior surface boundaries are displayed. |
|  | [DisplayMode](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/82366b18-2cd4-ae49-962a-1fd9732cfee7.htm) | Gets or sets the Display3dType enum value that specifies the appearance of surface elevations.  (Inherited from [SurfaceBaseStyle](SurfaceBaseStyle.md)) |
|  | [ExaggerateElevationBy](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/fe58cc57-8d90-b35c-8c74-02e7fc28195a.htm) | Gets or sets the double value by which the surface object component elevation values are scaled.  (Inherited from [SurfaceBaseStyle](SurfaceBaseStyle.md)) |
|  | [FlattenToElevationBy](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6797ec72-0722-53ff-bcc5-24477f115c96.htm) | Gets or sets the double value to which the surface object component is flattened, or projected.  (Inherited from [SurfaceBaseStyle](SurfaceBaseStyle.md)) |
|  | [ProjectGridToDatum](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a664ed29-cd5c-c915-d3b0-6e6833fe3c1d.htm) | Gets or sets the boolean value specifying whether the grid lines will be projected to the datum. |
|  | [UseDatum](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f3f6c706-25b9-4dcc-c117-14151ba7a963.htm) | Gets or sets the boolean value specifying whether the grid datum can be displayed. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
