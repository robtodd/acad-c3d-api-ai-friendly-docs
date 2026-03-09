### Description

This .NET class wraps the `AcDbRenderEnvironment` ObjectARX class.

This is a container class for environment-related properties, including fog / depth cue and the global environment image. Only one object of this type is maintained by the per-drawing `RenderGlobal` object, at ACAD\_RENDER\_ENVIRONMENT in the named object dictionary.

### Class Hierarchy

```
Autodesk.AutoCAD.DatabaseServices.DBObject
    Autodesk.AutoCAD.DatabaseServices.RenderEnvironment
```

### Visual Basic

```
Public Class RenderEnvironment
Inherits DBObject
```

### C#

```
public class RenderEnvironment : DBObject;
```

### Links

[RenderEnvironment Structures](https://help.autodesk.com/cloudhelp/2024/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Structures_Autodesk_AutoCAD_DatabaseServices_RenderEnvironment.html), [RenderEnvironment Properties](https://help.autodesk.com/cloudhelp/2024/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_DatabaseServices_RenderEnvironment.html)

### See Also

`RenderGlobal`
