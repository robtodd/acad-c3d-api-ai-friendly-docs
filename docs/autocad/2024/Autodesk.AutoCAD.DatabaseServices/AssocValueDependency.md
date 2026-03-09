### Description

A concrete dependency class that represents a dependency on a scalar value, such as on a numerical variable. The dependent-on object needs to expose AssocValueProviderPE protocol extension class that is used to obtain the value from the object. It is possible to specify the name of the value in case the object provides more than one value.

### Class Hierarchy

```
Autodesk.AutoCAD.DatabaseServices.DBObject
    Autodesk.AutoCAD.DatabaseServices.AssocDependency
        Autodesk.AutoCAD.DatabaseServices.AssocValueDependency
```

### Visual Basic

```
Public Class AssocValueDependency
Inherits AssocDependency
```

### C#

```
public class AssocValueDependency : AssocDependency;
```

### Links

[AssocValueDependency Properties](https://help.autodesk.com/cloudhelp/2024/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_DatabaseServices_AssocValueDependency.html)
