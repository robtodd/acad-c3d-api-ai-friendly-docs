### Description

This .NET class wraps the `AcDbSymbolTable` ObjectARX class.

`SymbolTable` is the base class for all of the classes used to export AutoCAD's built-in symbol tables.

### Class Hierarchy

```
Autodesk.AutoCAD.DatabaseServices.DBObject
    Autodesk.AutoCAD.DatabaseServices.SymbolTable
        Autodesk.AutoCAD.DatabaseServices.AbstractViewTable
        Autodesk.AutoCAD.DatabaseServices.BlockTable
        Autodesk.AutoCAD.DatabaseServices.DimStyleTable
        Autodesk.AutoCAD.DatabaseServices.LayerTable
        Autodesk.AutoCAD.DatabaseServices.LinetypeTable
        Autodesk.AutoCAD.DatabaseServices.RegAppTable
        Autodesk.AutoCAD.DatabaseServices.TextStyleTable
        Autodesk.AutoCAD.DatabaseServices.UcsTable
        Autodesk.AutoCAD.DatabaseServices.ViewportTable
        Autodesk.AutoCAD.DatabaseServices.ViewTable
```

### Visual Basic

```
Public abstract Class SymbolTable
Inherits DBObject
Inherits IEnumerable
```

### C#

```
public abstract class SymbolTable : DBObject, IEnumerable;
```

### Links

[SymbolTable Methods](https://help.autodesk.com/cloudhelp/2024/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_DatabaseServices_SymbolTable.html), [SymbolTable Properties](https://help.autodesk.com/cloudhelp/2024/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_DatabaseServices_SymbolTable.html)
