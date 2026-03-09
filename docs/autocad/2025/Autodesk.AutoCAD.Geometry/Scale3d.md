### Description

This .NET class wraps the `AcGeScale3d` ObjectARX class.

The class `Scale3d` is called "scale vector 3D." This class is used to represent scaling transformations in 3D space.

The scale vector must have no zero components (with tolerances 1.0e-10).

The data members of the class `Scale3d` are three doubles, which are called "scale factors."

### Visual Basic

```
Public Structure Scale3d
Inherits IFormattable
End Structure
```

### C#

```
public struct Scale3d : IFormattable {
}
```

### Links

[Scale3d Constructor](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__OVERLOADED_Scale3d_Autodesk_AutoCAD_Geometry_Scale3d.html), [Scale3d Methods](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_Geometry_Scale3d.html), [Scale3d Properties](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_Geometry_Scale3d.html), [Indexers](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Indexers_Autodesk_AutoCAD_Geometry_Scale3d.html), [Scale3d Operators](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Operators_Autodesk_AutoCAD_Geometry_Scale3d.html)
