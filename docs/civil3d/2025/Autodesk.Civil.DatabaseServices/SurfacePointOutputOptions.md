The class encapsulates the information required for the interpolation and extrapolation of point output.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesSurfacePointOutputOptions\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public class SurfacePointOutputOptions
```

#### VB

```
Public Class SurfacePointOutputOptions
```

#### C++

```
public ref class SurfacePointOutputOptions
```

The SurfacePointOutputOptions type exposes the following members.

## Constructors

|  | Name | Description |
| --- | --- | --- |
|  | [SurfacePointOutputOptions](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a8815d3c-4a18-31cf-7fee-9b1b40f990f3.htm) | Initializes a new instance of the SurfacePointOutputOptions class |

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Edges](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2560f13e-3b36-0b52-8962-51361afd4d3c.htm) | Specifies the TinSurfaceEdges on which to output the points. |
|  | [GridOrientation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2843b978-1229-93aa-b78f-15441129bc57.htm) | Specifies the orientation direction for the grid in the Y and X directions |
|  | [GridSpacingX](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f937ef4e-c678-c41f-a7e8-07942f2410b4.htm) | Specifies the X distance between the grid lines. |
|  | [GridSpacingY](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6288c4e1-9bb6-70ac-ae59-c7c5ba8eaa01.htm) | Specifies the Y distance between the grid lines. |
|  | [OutputLocations](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b557160a-763c-606d-f035-48b3dc9b70d4.htm) | Specifies the type of output location for the points. |
|  | [OutputRegions](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/776c9628-5378-07dd-0bb1-aaee8dd9afc0.htm) | Specifies the areas in which to output the points. |
|  | [RandomPointsNumber](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f6121e42-3e5a-e7bf-12b0-2b82e7db30f0.htm) | Specifies the number of points that are output. |

## Example

####

```
 1/// <summary>
 2/// Illustrates Smoothing a TIN Surface
 3/// </summary>
 4[CommandMethod("SmoothTinSurface")]
 5public void SmoothTinSurface()
 6{
 7    using (Transaction ts = Application.DocumentManager.MdiActiveDocument.Database.TransactionManager.StartTransaction())
 8    {
 9        try
10        {
11            // Select a TIN Surface:
12            ObjectId surfaceId = promptForEntity("Select a TIN surface to smooth\n", typeof(TinSurface));
13            TinSurface oSurface = surfaceId.GetObject(OpenMode.ForWrite) as TinSurface;
14
15            // Select a polyline to define the output region:
16            ObjectId polylineId = promptForEntity("Select a polyline to define the output region\n", typeof(Polyline));
17            Point3dCollection points = new Point3dCollection();
18            Polyline polyline = polylineId.GetObject(OpenMode.ForRead) as Polyline;
19
20            // Convert the polyline into a collection of points:
21            int count = polyline.NumberOfVertices;
22            for (int i = 0; i < count; i++)
23            {
24                points.Add(polyline.GetPoint3dAt(i));
25            }
26
27            // Set the options:
28            SurfacePointOutputOptions output = new SurfacePointOutputOptions();
29            output.OutputLocations = SurfacePointOutputLocationsType.Centroids;
30            output.OutputRegions = new Point3dCollection[] { points };
31
32            SurfaceOperationSmooth op = oSurface.SmoothSurfaceByNNI(output);
33
34            editor.WriteMessage("Output Points: {0}\n", op.OutPutPoints.Count);
35
36            // Commit the transaction
37            ts.Commit();
38        }
39        catch (System.Exception e) { editor.WriteMessage(e.Message); }
40    }
41}
```

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
