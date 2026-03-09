### Description

This .NET class wraps the `AcDbSymbolTableRecord` ObjectARX class. This is the base class for each type of record corresponding to the various symbol tables.

### Class Hierarchy

```
Autodesk.AutoCAD.DatabaseServices.DBObject
    Autodesk.AutoCAD.DatabaseServices.SymbolTableRecord
        Autodesk.AutoCAD.DatabaseServices.AbstractViewTableRecord
        Autodesk.AutoCAD.DatabaseServices.BlockTableRecord
        Autodesk.AutoCAD.DatabaseServices.DimStyleTableRecord
        Autodesk.AutoCAD.DatabaseServices.LayerTableRecord
        Autodesk.AutoCAD.DatabaseServices.LinetypeTableRecord
        Autodesk.AutoCAD.DatabaseServices.RegAppTableRecord
        Autodesk.AutoCAD.DatabaseServices.TextStyleTableRecord
        Autodesk.AutoCAD.DatabaseServices.UcsTableRecord
```

### C#

```
public abstract class SymbolTableRecord : DBObject;
```

### Visual Basic

```
Public abstract Class SymbolTableRecord
Inherits DBObject
```

### Links

[SymbolTableRecord Properties](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_DatabaseServices_SymbolTableRecord.html)
