### Description

This .NET class wraps the `AcBrComplex` ObjectARX class.

The `Complex` class is the interface class for brep complexes. This class defines the functions that are pertinent to the complex level of a brep topology adjacency hierarchy, which is not exposed as a subentity type in AutoCAD and thus cannot be directly set by the user. It is set indirectly by the traversers.

### Class Hierarchy

```
Autodesk.AutoCAD.BoundaryRepresentation.BrepEntity
    Autodesk.AutoCAD.BoundaryRepresentation.Complex
```

### C#

```
public sealed class Complex : BrepEntity;
```

### Visual Basic

```
Public sealed Class Complex
Inherits BrepEntity
```

### Remarks

Complexes are primary brep elements but have no associated geometry as there is no geometric primitive above the level of a surface. Conceptually, a complex corresponds to a connected region of points in three-space, which may define a volume or an area (degenerate). A complex may be comprised of one or more connected shell boundaries.

### Links

[Complex Methods](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_BoundaryRepresentation_Complex.html), [Complex Properties](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_BoundaryRepresentation_Complex.html)

### See Also

`Brep`, `Shell`
