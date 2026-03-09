### Description

This .NET class wraps the `AcGiClipBoundary` ObjectARX struct.

`ClipBoundary` is used to pass a clip boundary specification from a drawable to the underlying system.

Since boundary clipping closely matches view clipping, it's easiest to consider the parameters in this sense. Imagine that the clip boundary defines a view on the model. To define a view a view direction and a target point are required. These are specified in the main coordinate system, the transformation to the coordinate system should match these values and include any required rotation or twist.

### Class Hierarchy

```
Autodesk.AutoCAD.GraphicsInterface.ClipBoundary
```

### Visual Basic

```
Public sealed Class ClipBoundary
Inherits DisposableWrapper
```

### C#

```
public sealed class ClipBoundary : DisposableWrapper;
```

### Links

[ClipBoundary Methods](https://help.autodesk.com/cloudhelp/2023/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_GraphicsInterface_ClipBoundary.html), [ClipBoundary Properties](https://help.autodesk.com/cloudhelp/2023/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_GraphicsInterface_ClipBoundary.html)
