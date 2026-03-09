### Description

This .NET class wraps the `AcGiGeometry` ObjectARX class.

`Geometry` abstracts out the commonality between `ViewportGeometry` and `WorldGeometry`. To maintain their original signatures, `WorldGeometry` and `ViewportGeometry` now derive from `Geometry`.

### Class Hierarchy

```
Autodesk.AutoCAD.GraphicsInterface.Geometry
```

### Visual Basic

```
Public abstract Class Geometry
Inherits RXObject
```

### C#

```
public abstract class Geometry : RXObject;
```

### Links

[Geometry Methods](https://help.autodesk.com/cloudhelp/2023/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_GraphicsInterface_Geometry.html), [Geometry Properties](https://help.autodesk.com/cloudhelp/2023/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_GraphicsInterface_Geometry.html)
