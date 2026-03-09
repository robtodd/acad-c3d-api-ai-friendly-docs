### Description

This .NET class wraps the `AcGeExternalSurface` ObjectARX class.

`ExternalSurface` class is a representation for an unbounded (other than by the parametric bounds of the surface) surface geometry that has its definition external to GeLib. Since `ExternalSurface` is a `Surface`, these external entities can be treated as any other GeLib surface. Certain external surface points sets may have corresponding native representations in GeLib. In such cases, it is possible to obtain such GeLib representations. However, the surface definitions of native GeLib surfaces differ from the definition of external entities. An example of such a difference is differing surface parameterizations. A typical use of `ExternalSurface` is to represent a `ShapeManager` surface.

Clearly, an instance of `ExternalSurface` can be used as any other `Surface`. Alternatively, a knowledge of the precise definition of the external entity allows direct access to the external entity in its native form. This access is more efficient since it avoids the level of indirection that is incurred when accessing the external entity through GeLib interface.

### Class Hierarchy

```
Autodesk.AutoCAD.Geometry.Entity3d
    Autodesk.AutoCAD.Geometry.Surface
        Autodesk.AutoCAD.Geometry.ExternalSurface
```

### Visual Basic

```
Public sealed Class ExternalSurface
Inherits Surface
```

### C#

```
public sealed class ExternalSurface : Surface;
```

### Links

[ExternalSurface Constructor](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__OVERLOADED_ExternalSurface_Autodesk_AutoCAD_Geometry_ExternalSurface.html), [ExternalSurface Methods](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_Geometry_ExternalSurface.html), [ExternalSurface Properties](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_Geometry_ExternalSurface.html)
