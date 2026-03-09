### Description

This .NET class wraps the `AcGiLightTraits` ObjectARX class.

Parent class for interfaces passed to `Light` objects in the implementation of `SetAttributes()`.The light first down-casts the traits class to the specific type, specified earlier in the `AddLight()` call. It then sets specific light properties.

This class derives from `DrawableTraits`, as that is what is passed into `Drawable.SetAttributes()`.

Lights on frozen layers will not be processed; their light will not illuminate the model.

### Class Hierarchy

```
Autodesk.AutoCAD.GraphicsInterface.SubEntityTraits
    Autodesk.AutoCAD.GraphicsInterface.DrawableTraits
        Autodesk.AutoCAD.GraphicsInterface.NonEntityTraits
            Autodesk.AutoCAD.GraphicsInterface.LightTraits
                Autodesk.AutoCAD.GraphicsInterface.StandardLightTraits
```

### Visual Basic

```
Public abstract Class LightTraits
Inherits NonEntityTraits
```

### C#

```
public abstract class LightTraits : NonEntityTraits;
```

### Links

[LightTraits Properties](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_GraphicsInterface_LightTraits.html)
