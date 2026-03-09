### Description

This .NET class wraps the `AcDbObjectIdGraph` ObjectARX class.

`ObjectIdGraph` is derived from `Graph` and is used to represent the relationship of object IDs to one another. This class is used by the one pass purge method (`Database.Purge(ObjectIdGraph idGraph)`) to represent the references from one object ID to another.

### Class Hierarchy

```
Autodesk.AutoCAD.DatabaseServices.Graph
    Autodesk.AutoCAD.DatabaseServices.ObjectIdGraph
```

### Visual Basic

```
Public sealed Class ObjectIdGraph
Inherits Graph
```

### C#

```
public sealed class ObjectIdGraph : Graph;
```

### Links

[ObjectIdGraph Methods](https://help.autodesk.com/cloudhelp/2024/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_DatabaseServices_ObjectIdGraph.html)
