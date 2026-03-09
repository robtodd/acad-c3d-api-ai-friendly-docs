This class encapsulates all the properties of a single user-defined contour in a Surface analysis.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesSurfaceAnalysisUserDefinedContourData\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class SurfaceAnalysisUserDefinedContourData
```

#### VB

```
Public NotInheritable Class SurfaceAnalysisUserDefinedContourData
```

#### C++

```
public ref class SurfaceAnalysisUserDefinedContourData sealed
```

The SurfaceAnalysisUserDefinedContourData type exposes the following members.

## Constructors

|  | Name | Description |
| --- | --- | --- |
|  | [SurfaceAnalysisUserDefinedContourData](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/88f5e090-6408-8c19-aac1-880295698cfe.htm) | Initializes a new instance of the SurfaceAnalysisUserDefinedContourData class |
|  | [SurfaceAnalysisUserDefinedContourData(Double, Color, ObjectId, LineWeight)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f4849b9b-4976-31fe-e742-0c75080f61b0.htm) | Initializes a new instance of the SurfaceAnalysisUserDefinedContourData class |

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Color](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2a992afa-d0f5-47bd-c31a-89fc24969bea.htm) | Gets or sets the color for the contour. This is an AutoCAD Color object. |
|  | [Description](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b66a2b91-8fb5-2364-70ab-8e5265a1c3f1.htm) | Gets or sets the description for the contour. |
|  | [Elevation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ea274cd5-fbfb-2b43-2051-f1d3fc7d9219.htm) | Gets or sets the elevation value for the contour. |
|  | [LineTypeId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/812d2709-8484-02e2-0ed6-0a8c66db7bb2.htm) | Gets or sets the ObjectId of the line type for the contour. |
|  | [LineWeight](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f59faba2-1f81-ed44-c70d-f73468a02727.htm) | Gets or sets the line weight for the contour. |

## Remarks

This class defines a single user-defined contour, specified by a specific elevation.
It also defines the user-defined description, and appearance (color, line type and line weight).
Users can define one or more custom contours to add to a surface analysis. The Surface.Analysis.GetUserDefinedContourData() method
returns an array of SurfaceAnalysisUserDefinedContourData objects, one for each defined contour.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
