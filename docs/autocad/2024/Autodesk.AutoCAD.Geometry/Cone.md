### Description

This .NET class wraps the `AcGeCone` ObjectARX class.

This class represents a bounded right circular cone.

Note that this class uses `ShapeManager` modeler functionality. The ASM libraries are not automatically loaded when objects of this class are used. You must explicitly load the modeler DLLs by calling `acdbModelerStart()` before you use this class' functionality. You must also decrement the modeler's reference count when your application exits by calling `acdbModelerEnd().`

### Class Hierarchy

```
Autodesk.AutoCAD.Geometry.Entity3d
    Autodesk.AutoCAD.Geometry.Surface
        Autodesk.AutoCAD.Geometry.Cone
```

### Visual Basic

```
Public sealed Class Cone
Inherits Surface
```

### C#

```
public sealed class Cone : Surface;
```

### Links

[Cone Constructor](https://help.autodesk.com/cloudhelp/2024/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__OVERLOADED_Cone_Autodesk_AutoCAD_Geometry_Cone.html), [Cone Methods](https://help.autodesk.com/cloudhelp/2024/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_Geometry_Cone.html), [Cone Properties](https://help.autodesk.com/cloudhelp/2024/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_Geometry_Cone.html)
