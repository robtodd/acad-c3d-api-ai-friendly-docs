### Description

This .NET class wraps the `AcBrBrep` ObjectARX class.

The `Brep` class is the interface class for the BREP portion of an AutoCAD database entity. This class defines the functions that are pertinent to the highest level of a BREP, and serves mainly as a mapping between an AutoCAD (solid, region, or body) entity and AcBr objects.

### Class Hierarchy

```
Autodesk.AutoCAD.BoundaryRepresentation.BrepEntity
    Autodesk.AutoCAD.BoundaryRepresentation.Brep
```

### Visual Basic

```
Public sealed Class Brep
Inherits BrepEntity
```

### C#

```
public sealed class Brep : BrepEntity;
```

### Remarks

The intended use of the `Brep` class is to create an AcBr-contexted object for the highest conceptual level of the BREP (solid, region, or body), for use in global traverser initialization.

The subentity path should contain the object ID of an AutoCAD solid, region, or body; its chained transforms (via nested `BlockReference`s); and a null subentity ID (`NullSubentityId`).

### Links

[Brep Constructor](https://help.autodesk.com/cloudhelp/2023/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__OVERLOADED_Brep_Autodesk_AutoCAD_BoundaryRepresentation_Brep.html), [Brep Methods](https://help.autodesk.com/cloudhelp/2023/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_BoundaryRepresentation_Brep.html), [Brep Properties](https://help.autodesk.com/cloudhelp/2023/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_BoundaryRepresentation_Brep.html)

### See Also

`Solid3d`, `Region`, `Body`
