### Description

This .NET class wraps the `AcGeClipBoundary2d` ObjectARX class.

This class defines a planar clipping object for clipping arbitrary 2D polygons or polylines to 2D convex open or closed polyline curves or rectangles. The implementation is similar to the Sutherland-Hodgman pipeline clipping algorithm.

Detailed edge information can optionally be generated to track the source of each clipped output segment. This information can be used to control edge display or to efficiently stitch together output from multiple clip boundaries (possibly from decomposing a non-convex clip boundary into multiple convex boundaries).

Information about the spatial relationship between the clipped polygon or polyline and the clip region is also generated.

### Class Hierarchy

```
Autodesk.AutoCAD.Geometry.Entity2d
    Autodesk.AutoCAD.Geometry.ClipBoundary2d
```

### C#

```
public sealed class ClipBoundary2d : Entity2d;
```

### Visual Basic

```
Public sealed Class ClipBoundary2d
Inherits Entity2d
```

### Links

[ClipBoundary2d Constructor](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__OVERLOADED_ClipBoundary2d_Autodesk_AutoCAD_Geometry_ClipBoundary2d.html), [ClipBoundary2d Methods](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_Geometry_ClipBoundary2d.html)
