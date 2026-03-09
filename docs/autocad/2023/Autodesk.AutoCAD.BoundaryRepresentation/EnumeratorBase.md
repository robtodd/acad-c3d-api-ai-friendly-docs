### Description

This .NET class wraps the `AcBrTraverser` ObjectARX class.

The `EnumeratorBase` class is the interface base class for topology traversers. This class defines the functions that are common to all topology traversers, and cannot be instantiated as it has no meaning on its own. It is derived from `RXObject` in order to provide full-service, runtime type checking for all derived traverser classes.

### Class Hierarchy

```
Autodesk.AutoCAD.BoundaryRepresentation.EnumeratorBase
    Autodesk.AutoCAD.BoundaryRepresentation.BrepComplexEnumerator
    Autodesk.AutoCAD.BoundaryRepresentation.BrepEdgeEnumerator
    Autodesk.AutoCAD.BoundaryRepresentation.BrepFaceEnumerator
    Autodesk.AutoCAD.BoundaryRepresentation.BrepShellEnumerator
    Autodesk.AutoCAD.BoundaryRepresentation.BrepVertexEnumerator
    Autodesk.AutoCAD.BoundaryRepresentation.ComplexShellEnumerator
    Autodesk.AutoCAD.BoundaryRepresentation.EdgeLoopEnumerator
    Autodesk.AutoCAD.BoundaryRepresentation.Element2dNodeEnumerator
    Autodesk.AutoCAD.BoundaryRepresentation.FaceLoopEnumerator
    Autodesk.AutoCAD.BoundaryRepresentation.LoopEdgeEnumerator
    Autodesk.AutoCAD.BoundaryRepresentation.LoopVertexEnumerator
    Autodesk.AutoCAD.BoundaryRepresentation.Mesh2dElement2dEnumerator
    Autodesk.AutoCAD.BoundaryRepresentation.ShellFaceEnumerator
    Autodesk.AutoCAD.BoundaryRepresentation.VertexEdgeEnumerator
    Autodesk.AutoCAD.BoundaryRepresentation.VertexLoopEnumerator
```

### Visual Basic

```
Public abstract Class EnumeratorBase
Inherits RXObject
Inherits IEnumerator
```

### C#

```
public abstract class EnumeratorBase : RXObject, IEnumerator;
```

### Remarks

The intended use of the `EnumeratorBase` class is to cast aggregate collections of derived class objects for purposes of storing and retrieving from an array.

### Links

[EnumeratorBase Methods](https://help.autodesk.com/cloudhelp/2023/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_BoundaryRepresentation_EnumeratorBase.html), [EnumeratorBase Properties](https://help.autodesk.com/cloudhelp/2023/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_BoundaryRepresentation_EnumeratorBase.html)
