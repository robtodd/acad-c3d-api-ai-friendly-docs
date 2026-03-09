### Description

This .NET class wraps the `AcDbRay` ObjectARX class.

The `Ray` class represents the RAY entity type within AutoCAD.

A ray entity is a line that has a start point, but continues on to infinity in some direction.

### Class Hierarchy

```
Autodesk.AutoCAD.DatabaseServices.DBObject
    Autodesk.AutoCAD.DatabaseServices.Entity
        Autodesk.AutoCAD.DatabaseServices.Curve
            Autodesk.AutoCAD.DatabaseServices.Ray
```

### C#

```
public class Ray : Curve;
```

### Visual Basic

```
Public Class Ray
Inherits Curve
```

### Links

[Ray Properties](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_DatabaseServices_Ray.html)

### See Also

`DBObject, Entity, Point3d, Vector3d`
