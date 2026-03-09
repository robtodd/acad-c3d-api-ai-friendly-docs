This class encapsulates all the properties of a single direction in a direction analysis for a surface.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesSurfaceAnalysisDirectionData\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class SurfaceAnalysisDirectionData
```

#### VB

```
Public NotInheritable Class SurfaceAnalysisDirectionData
```

#### C++

```
public ref class SurfaceAnalysisDirectionData sealed
```

The SurfaceAnalysisDirectionData type exposes the following members.

## Constructors

|  | Name | Description |
| --- | --- | --- |
|  | [SurfaceAnalysisDirectionData](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/8075629d-b263-80d4-cbbd-ce85d0ae842c.htm) | Initializes a new instance of the SurfaceAnalysisDirectionData class |
|  | [SurfaceAnalysisDirectionData(Double, Double, Color)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/21095bad-4bba-fa9a-479a-b1d7649c7306.htm) | Initializes a new instance of the SurfaceAnalysisDirectionData class |

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [MaximumDirection](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/62d6e82e-ede1-cf0f-5d43-8ecb3a68e6b4.htm) | Gets or sets the maximum direction value for the range, in radians. |
|  | [MinimumDirection](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/8aecb581-0116-6902-a6a0-2bf8ff85fa35.htm) | Gets or sets the minimum direction value for the range, in radians. |
|  | [Scheme](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1954777a-1b9f-6140-eaa9-85789abb5abd.htm) | Gets or sets the color object for the range. |

## Remarks

Direction ranges are specified in radians. The color is an AutoCAD Color object.
A Surface direction analysis typically contains several directions. The Surface.Analysis.GetDirectionData() method
returns an array of SurfaceAnalysisDirectionData objects, one for each direction.

## Example

####

```
 1[CommandMethod("DirectionAnalysis")]
 2public void DirectionAnalysis()
 3{
 4    using (Transaction ts = Application.DocumentManager.MdiActiveDocument.Database.TransactionManager.StartTransaction())
 5    {
 6        // Get the first surface in a document
 7        ObjectId surfaceId = doc.GetSurfaceIds()[0];
 8        TinSurface oTinSurface = surfaceId.GetObject(OpenMode.ForRead) as TinSurface;
 9        foreach (SurfaceAnalysisDirectionData d in oTinSurface.Analysis.GetDirectionData())
10        {
11            editor.WriteMessage("Min dir: {0} Max dir: {1} scheme: {2} \n", d.MinimumDirection, d.MaximumDirection, d.Scheme.ColorName);
12        }
13    }
14}
```

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
