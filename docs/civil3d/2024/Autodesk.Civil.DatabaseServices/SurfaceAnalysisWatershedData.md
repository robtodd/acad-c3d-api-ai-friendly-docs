This class encapsulates the properties of a watershed area in a surface watershed analysis.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesSurfaceAnalysisWatershedData\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class SurfaceAnalysisWatershedData
```

#### VB

```
Public NotInheritable Class SurfaceAnalysisWatershedData
```

#### C++

```
public ref class SurfaceAnalysisWatershedData sealed
```

The SurfaceAnalysisWatershedData type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [AreaColor](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/553b3d45-23ce-69ff-96e4-ddc687de8f98.htm) | Gets or sets the color value for the watershed area. |
|  | [AreaHatchPatternName](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/9e38c990-f4cc-622d-c609-1da0e06b4558.htm) | Gets or sets the hatch pattern name for the watershed area. |
|  | [AreaID](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/66926319-d816-b821-fe2d-452ebdddb9c6.htm) | Gets the area ID for the watershed area. |
|  | [Description](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/960d9848-0a1a-7f86-7e4f-3f48144229ff.htm) | Gets or sets the description. |
|  | [DrainsInto](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/36a75186-b8b2-f43b-9ece-a370b39b1ac2.htm) | Gets an array of watershed IDs that the watershed drains into. |
|  | [SegmentColor](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/cb8437d9-5b64-1329-88ef-070a0df35689.htm) | Gets or sets the color value for the watershed. |
|  | [SegmentLineTypeId](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f7e06244-a103-c686-e072-5477f9baf14b.htm) | Gets or sets the ObjectId of the line type for the watershed area. |
|  | [SegmentLineWeight](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/c6481196-0bd3-9d02-5487-e0da77e68da3.htm) | Gets or sets the line weight for the watershed area. |
|  | [Type](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/502273a3-bbce-7ab0-bdba-0c2d04a6b4dc.htm) | Gets the watershed type. |
|  | [Visible](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/1950c35c-9bee-fed7-4b33-177908d5164e.htm) | Gets or sets whether this watershed is displayed. |

## Remarks

This class defines a single watershed, specified by an area ID, and watershed type.
It also defines the appearance of the watershed area, and contains the IDs of any other areas
it drains into.
A Surface watershed analysis typically contains several watershed areas. The Surface.Analysis.GetWatershedData() method
returns an iterable collection of SurfaceAnalysisWatershedData objects, one for each watershed area.

## Example

####

```
 1/// <summary>
 2/// Illustrates accessing a watershed analysis
 3/// </summary>
 4[CommandMethod("SurfaceWatershedAnalysis")]
 5public void SurfaceWatershedAnalysis()
 6{
 7    using (Transaction ts = Application.DocumentManager.MdiActiveDocument.Database.TransactionManager.StartTransaction())
 8    {
 9        // Select first TIN Surface
10        ObjectId surfaceId = doc.GetSurfaceIds()[0];
11        CivSurface oSurface = surfaceId.GetObject(OpenMode.ForRead) as CivSurface;
12
13        SurfaceAnalysisWatershedDataCollection analysisData = oSurface.Analysis.GetWatershedData();
14        editor.WriteMessage("Number of watershed regions: {0}\n", analysisData.Count);
15        foreach (SurfaceAnalysisWatershedData watershedData in analysisData)
16        {
17            editor.WriteMessage("Data item AreaId: {0} \n"
18                + "Description: {1}\n"
19                + "Type: {2}\n"
20                + "Drains into areas: {3}\n"
21                + "Visible? {4}\n",
22                watershedData.AreaID, watershedData.Description, watershedData.Type,
23                String.Join(", ", watershedData.DrainsInto), watershedData.Visible);
24        }
25    }
26}
```

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
