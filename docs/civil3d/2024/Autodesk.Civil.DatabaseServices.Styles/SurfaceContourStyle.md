The surface boundary style class

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbSurfaceStyle>]\
    [Autodesk.Civil.DatabaseServices.StylesSurfaceBaseStyle](SurfaceBaseStyle.md)\
      Autodesk.Civil.DatabaseServices.StylesSurfaceContourStyle\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class SurfaceContourStyle : SurfaceBaseStyle
```

#### VB

```
Public NotInheritable Class SurfaceContourStyle
	Inherits SurfaceBaseStyle
```

#### C++

```
public ref class SurfaceContourStyle sealed : public SurfaceBaseStyle
```

The SurfaceContourStyle type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [BaseElevationInterval](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ab4e3c48-72ce-5ea7-9ee6-7029e9939d93.htm) | Gets or sets the double value used to specify the contour base elevation interval. |
|  | [DepressionTickMarkInterval](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/00037deb-690c-cac2-cc30-b14ba47ee1c8.htm) | Gets or sets the double value that specifies the spacing of the tick marks along the depression contour. |
|  | [DepressionTickMarkLength](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/1482a56f-3866-839d-d6c2-7efdede42ba8.htm) | Gets or sets the double value that specifies the length of the tick mark that is drawn normal to the depression contour. |
|  | [DisplayDepressions](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/09251de3-55b2-810a-5aae-0aafe9e61d98.htm) | Gets or sets the boolean value that specifies whether depression contours are displayed. |
|  | [DisplayMode](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/82366b18-2cd4-ae49-962a-1fd9732cfee7.htm) | Gets or sets the Display3dType enum value that specifies the appearance of surface elevations.  (Inherited from [SurfaceBaseStyle](SurfaceBaseStyle.md)) |
|  | [ExaggerateElevationBy](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/fe58cc57-8d90-b35c-8c74-02e7fc28195a.htm) | Gets or sets the double value by which the surface object component elevation values are scaled.  (Inherited from [SurfaceBaseStyle](SurfaceBaseStyle.md)) |
|  | [FlattenToElevationBy](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/6797ec72-0722-53ff-bcc5-24477f115c96.htm) | Gets or sets the double value to which the surface object component is flattened, or projected.  (Inherited from [SurfaceBaseStyle](SurfaceBaseStyle.md)) |
|  | [GroupRangeValuesBy](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/8463aab4-3a4c-d223-1334-d6ddf084d01b.htm) | Gets or sets the GroupValuesByType enum value used to specify how to group the contour range values. |
|  | [LegendStyleId](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f40cc0cf-d204-61fc-e5a1-6930ca6a1457.htm) | Gets or sets the string value that specifies the surface contour legend style. |
|  | [LegendStyleName](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f2ed4d55-2359-6ef6-1165-7828b0515818.htm) | Gets or sets the string value that specifies the surface contour legend style. |
|  | [MajorContourColorScheme](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f44daa23-2023-1cdd-9583-ba6bc6a9f012.htm) | Gets or sets the major color scheme for the contour range. |
|  | [MajorContourInterval](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f9fb3f75-0013-f2a4-3f49-9d287acdc369.htm) | Gets or sets the double value used to specify the number of minor contours per major contour. |
|  | [MinorContourColorScheme](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f47c1038-4117-b9d0-76a0-2cafd639f6d4.htm) | Gets or sets the minor color scheme for the contour range. |
|  | [MinorContourInterval](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/9f57b130-117c-cf5a-6628-25a9957d8d11.htm) | Gets or sets the double value used to specify the contour interval. |
|  | [NumberOfRanges](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f42f425b-efbf-d59a-ebbd-e1988a88ea93.htm) | Gets or sets the long value that specifies the number of ranges to be used. |
|  | [RangePrecision](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/50e4bab4-1802-411c-032b-ef3bac72da5d.htm) | Gets or sets the PrecisionRangeType enum value that specifies the range precision. |
|  | [SmoothContours](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/4422ca7a-f100-7ddc-cf47-8cddf2b6bd2d.htm) | Gets or sets the boolean value that specifies whether contours are smoothed. |
|  | [SmoothingFactor](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/eae30fd6-a993-2ba9-221f-732ddb1b40e7.htm) | Gets or sets an int value that specifies the degree to which the surface is smoothed. |
|  | [SmoothingType](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/1899b378-13b1-490c-1429-c76ba9406cfe.htm) | Gets or sets the ContourSmoothingType enum value that specifies the type of smoothing used. This property is usable only when SmoothContours is set to true. |
|  | [UseColorScheme](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/361694ae-3a3c-cea9-1783-e90169aa8e00.htm) | Gets or sets the boolean value that specifies whether the major and minor color schemes are displayed. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [GetContourValues](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/d1a85d7b-5d1d-26cd-bc75-b5fc6d3b6eaf.htm) | Gets an array of ContourValues that represent how to render major and minor contours. |
|  | [SetContourValues](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/e58a5486-3179-64bc-bd96-973735250d59.htm) | Set an array of ContourValues that represent how to render major and minor contours. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
