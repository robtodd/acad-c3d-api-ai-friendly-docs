This class encapsulates all the properties of a single user-defined contour in a Surface analysis.

**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
public sealed class SurfaceAnalysisUserDefinedContourData : ISurfaceAnalysis
```

#### Visual Basic

```
Public NotInheritable Class SurfaceAnalysisUserDefinedContourData _
	Implements ISurfaceAnalysis
```

#### Visual C++

```
public ref class SurfaceAnalysisUserDefinedContourData sealed : ISurfaceAnalysis
```

## Remarks

This class defines a single user-defined contour, specified by a specific elevation.
It also defines the user-defined description, and appearance (color, line type and line weight).
Users can define one or more custom contours to add to a surface analysis. The Surface.Analysis.GetUserDefinedContourData() method
returns an array of SurfaceAnalysisUserDefinedContourData objects, one for each defined contour.

## Inheritance Hierarchy

System.Object\
  Autodesk.Civil.DatabaseServices.SurfaceAnalysisUserDefinedContourData\

## See Also

[SurfaceAnalysisUserDefinedContourData Members](https://help.autodesk.com/cloudhelp/2023/ENU/Civil3D-API/files/html/32347a5b-eb30-aedc-1ea4-e059bbb2e9c9.htm)

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
