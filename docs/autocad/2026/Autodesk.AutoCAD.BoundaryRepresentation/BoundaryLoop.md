### Description

This class wraps the `AcBrLoop` ObjectARX class.

The `BoundaryLoop` class is the interface class for brep loops. This class defines the functions that are pertinent to the loop level of a brep, which is not exposed in AutoCAD and thus cannot be directly set to anything meaningful. It is (re)set indirectly by the traversers.

Loops are secondary brep elements and thus have no associated geometry. They do, however, provide context for parameter space curves.

### Class Hierarchy

```
Autodesk.AutoCAD.BoundaryRepresentation.BrepEntity
    Autodesk.AutoCAD.BoundaryRepresentation.BoundaryLoop
```

### C#

```
public sealed class BoundaryLoop : BrepEntity;
```

### Visual Basic

```
Public sealed Class BoundaryLoop
Inherits BrepEntity
```

### Remarks

The intended use of the `BoundaryLoop` class is to create an `BREP`-contexted loop for determining the faces that share an edge.

The subentity path should not be set directly, as loop subentities are not exposed in AutoCAD.

### Links

[BoundaryLoop Methods](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_BoundaryRepresentation_BoundaryLoop.html), [BoundaryLoop Properties](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_BoundaryRepresentation_BoundaryLoop.html)
