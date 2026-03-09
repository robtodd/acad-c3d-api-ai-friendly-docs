### Description

This .NET class wraps the `AcDbBackground` ObjectARX class.

`Background` is the base class of all background objects that describe a viewport background. There are three types of concrete background types: `SolidBackground`, `GradientBackground` and `AcDbImageBackground`. Each object should reside in the ACAD\_BACKGROUND dictionary. If a tilemode viewport or a paperspace viewport has a background, it has to refer to one of these classes.

The application that sets a viewport background has the following responsibilities:

* Create a new background, give it a unique name, set appropriate properties and append it to the ACAD\_BACKGROUND dictionary.
* Remove the previous background object from the dictionary (if it does not require it anymore).

### Class Hierarchy

```
Autodesk.AutoCAD.DatabaseServices.DBObject
    Autodesk.AutoCAD.DatabaseServices.Background
        Autodesk.AutoCAD.DatabaseServices.GradientBackground
        Autodesk.AutoCAD.DatabaseServices.GroundPlaneBackground
        Autodesk.AutoCAD.DatabaseServices.IBLBackground
        Autodesk.AutoCAD.DatabaseServices.ImageBackground
        Autodesk.AutoCAD.DatabaseServices.SkyBackground
        Autodesk.AutoCAD.DatabaseServices.SolidBackground
```

### C#

```
public class Background : DBObject;
```

### Visual Basic

```
Public Class Background
Inherits DBObject
```

### Notes

A background object should not be shared among viewports. When a viewport is deleted, its associated background will be deleted too.

### Links

[Background Methods](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_DatabaseServices_Background.html)
