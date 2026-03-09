### Description

This .NET class wraps the `AcDbGraphNode` ObjectARX class.

This class provides a generic graph node implementation. One other class is also involved in the graph mechanism: `Graph`.

Detection for circular references is done by internally creating a duplicate set of references in each node, then trimming away all leaf nodes which terminate without circularity. If any nodes remain in the duplicate graph, those nodes exist in a cycle. `Graph.FindCycles()` is used to set up the internal cycle information and enable several query methods to return information about any cycles found.

### Class Hierarchy

```
Autodesk.AutoCAD.DatabaseServices.GraphNode
    Autodesk.AutoCAD.DatabaseServices.ObjectIdGraphNode
    Autodesk.AutoCAD.DatabaseServices.XrefGraphNode
```

### C#

```
public class GraphNode : DisposableWrapper;
```

### Visual Basic

```
Public Class GraphNode
Inherits DisposableWrapper
```

### Links

[GraphNode Methods](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_DatabaseServices_GraphNode.html), [GraphNode Properties](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_DatabaseServices_GraphNode.html)

### See Also

`Graph`, `XrefGraph`, `XrefGraphNode`
