### Description

This .Net class wraps `AcGeCurveCurveInt2d` ObjectARX class.

`CurveCurveInt2d` represents the intersection set of two curves. There are special case `IntersectWith()` functions in the `LinearEntity2d`, `CircularArc2d`, and `EllipticalArc2d` classes to find the points of intersection between two lines, a line and an arc, an arc and an arc, or a line and an ellipse. However, there is no general `intersectWith()` function to find the points of intersection between two general curves. This can only be done by constructing an object of this class.

Objects of this class are constructed by specifying the two curves that are to be intersected. It is also possible to specify a specific interval of each curve that is to be intersected. Pointers to these curves are then stored as data members of this class. This class contains query methods that return the intersection points and intervals of overlap between the two curves. There are also methods that return information about each intersection point, such as whether the intersection is a tangential or transversal intersection. Points of self-intersection of a curve can be found by passing the same curve in both parameters of the constructor.

### Class Hierarchy

```
Autodesk.AutoCAD.Geometry.Entity2d
    Autodesk.AutoCAD.Geometry.CurveCurveIntersector2d
```

### C#

```
public sealed class CurveCurveIntersector2d : Entity2d;
```

### Visual Basic

```
Public sealed Class CurveCurveIntersector2d
Inherits Entity2d
```

### Links

[CurveCurveIntersector2d Constructor](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__OVERLOADED_CurveCurveIntersector2d_Autodesk_AutoCAD_Geometry_CurveCurveIntersector2d.html), [CurveCurveIntersector2d Methods](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_Geometry_CurveCurveIntersector2d.html), [CurveCurveIntersector2d Properties](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_Geometry_CurveCurveIntersector2d.html)

### See Also

`Tolerance`
