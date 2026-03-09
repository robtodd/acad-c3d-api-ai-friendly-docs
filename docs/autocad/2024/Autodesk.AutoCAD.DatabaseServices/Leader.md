### Description

This .NET class wraps the `AcDbLeader` ObjectARX class.

The `Leader` class represents the LEADER entity within AutoCAD. Leaders are considered as dimensions in AutoCAD, which means they are controlled by dimension variable settings and dimension styles.

This class contains a dynamic array of points that are the vertices for the leader line. The first point in the array is the start of the leader. If the leader has an arrowhead it is located here. If the length of the first segment of the leader is less than twice the arrowhead size the arrowhead is suppressed. If the leader has an associated annotation object the last point of the leader is placed near it.

By default a leader has straight line segments, but it may be set to fit a spline to the vertexes.

To update the leader endpoint position relative to its associated annotation use the `EvaluateLeader()` method.

### Class Hierarchy

```
Autodesk.AutoCAD.DatabaseServices.DBObject
    Autodesk.AutoCAD.DatabaseServices.Entity
        Autodesk.AutoCAD.DatabaseServices.Curve
            Autodesk.AutoCAD.DatabaseServices.Leader
```

### Visual Basic

```
Public Class Leader
Inherits Curve
```

### C#

```
public class Leader : Curve;
```

### Notes

This class overrides `Entity.SubSetDatabaseDefaults()` to set the object's dimension style (dimstyle) to the current style for the database. Typically objects of this class are initialized with a call to `SetDatabaseDefaults()` followed by a call to `SetDimstyleData()` using data obtained by a call to `DatabaseGetDimstyleData()`.

If the leader is associated to an annotation object, the final end point of the leader is placed so as to attach to the annotation, that is the final point in the leader point array is ignored! You may also find that you must force it to happen sometimes by using `Leader.EvaluateLeader()`.

### Links

[Leader Methods](https://help.autodesk.com/cloudhelp/2024/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_DatabaseServices_Leader.html), [Leader Properties](https://help.autodesk.com/cloudhelp/2024/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_DatabaseServices_Leader.html)

### See Also

`MText`, `BlockReference`, `FeatureControlFrame`, `Entity`, `Point3d`, `DBObject`, `ObjectId`
