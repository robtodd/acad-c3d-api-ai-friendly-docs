### Description

This .NET class wraps the `AcDbPolygonMeshVertex` ObjectARX class.

The `PolygonMeshVertex` class represents vertices within polygon meshes in AutoCAD.

### Class Hierarchy

```
Autodesk.AutoCAD.DatabaseServices.DBObject
    Autodesk.AutoCAD.DatabaseServices.Entity
        Autodesk.AutoCAD.DatabaseServices.Vertex
            Autodesk.AutoCAD.DatabaseServices.PolygonMeshVertex
```

### Visual Basic

```
Public Class PolygonMeshVertex
Inherits Vertex
```

### C#

```
public class PolygonMeshVertex : Vertex;
```

### Notes

Do not derive from this class. Attempting to do so will cause your application to halt AutoCAD.

Warning

`PolygonMeshVertex` objects contain the `Entity` methods to set the entity properties such as color, layer, and linetype, but vertices are subentities that are supposed to have the same entity properties as the parent polygon mesh. So, using the `Entity` methods within the `PolygonMeshVertex` objects to change these properties to values other than those of the parent result in corrupt vertices (which audit can fix).

### Links

[PolygonMeshVertex Constructor](https://help.autodesk.com/cloudhelp/2024/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__OVERLOADED_PolygonMeshVertex_Autodesk_AutoCAD_DatabaseServices_PolygonMeshVertex.html), [PolygonMeshVertex Properties](https://help.autodesk.com/cloudhelp/2024/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_DatabaseServices_PolygonMeshVertex.html)

### See Also

`DBObject`, `Entity`, `PolygonMesh`
