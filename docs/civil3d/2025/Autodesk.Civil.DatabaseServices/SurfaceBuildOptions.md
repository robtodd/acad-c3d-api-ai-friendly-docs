This class encapsulates options for Surface build operations.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesSurfaceBuildOptions\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class SurfaceBuildOptions
```

#### VB

```
Public NotInheritable Class SurfaceBuildOptions
```

#### C++

```
public ref class SurfaceBuildOptions sealed
```

The SurfaceBuildOptions type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [CopyDeletedDependentObjects](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/c1fcc8bb-a95e-00d9-bbe2-76402a910aec.htm) | Gets or sets whether a drawing object (such as a polyline defining a boundary or breakline) is copied to the surface definition if the original object is deleted. |
|  | [CrossingBreaklinesElevationOption](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/13854ae3-d837-79e8-50f9-b339d1c2372d.htm) | Specifies the elevation to use for the crossing breaklines. |
|  | [ExecludeMaximumElevation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/cc8a4a14-48a4-c570-fba9-21eb4545287a.htm) | Gets or sets a boolean value indicates whether an elevation greater than the maximum value should be excluded when the surface is built. |
|  | [ExecludeMinimumElevation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/93b83fa0-7cf3-5b53-bd34-c910c7309ae6.htm) | Gets or sets whether an elevation less than the minimum value specified by MinimumElevation should be excluded when the surface is built. |
|  | [MaximumAngleBetweenAdjacentTinLines](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b3f7d628-66e4-2717-2104-a2ce61a114e1.htm) | Gets or sets the maximum angle between adjacent tin lines should be limited when the surface is built. |
|  | [MaximumElevation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/38bbd4c6-e346-cbf6-0695-44ad9d188168.htm) | Gets or sets the maximum elevation's value when the surface is built. |
|  | [MaximumTriangleLength](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a4fc927b-01e7-b4a4-9c02-0f121dbdcba2.htm) | Gets or sets the maximum triangle length's value when the surface is built. |
|  | [MinimumElevation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/518b65b1-b10d-81df-b8ec-a8728b13dffe.htm) | Gets or sets the minimum elevation's value when the surface is built. |
|  | [NeedConvertBreaklines](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/9b5c956d-709a-8c45-6837-2a2cc6f498a1.htm) | Gets or sets whether proximity breaklines are converted to standard breaklines when the surface is built. |
|  | [UseMaximumAngle](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/bc71a2cb-18a7-dd34-cf62-883649bcf9fd.htm) | Gets or sets a boolean value indicates whether a maximum angle between adjacent tin lines should be limited when the surface is built. |
|  | [UseMaximumTriangleLength](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/d645797d-2881-24e7-00ff-8fb3af8fefef.htm) | Gets or sets whether the surface triangles that exceed the length specified by MaximumTriangleLength are removed from the boundary of the surface. |

## Remarks

The options exposed in this class correspond to the Build options on the Definition tab of the Surface Properties dialog in the
Civil 3D GUI.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
