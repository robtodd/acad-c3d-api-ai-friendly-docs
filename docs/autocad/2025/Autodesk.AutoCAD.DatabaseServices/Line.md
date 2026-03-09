### Description

This .NET class wraps the `AcDbLine` ObjectARX class.

This class represents the line entity in AutoCAD. A line object is a 3D object that is specified by its start point, endpoint, and normal vector. In addition, the line object supports thickness along its normal vector direction (that is, height or "extrusion").

### Class Hierarchy

```
Autodesk.AutoCAD.DatabaseServices.DBObject
    Autodesk.AutoCAD.DatabaseServices.Entity
        Autodesk.AutoCAD.DatabaseServices.Curve
            Autodesk.AutoCAD.DatabaseServices.Line
```

### Visual Basic

```
Public Class Line
Inherits Curve
```

### C#

```
public class Line : Curve;
```

### Links

[Line Constructor](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__OVERLOADED_Line_Autodesk_AutoCAD_DatabaseServices_Line.html), [Line Properties](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_DatabaseServices_Line.html)

### See Also

`DBObject`, `Entity`, `Point3d`, `Vector3d`
