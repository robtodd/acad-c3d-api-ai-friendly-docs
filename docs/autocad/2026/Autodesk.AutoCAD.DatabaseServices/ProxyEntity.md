### Description

This .NET class wraps the `AcDbProxyEntity` ObjectARX class.

This abstract class provides an interface to the description data for the entities stored within `ProxyEntities` in drawings. It also provides access to an explode method that results in a set of entities that are copies of the graphics metafile data stored in the proxy.

### Class Hierarchy

```
Autodesk.AutoCAD.DatabaseServices.DBObject
    Autodesk.AutoCAD.DatabaseServices.Entity
        Autodesk.AutoCAD.DatabaseServices.ProxyEntity
```

### C#

```
public sealed class ProxyEntity : Entity;
```

### Visual Basic

```
Public sealed Class ProxyEntity
Inherits Entity
```

### Links

[ProxyEntity Methods](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_DatabaseServices_ProxyEntity.html), [ProxyEntity Properties](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_DatabaseServices_ProxyEntity.html)

### See Also

`ProxyObject`
