This class encapsulates all the properties of the slope arrow surface analysis.
Slope ranges are specified % grade, where 1.00 is 100%. The color is an AutoCAD Color object.
A Slope direction arrow analysis typically contains several slope arrow ranges. The Surface.Analysis.GetSlopeArrowData() method
returns an array of SurfaceAnalysisSlopeArrowData objects, one for each slope arrow range.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesSurfaceAnalysisSlopeArrowData\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class SurfaceAnalysisSlopeArrowData
```

#### VB

```
Public NotInheritable Class SurfaceAnalysisSlopeArrowData
```

#### C++

```
public ref class SurfaceAnalysisSlopeArrowData sealed
```

The SurfaceAnalysisSlopeArrowData type exposes the following members.

## Constructors

|  | Name | Description |
| --- | --- | --- |
|  | [SurfaceAnalysisSlopeArrowData](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/60bd21e5-f963-88f8-fda7-9578a619a55d.htm) | Initializes a new instance of the SurfaceAnalysisSlopeArrowData class |
|  | [SurfaceAnalysisSlopeArrowData(Double, Double, Color)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2814a56a-492c-74eb-ef3d-a2a085e4f9be.htm) | Initializes a new instance of the SurfaceAnalysisSlopeArrowData class |

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [MaximumSlope](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/16cdd14b-6a95-47de-17c7-bf0ce4b33e28.htm) | Gets or sets the maximum slope value, as a % grade. |
|  | [MinimumSlope](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/06222ca7-bde7-a44c-47c9-485839119a67.htm) | Gets or sets the minimum slope value, as a % grade. |
|  | [Scheme](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0d60a51c-bc6b-b962-b1af-68ca334f35a6.htm) | Gets or sets the slope arrow color value. This is an AutoCAD Color object. |

## Example

####

```
 1[CommandMethod("SlopeAnalysis")]
 2public void SlopeAnalysis()
 3{
 4    using (Transaction ts = Application.DocumentManager.MdiActiveDocument.Database.TransactionManager.StartTransaction())
 5    {
 6        // Get the first surface in a document
 7        ObjectId surfaceId = doc.GetSurfaceIds()[0];
 8        TinSurface oTinSurface = surfaceId.GetObject(OpenMode.ForRead) as TinSurface;
 9        foreach (SurfaceAnalysisSlopeArrowData d in oTinSurface.Analysis.GetSlopeArrowData())
10        {
11            editor.WriteMessage("Min : {0} Max : {1} scheme: {2} \n", d.MinimumSlope, d.MaximumSlope, d.Scheme.ColorName);
12        }
13    }
14}
```

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
