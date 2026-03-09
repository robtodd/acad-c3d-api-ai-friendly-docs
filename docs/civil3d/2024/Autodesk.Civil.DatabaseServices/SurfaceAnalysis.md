The SurfaceAnalysis class.
This class encapsulates surface analysis data, and is accessed from the Surface.Analysis property.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesSurfaceAnalysis\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class SurfaceAnalysis : IDisposable
```

#### VB

```
Public NotInheritable Class SurfaceAnalysis
	Implements IDisposable
```

#### C++

```
public ref class SurfaceAnalysis sealed : IDisposable
```

The SurfaceAnalysis type exposes the following members.

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [CreateWaterdrop](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/8750ad2c-60a4-e930-9703-81f3ad4173aa.htm) | Creates one or more polylines that represent a flow of water, and marks the start point of the path. This method exposes the Water Drop command from the Civil 3D GUI. |
|  | [Dispose](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/4285c1d3-d42e-6910-0b69-0182e0e9dc9e.htm) | Releases all resources used by the SurfaceAnalysis |
|  | [GetContourData](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f1299356-e12e-522b-b432-6f65d242a089.htm) | Gets the surface contour analysis data for a Surface. |
|  | [GetDirectionData](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/6fa6e077-4841-63df-c35a-02e1e70eed81.htm) | Gets the surface direction analysis data for a Surface. |
|  | [GetElevationData](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/76816536-2e9f-9a28-f5d1-6426b61cbfbc.htm) | Gets the elevation analysis data for a Surface. |
|  | [GetSlopeArrowData](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/b304dbeb-ae6b-aba0-c39c-3270517ddb8a.htm) | Gets the slope arrow analysis data for a Surface. |
|  | [GetSlopeData](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/b8818256-9f16-2027-9e1f-5435e5ebbcdf.htm) | Gets the slope analysis data for a Surface. |
|  | [GetUserDefinedContourData](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/09dab2b6-ab55-e85c-ff12-e9705b6272a6.htm) | Gets an array which contains all the surface user-defined contour analysis data. |
|  | [GetWatershedData](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/80040ee8-22b9-4a16-a5fd-7699ffc2ff87.htm) | Gets the watershed analysis data for a Surface. |
|  | [SetContourData](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/1fa92646-a907-a6d6-09a1-e2e4457e30e2.htm) | Sets the surface contour analysis data for a Surface. Use this method to apply changes made to data returned by GetContourData(). |
|  | [SetDirectionData](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/5bb4adfe-18db-4588-1963-9bd1a1d3b292.htm) | Sets the surface direction analysis data for a Surface. Use this method to apply changes made to data returned by GetDirectionData(). |
|  | [SetElevationData](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/329afe99-e0e0-0cce-6ef5-df41fbf07160.htm) | Sets the surface elevation analysis data for a Surface. Use this method to apply changes made to data returned by GetElevationData(). |
|  | [SetSlopeArrowData](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/c240280a-ca9b-a6e4-7f05-05619d321f40.htm) | Sets the slope arrow analysis data for a Surface. Use this method to apply changes made to data returned by GetSlopeArrowData(). |
|  | [SetSlopeData](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/6a0c73ef-a932-2831-b66f-0c7f89507eaa.htm) | Sets the slope analysis data for a Surface. Use this method to apply changes made to data returned by GetSlopeData(). |
|  | [SetUserDefinedContourData](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ec55a1dc-b0a5-a7f2-776b-d559e103b1df.htm) | Sets the user-defined contour analysis data for a Surface. Use this method to apply changes made to data returned by GetUserDefinedContourData(). |
|  | [SetWatershedData](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/775e48dc-3919-bf6e-9c76-fcb1cb7e1a8c.htm) | Sets the watershed analysis data for a Surface. Use this method to apply changes made to data returned by GetWatershedData(). |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
