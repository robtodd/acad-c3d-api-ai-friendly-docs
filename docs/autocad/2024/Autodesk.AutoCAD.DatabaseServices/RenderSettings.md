### Description

This .NET class wraps the `AcDbRenderSettings` ObjectARX class.

This class is a container for all properties relating to a generic high-fidelity renderer. A dictionary of these objects is resident in the database, in the named object dictionary as ACAD\_RENDER\_SETTINGS. They are indexed by the name of the setting objects. In the user interface, the contents of this dictionary correspond to user-defined render presets (not predefined presets).

The active render settings object is stored in the named object dictionary as ACAD\_RENDER\_ACTIVE\_SETTINGS.

### Class Hierarchy

```
Autodesk.AutoCAD.DatabaseServices.DBObject
    Autodesk.AutoCAD.DatabaseServices.RenderSettings
        Autodesk.AutoCAD.DatabaseServices.RapidRTRenderSettings
```

### Visual Basic

```
Public Class RenderSettings
Inherits DBObject
```

### C#

```
public class RenderSettings : DBObject;
```

### Links

[RenderSettings Properties](https://help.autodesk.com/cloudhelp/2024/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_DatabaseServices_RenderSettings.html)

### See Also

`MentalRayRenderSettings`, `RenderSettingsTraits`
