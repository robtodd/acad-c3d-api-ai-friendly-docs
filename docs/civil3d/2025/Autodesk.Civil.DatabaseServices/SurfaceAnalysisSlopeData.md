This class encapsulates all the properties of a slope analysis of a Surface.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesSurfaceAnalysisSlopeData\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class SurfaceAnalysisSlopeData
```

#### VB

```
Public NotInheritable Class SurfaceAnalysisSlopeData
```

#### C++

```
public ref class SurfaceAnalysisSlopeData sealed
```

The SurfaceAnalysisSlopeData type exposes the following members.

## Constructors

|  | Name | Description |
| --- | --- | --- |
|  | [SurfaceAnalysisSlopeData](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/aa8ec7c0-e5b3-08d4-2b1f-52c1b362bf4b.htm) | Initializes a new instance of the SurfaceAnalysisSlopeData class |
|  | [SurfaceAnalysisSlopeData(Double, Double, Color)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f56a350e-d900-1276-0eb8-bc69bb11e471.htm) | Initializes a new instance of the SurfaceAnalysisSlopeData class |

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [MaximumSlope](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/c2957a5c-ff6b-439a-1fff-3a3223699e81.htm) | Gets or sets the maximum slope value for the slope range. This value is the % grade, where 1.0 = 100%. |
|  | [MinimumSlope](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/23f9f4f8-7d1f-e4db-2bce-648b28131535.htm) | Gets or sets the minimum slope value for the slope range. This value is the % grade, where 1.0 = 100%. |
|  | [Scheme](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/d664137e-e63a-cba4-1650-f075135cead2.htm) | Gets or sets the Color for the slope range. This is an AutoCAD Color object. |

## Remarks

This class defines a single slope range, specified by a minimum and maximum slope value (% grade).
It also defines the color for the slope, which is an AutoCAD Color object.
A Surface slope analysis typically contains several slope ranges. The Surface.Analysis.GetSlopeData() method
returns an array of SurfaceAnalysisSlopeData objects, one for each slope range.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
