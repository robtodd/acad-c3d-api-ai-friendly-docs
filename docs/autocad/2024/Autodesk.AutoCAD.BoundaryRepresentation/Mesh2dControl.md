### Description

This .NET class wraps the `AcBrMesh2dControl` ObjectARX class.

The `Mesh2dControl` class is the interface class for 2d mesh controls. This class defines the functions that are specific to setting controls for the generation of 2d meshes.

### Class Hierarchy

```
Autodesk.AutoCAD.BoundaryRepresentation.MeshControl
    Autodesk.AutoCAD.BoundaryRepresentation.Mesh2dControl
```

### Visual Basic

```
Public sealed Class Mesh2dControl
Inherits MeshControl
```

### C#

```
public sealed class Mesh2dControl : MeshControl;
```

### Remarks

`Mesh2dControl`s affect how a mesh grid is overlaid on the true surface and are applied at a later stage of standard textbook mesh generation algorithms than the global dimension-neutral controls in the base class, so they are treated more as hints to the mesh generator than as exact quantizations.

### Links

[Mesh2dControl Properties](https://help.autodesk.com/cloudhelp/2024/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_BoundaryRepresentation_Mesh2dControl.html)
