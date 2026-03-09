### Description

This .NET class wraps the `AcDbFcf` ObjectARX class.

Feature Control Frames for Geometric Dimensioning and Tolerancing are the entity type created by the TOLERANCE command in the AutoCAD command editor. Tolerances are considered as dimensions in AutoCAD, which means they are controlled by dimension variable settings and dimension styles.

Within objects of this class, the text string data member contains symbol and format codes that are used to define the actual graphical representation that will be seen within AutoCAD. For more information on these control codes, see the `FeatureControlFrame.SetText()` member function description.

### Class Hierarchy

```
Autodesk.AutoCAD.DatabaseServices.DBObject
    Autodesk.AutoCAD.DatabaseServices.Entity
        Autodesk.AutoCAD.DatabaseServices.FeatureControlFrame
```

### C#

```
public class FeatureControlFrame : Entity;
```

### Visual Basic

```
Public Class FeatureControlFrame
Inherits Entity
```

### Notes

This class overrides `Entity.SubSetDatabaseDefaults()` to set the object's dimension style (`dimstyle`) to the current style for the database. Typically, objects of this class are initialized with a call to `SetDatabaseDefaults()` followed by a call to `SetDimstyleData()` using data obtained by a call to `Database.GetDimstyleData()`.

### Links

[FeatureControlFrame Constructor](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__OVERLOADED_FeatureControlFrame_Autodesk_AutoCAD_DatabaseServices_FeatureControlFrame.html), [FeatureControlFrame Methods](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_DatabaseServices_FeatureControlFrame.html), [FeatureControlFrame Properties](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_DatabaseServices_FeatureControlFrame.html)

### See Also

`DBObject`, `Vector3d`, `Point3d`, `Point3dArray`
