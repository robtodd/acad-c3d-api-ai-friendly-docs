### Description

This .NET class wraps the `AcBrMeshEntity` ObjectARX class.

The `MeshEntity` class is the interface base class for mesh objects and subobjects. This class defines the functions that are common to all mesh objects and subobjects, and cannot be instantiated as it has no meaning on its own. It is derived from `RXObject` in order to provide full service run-time type-checking for all derived mesh classes.

### Class Hierarchy

```
Autodesk.AutoCAD.BoundaryRepresentation.MeshEntity
    Autodesk.AutoCAD.BoundaryRepresentation.Element
    Autodesk.AutoCAD.BoundaryRepresentation.Mesh
    Autodesk.AutoCAD.BoundaryRepresentation.Node
```

### C#

```
public abstract class MeshEntity : RXObject;
```

### Visual Basic

```
Public abstract Class MeshEntity
Inherits RXObject
```

### Links

[MeshEntity Methods](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_BoundaryRepresentation_MeshEntity.html), [MeshEntity Properties](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_BoundaryRepresentation_MeshEntity.html)

### See Also

`Mesh`, `Node`
