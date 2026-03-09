### Description

This .NET class wraps the `AcGeEntity3d` ObjectARX class. It's an abstract base class for all point set classes. Any class that is derived from this class represents a set of points in 3D space.

### Class Hierarchy

```
Autodesk.AutoCAD.Geometry.Entity3d
    Autodesk.AutoCAD.Geometry.BoundBlock3d
    Autodesk.AutoCAD.Geometry.Curve3d
    Autodesk.AutoCAD.Geometry.CurveCurveIntersector3d
    Autodesk.AutoCAD.Geometry.PointEntity3d
    Autodesk.AutoCAD.Geometry.Surface
    Autodesk.AutoCAD.Geometry.SurfaceSurfaceIntersector
```

### Visual Basic

```
Public abstract Class Entity3d
Inherits DisposableWrapper
Inherits ICloneable
```

### C#

```
public abstract class Entity3d : DisposableWrapper, ICloneable;
```

### Links

[Entity3d Methods](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_Geometry_Entity3d.html)
