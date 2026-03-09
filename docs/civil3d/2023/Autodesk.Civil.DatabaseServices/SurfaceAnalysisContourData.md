This class encapsulates the properties of a single contour in a surface contour analysis.

**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
public class SurfaceAnalysisContourData : ISurfaceAnalysis
```

#### Visual Basic

```
Public Class SurfaceAnalysisContourData _
	Implements ISurfaceAnalysis
```

#### Visual C++

```
public ref class SurfaceAnalysisContourData : ISurfaceAnalysis
```

## Remarks

This class defines a single contour, specified by a minimum and maximum elevation.
It also defines how the contours in that elevation region appear (line appearance and color).
A Surface contour analysis typically contains several contours. The Surface.Analysis.GetContourData() method
returns an array of SurfaceAnalysisContourData objects, one for each contour.

## Inheritance Hierarchy

System.Object\
  Autodesk.Civil.DatabaseServices.SurfaceAnalysisContourData\

## See Also

[SurfaceAnalysisContourData Members](https://help.autodesk.com/cloudhelp/2023/ENU/Civil3D-API/files/html/91f84075-f57f-ba6b-51d8-43eb11e6bbed.htm)

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
