This class encapsulates the operation of smoothing a TinSurface object.

## Inheritance Hierarchy

SystemObject\
  [Autodesk.Civil.DatabaseServicesSurfaceOperation](SurfaceOperation.md)\
    Autodesk.Civil.DatabaseServicesSurfaceOperationSmooth\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public class SurfaceOperationSmooth : SurfaceOperation
```

#### VB

```
Public Class SurfaceOperationSmooth
	Inherits SurfaceOperation
```

#### C++

```
public ref class SurfaceOperationSmooth : public SurfaceOperation
```

The SurfaceOperationSmooth type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Enabled](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0bc83856-59f8-3712-b4b2-0fc92e289be0.htm) | Gets or sets whether this operation is included when the surface is built.  (Inherited from [SurfaceOperation](SurfaceOperation.md)) |
|  | [Guid](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b442333d-16a6-1826-4ef9-f890cc638541.htm) | Gets the GUID of the operation.  (Inherited from [SurfaceOperation](SurfaceOperation.md)) |
|  | [OutPutPoints](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f0a7e916-1ded-fba4-0525-50a37ecde952.htm) | Gets the output points for the current smoothing operation. |
|  | [SurfaceSmoothMethod](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/07c90bc3-56db-f2c1-3543-092783628695.htm) | Gets the type of surface smoothing for the current operation. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Dispose](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d7b3e4c4-bbc5-ebd7-8ece-1d1d3f8acbd0.htm) | (Inherited from [SurfaceOperation](SurfaceOperation.md)) |
|  | [MoveDown](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fe732ce5-decd-8f21-ccf8-49676a51f1d3.htm) | Moves the operation one position down in the operation list.  (Inherited from [SurfaceOperation](SurfaceOperation.md)) |
|  | [MoveToBottom](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/575bbd57-4216-c5d4-54cb-188f5aa05d6f.htm) | Moves the operation to the bottom of the operation list.  (Inherited from [SurfaceOperation](SurfaceOperation.md)) |
|  | [MoveToTop](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cdf7e6e8-c662-a125-c8f6-a311c7c5ec40.htm) | Moves the operation to the top of the operation list.  (Inherited from [SurfaceOperation](SurfaceOperation.md)) |
|  | [MoveUp](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c8121f12-f9ef-acdf-f13b-ab037320dd28.htm) | Moves the operation one position up in the operation list.  (Inherited from [SurfaceOperation](SurfaceOperation.md)) |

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
