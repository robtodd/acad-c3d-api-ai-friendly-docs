### Description

This .NET class wraps the `AcDbHelix` ObjectARX class.

This class implements the AutoCAD helix entity. `Helix` derives from `Spline`, but overrides the spline properties with its own behavior. Objects of the `Helix` class contain an embedded `Spline` which is wrapped by the `Helix` in order to constrain its behavior so that its basic shape is maintained. The behavior of calling NURB functions on the `Helix` class is unknown and not recommended.

### Class Hierarchy

```
Autodesk.AutoCAD.DatabaseServices.DBObject
    Autodesk.AutoCAD.DatabaseServices.Entity
        Autodesk.AutoCAD.DatabaseServices.Curve
            Autodesk.AutoCAD.DatabaseServices.Spline
                Autodesk.AutoCAD.DatabaseServices.Helix
```

### Visual Basic

```
Public Class Helix
Inherits Spline
```

### C#

```
public class Helix : Spline;
```

### Notes

When setting the constraints on a helix object, the order in which the `set` functions are called is important. Refer to `ConstrainType` for a detailed explanation.

### Links

[Helix Methods](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_DatabaseServices_Helix.html), [Helix Properties](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_DatabaseServices_Helix.html)
