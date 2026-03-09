### Description

This .NET class wraps the `AcDbPolygonMesh` ObjectARX class.

The `PolygonMesh` class represents the polygon mesh entity within AutoCAD.

A `PolygonMesh` is an M x N mesh, where M represents the number of vertices in a row of the mesh and N represents the number of vertices in a column of the mesh.

A mesh can be open or closed in either or both the M and N directions. A mesh that is closed in a given direction is considered to be continuous from the last row or column on to the first row or column.

All the vertices in the mesh are stored in a single list. For a non-surface-fit mesh, the first N vertices are used to make up the first column, the second N vertices are used to make up the second column, and so on until all the vertices are used up (there do not have to be enough vertices to fully fill the M x N mesh).

For a surface-fit mesh, the surface density values are used in place of M and N for the vertex row x column sizes.

### Class Hierarchy

```
Autodesk.AutoCAD.DatabaseServices.DBObject
    Autodesk.AutoCAD.DatabaseServices.Entity
        Autodesk.AutoCAD.DatabaseServices.PolygonMesh
```

### Visual Basic

```
Public Class PolygonMesh
Inherits Entity
Inherits IEnumerable
```

### C#

```
public class PolygonMesh : Entity, IEnumerable;
```

### Notes

The controlling application must explicitly delete the subentities of any complex entity that is not database resident. Otherwise, a small memory leak will result.

Warning

Do not derive from this class. Attempting to do so will cause your application to halt AutoCAD.

### Links

[PolygonMesh Constructor](https://help.autodesk.com/cloudhelp/2024/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__OVERLOADED_PolygonMesh_Autodesk_AutoCAD_DatabaseServices_PolygonMesh.html), [PolygonMesh Methods](https://help.autodesk.com/cloudhelp/2024/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_DatabaseServices_PolygonMesh.html), [PolygonMesh Properties](https://help.autodesk.com/cloudhelp/2024/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_DatabaseServices_PolygonMesh.html)

### See Also

`DBObject`, `Entity`, `PolygonMeshVertex`
