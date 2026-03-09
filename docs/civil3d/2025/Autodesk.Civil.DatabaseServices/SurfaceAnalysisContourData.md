This class encapsulates the properties of a single contour in a surface contour analysis.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesSurfaceAnalysisContourData\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public class SurfaceAnalysisContourData
```

#### VB

```
Public Class SurfaceAnalysisContourData
```

#### C++

```
public ref class SurfaceAnalysisContourData
```

The SurfaceAnalysisContourData type exposes the following members.

## Constructors

|  | Name | Description |
| --- | --- | --- |
|  | [SurfaceAnalysisContourData](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f4fa9cda-dc72-3342-72a0-c5cf59f87b59.htm) | Initializes a new instance of the SurfaceAnalysisContourData class |
|  | [SurfaceAnalysisContourData(Double, Double, ContourValues)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6ec0265c-3c22-b1cc-f513-2ca40bbb8526.htm) | Initializes a new instance of the SurfaceAnalysisContourData class |

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [ContourValue](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f5f344fa-b534-0ade-0958-5efa8448a592.htm) | Gets or sets the major and minor contour display value (linetype, lineweight, and color) for the contour defined by the MinimumElevation and MaximumElevation values. |
|  | [MaximumElevation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/d4bab88b-fb47-c9ac-65ac-efe756ebbccd.htm) | Gets or sets the maximum elevation value for the range. |
|  | [MinimumElevation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/3c5a2103-a7be-f467-107b-6187405377cb.htm) | Gets or sets the minimum elevation value for the range. |

## Remarks

This class defines a single contour, specified by a minimum and maximum elevation.
It also defines how the contours in that elevation region appear (line appearance and color).
A Surface contour analysis typically contains several contours. The Surface.Analysis.GetContourData() method
returns an array of SurfaceAnalysisContourData objects, one for each contour.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
