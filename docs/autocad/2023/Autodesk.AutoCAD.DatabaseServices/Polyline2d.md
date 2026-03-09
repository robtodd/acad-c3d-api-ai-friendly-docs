### Description

This .NET class wraps the `AcDb2dPolyline` ObjectARX class.

The `Polyline2d` class represents the 2D polyline entity within AutoCAD.

### Class Hierarchy

```
Autodesk.AutoCAD.DatabaseServices.DBObject
    Autodesk.AutoCAD.DatabaseServices.Entity
        Autodesk.AutoCAD.DatabaseServices.Curve
            Autodesk.AutoCAD.DatabaseServices.Polyline2d
```

### Visual Basic

```
Public Class Polyline2d
Inherits Curve
Inherits IEnumerable
```

### C#

```
public class Polyline2d : Curve, IEnumerable;
```

### Notes

The controlling application must explicitly delete the subentities of any complex entity that is not database resident. Otherwise, a small memory leak will result.

**Do not derive from this class**. Attempting to do so will cause your application to halt AutoCAD.

### Links

[Polyline2d Constructor](https://help.autodesk.com/cloudhelp/2023/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__OVERLOADED_Polyline2d_Autodesk_AutoCAD_DatabaseServices_Polyline2d.html), [Polyline2d Methods](https://help.autodesk.com/cloudhelp/2023/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_DatabaseServices_Polyline2d.html), [Polyline2d Properties](https://help.autodesk.com/cloudhelp/2023/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_DatabaseServices_Polyline2d.html)

### See Also

`DBObject`, `Entity`, `Vertex2d`
