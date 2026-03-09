### Description

This .NET class wraps the `AcGiStandardLightTraits` ObjectARX class.

This intermediate class represents a standard, or non-photometric light. It defines properties common to all such lights. A light passing its properties to this class should not rely on any default values.

### Class Hierarchy

```
Autodesk.AutoCAD.GraphicsInterface.SubEntityTraits
    Autodesk.AutoCAD.GraphicsInterface.DrawableTraits
        Autodesk.AutoCAD.GraphicsInterface.NonEntityTraits
            Autodesk.AutoCAD.GraphicsInterface.LightTraits
                Autodesk.AutoCAD.GraphicsInterface.StandardLightTraits
                    Autodesk.AutoCAD.GraphicsInterface.DistantLightTraits
                    Autodesk.AutoCAD.GraphicsInterface.PointLightTraits
                    Autodesk.AutoCAD.GraphicsInterface.SpotLightTraits
```

### C#

```
public abstract class StandardLightTraits : LightTraits;
```

### Visual Basic

```
Public abstract Class StandardLightTraits
Inherits LightTraits
```

### Links

[StandardLightTraits Properties](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_GraphicsInterface_StandardLightTraits.html)
