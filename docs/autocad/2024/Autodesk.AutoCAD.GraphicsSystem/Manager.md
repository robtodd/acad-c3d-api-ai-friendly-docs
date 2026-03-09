### Description

This .NET class wraps the `AcGsManager` ObjectARX class.

The `Manager` interface provides services that helps to hide the details of connecting AutoCAD and ARX applications to the graphics system (GS).

Manager objects have a one-to-one relationship with MDI client windows and with `Database` objects. The function `acgsGetGSManager()` provides access to `Manager` objects.

### Class Hierarchy

```
Autodesk.AutoCAD.GraphicsSystem.Manager
    Autodesk.AutoCAD.GraphicsSystem.Manager2
```

### Visual Basic

```
Public Class Manager
Inherits DisposableWrapper
```

### C#

```
public class Manager : DisposableWrapper;
```

### Links

[Manager Methods](https://help.autodesk.com/cloudhelp/2024/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_GraphicsSystem_Manager.html), [Manager Properties](https://help.autodesk.com/cloudhelp/2024/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_GraphicsSystem_Manager.html), [Manager Events](https://help.autodesk.com/cloudhelp/2024/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Events_Autodesk_AutoCAD_GraphicsSystem_Manager.html)
