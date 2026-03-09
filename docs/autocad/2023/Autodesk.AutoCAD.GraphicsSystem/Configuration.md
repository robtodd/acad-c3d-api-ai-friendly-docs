### Description

This .NET class wraps the `AcGsConfig` ObjectARX class.

The `Configuration` object is used to configure the GS. This class is a singleton; there is exactly one instance of this class at all times.

The `Configuration` tessellation functions set options that determine the smoothness of objects when drawn. Tessellation Lines are a series of short lines (or triangles in some cases) that the Graphics System uses to draw objects. Objects appear smoother when there are more tessellation lines.

The `Configuration` render option functions configure the Graphics System to make settings available for enhancing the display of lights, materials, textures, and transparency.

The `Configuration` adaptive degradation functions configure display options to which the view can degrade to in order to maintain the speed of the view manipulation. One or all of the available display options may be enabled. If you select more than one option, the display mode changes first to the most detailed option, and then degrades until it reaches the least detailed option or the option that requires the least amount of system resources.

The `Configuration` geometry functions configure the Graphics System to determine how to display isolines in 3D and whether to display back faces.

### Class Hierarchy

```
Autodesk.AutoCAD.GraphicsSystem.Configuration
```

### Visual Basic

```
Public Class Configuration
Inherits DisposableWrapper
```

### C#

```
public class Configuration : DisposableWrapper;
```

### Links

[Configuration Methods](https://help.autodesk.com/cloudhelp/2023/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_GraphicsSystem_Configuration.html), [Configuration Properties](https://help.autodesk.com/cloudhelp/2023/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_GraphicsSystem_Configuration.html)

### See Also

`Drawable`, `Device`, `View`, `Model`, `Manager`
