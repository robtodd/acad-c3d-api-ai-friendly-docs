### Description

This .NET class wraps the `AcDbMaterial` ObjectARX class.

The `Material` class is used to define, store, and display material properties for shaded entities. A `Material` object consists of a variety of shading components, including diffuse, ambient, specular, reflection, opacity, bump, and refraction. Each component defines a different aspect of shading behavior for an entity.

`Material` objects are stored in the ACAD\_MATERIAL dictionary within the named object dictionary of an `Database`.

### Class Hierarchy

```
Autodesk.AutoCAD.DatabaseServices.DBObject
    Autodesk.AutoCAD.DatabaseServices.Material
```

### C#

```
public class Material : DBObject;
```

### Visual Basic

```
Public Class Material
Inherits DBObject
```

### Links

[Material Properties](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_DatabaseServices_Material.html)
