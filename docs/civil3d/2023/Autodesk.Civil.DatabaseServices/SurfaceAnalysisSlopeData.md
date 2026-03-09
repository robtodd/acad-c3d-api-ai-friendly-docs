This class encapsulates all the properties of a slope analysis of a Surface.

**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
public sealed class SurfaceAnalysisSlopeData : ISurfaceAnalysis
```

#### Visual Basic

```
Public NotInheritable Class SurfaceAnalysisSlopeData _
	Implements ISurfaceAnalysis
```

#### Visual C++

```
public ref class SurfaceAnalysisSlopeData sealed : ISurfaceAnalysis
```

## Remarks

This class defines a single slope range, specified by a minimum and maximum slope value (% grade).
It also defines the color for the slope, which is an AutoCAD Color object.
A Surface slope analysis typically contains several slope ranges. The Surface.Analysis.GetSlopeData() method
returns an array of SurfaceAnalysisSlopeData objects, one for each slope range.

## Inheritance Hierarchy

System.Object\
  Autodesk.Civil.DatabaseServices.SurfaceAnalysisSlopeData\

## See Also

[SurfaceAnalysisSlopeData Members](https://help.autodesk.com/cloudhelp/2023/ENU/Civil3D-API/files/html/68fba9c3-8a83-8e64-172b-9a35c6b384cb.htm)

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
