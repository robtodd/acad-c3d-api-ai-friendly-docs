### Description

This .NET class wraps the `AcDbExtents` ObjectARX class.

It class was designed to be used with the `GetSubentityGeometricExtents()` function of `Entity`-derived classes. It embodies a box in 3D space whose edges are parallel to the axes of the WCS. This box is represented in the private data of an `Extents3d` object as a minimum point (`MinPoint`) and a maximum point (`MaxPoint`). At all times **except** immediately after an `Extents3d` object has been instantiated with the default constructor (see below), each of the X, Y, and Z values of `MinPoint` must be <= the corresponding values of `MaxPoint`.

### Visual Basic

```
Public Structure Extents3d
Inherits IFormattable
End Structure
```

### C#

```
public struct Extents3d : IFormattable {
}
```

### Notes

The intended use of an `Extents3d` object is to store the "tight bounding box" of an entity or collection of entities. A typical way to compute it is to instantiate it with the default constructor, then to iterate through all the points of the geometry in question and feed them to the `AddPoint()` member function. This accumulates a bounding box with the smallest values encountered for X, Y, and Z in `MinPoint` and the largest values in `MaxPoint`.

### Links

[Extents3d Constructor](https://help.autodesk.com/cloudhelp/2024/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__OVERLOADED_Extents3d_Autodesk_AutoCAD_DatabaseServices_Extents3d.html), [Extents3d Methods](https://help.autodesk.com/cloudhelp/2024/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_DatabaseServices_Extents3d.html), [Extents3d Operators](https://help.autodesk.com/cloudhelp/2024/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Operators_Autodesk_AutoCAD_DatabaseServices_Extents3d.html), [Extents3d Properties](https://help.autodesk.com/cloudhelp/2024/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_DatabaseServices_Extents3d.html)

### See Also

`Entity.GetSubentityGeometricExtents()`
