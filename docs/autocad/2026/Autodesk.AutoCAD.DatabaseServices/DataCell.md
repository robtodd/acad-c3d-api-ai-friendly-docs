### Description

The `DataCell` class provides a way to represent the following data types in a generic manner: Boolean, integer, double, char\*, `Point3d`, `ObjectId`, `AcDbHardOwnershipId`, `SoftOwnershipId`, `AcDbHardPointerId`, and `AcDbSoftPointerId`. It provides a full complement of copy constructors, assignment operators, and cast operators to make it simple and safe to use `DataCell` cells as an underlying type.

This .NET class wraps the `AcDbDataCell` ObjectARX class.

### Class Hierarchy

```
Autodesk.AutoCAD.DatabaseServices.DataCell
```

### C#

```
public sealed class DataCell : RXObject;
```

### Visual Basic

```
Public sealed Class DataCell
Inherits RXObject
```

### Links

[DataCell Methods](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_DatabaseServices_DataCell.html), [DataCell Properties](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_DatabaseServices_DataCell.html)
