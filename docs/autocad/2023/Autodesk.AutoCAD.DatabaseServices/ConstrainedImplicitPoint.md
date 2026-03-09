### Description

This class represents a constrained implicit point node in the owning Assoc2dConstraintGroup.

A constrained implicit point is always associated with a constrained curve; it may be the start point, end point, center point or define point (only valid for spline control point now) of the curve.

A constrained implicit point does not hold a reference to a AssocGeomDependency object.

### Class Hierarchy

```
Autodesk.AutoCAD.DatabaseServices.ConstraintGroupNode
    Autodesk.AutoCAD.DatabaseServices.ConstrainedGeometry
        Autodesk.AutoCAD.DatabaseServices.ConstrainedPoint
            Autodesk.AutoCAD.DatabaseServices.ConstrainedImplicitPoint
```

### Visual Basic

```
Public Class ConstrainedImplicitPoint
Inherits ConstrainedPoint
```

### C#

```
public class ConstrainedImplicitPoint : ConstrainedPoint;
```

### Links

[ConstrainedImplicitPoint Constructor](https://help.autodesk.com/cloudhelp/2023/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__OVERLOADED_ConstrainedImplicitPoint_Autodesk_AutoCAD_DatabaseServices_ConstrainedImplicitPoint.html), [ConstrainedImplicitPoint Properties](https://help.autodesk.com/cloudhelp/2023/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_DatabaseServices_ConstrainedImplicitPoint.html)
