### Description

This .NET class wraps the `AcDbWipeout` ObjectARX class.

Objects of the `Wipeout` class are polygonally clipped raster entities that are used as masks to cover parts of other entities in the drawing. The most common use is as a background mask for text entities.

### Class Hierarchy

```
Autodesk.AutoCAD.DatabaseServices.DBObject
    Autodesk.AutoCAD.DatabaseServices.Entity
        Autodesk.AutoCAD.DatabaseServices.Image
            Autodesk.AutoCAD.DatabaseServices.RasterImage
                Autodesk.AutoCAD.DatabaseServices.Wipeout
```

### Visual Basic

```
Public Class Wipeout
Inherits RasterImage
```

### C#

```
public class Wipeout : RasterImage;
```

### Links

[Wipeout Methods](https://help.autodesk.com/cloudhelp/2024/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_DatabaseServices_Wipeout.html), [Wipeout Properties](https://help.autodesk.com/cloudhelp/2024/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_DatabaseServices_Wipeout.html)

### See Also

`DBObject`, `Entity`,`Image`, `RasterImage`, `RasterImageDef`, `RasterVariables`
