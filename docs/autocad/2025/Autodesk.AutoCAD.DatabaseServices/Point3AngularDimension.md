### Description

This .NET class wraps the `AcDb3PointAngularDimension` ObjectARX class.

The `Point3AngularDimension` class represents the angular dimension defined by three points (as opposed to two lines) within AutoCAD.

### Class Hierarchy

```
Autodesk.AutoCAD.DatabaseServices.DBObject
    Autodesk.AutoCAD.DatabaseServices.Entity
        Autodesk.AutoCAD.DatabaseServices.Dimension
            Autodesk.AutoCAD.DatabaseServices.Point3AngularDimension
```

### Visual Basic

```
Public Class Point3AngularDimension
Inherits Dimension
```

### C#

```
public class Point3AngularDimension : Dimension;
```

### Notes

When a newly created dimension entity is first closed, an anonymous block (an `BlockTableRecord` that contains all the appropriate line, arc, arrowhead solids, text, among others, and with \*D as the block name prefix) will automatically be created for it to reference for display.

### Links

[Point3AngularDimension Constructor](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__OVERLOADED_Point3AngularDimension_Autodesk_AutoCAD_DatabaseServices_Point3AngularDimension.html), [Point3AngularDimension Properties](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_DatabaseServices_Point3AngularDimension.html)

### See Also

`DBObject`, `Entity`
