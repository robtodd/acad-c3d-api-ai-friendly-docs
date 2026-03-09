### Description

This .NET class wraps the `AcDbBlockTableRecord` ObjectARX class.

Objects of the `BlockTableRecord` class are used as containers for entities within drawing file databases. `BlockTableRecord` objects (often referred to as BTRs) are owned by the databaseï¿½s `BlockTable` object. The BTRs in turn own the entity objects they contain.

There are two special BTRs that are always present in every database. They are \*MODEL\_SPACE and \*PAPER\_SPACE. They are the Model and Paper Spaces for the database. Any entity that is created by AutoCAD while in Model Space is owned and contained by the \*MODEL\_SPACE BTR. Entities created while in Paper Space go into the \*PAPER\_SPACE BTR.

BTRs other than \*MODEL\_SPACE and \*PAPER\_SPACE were known in previous versions of AutoCAD as block definitions and are referenced by `BlockReference`s (which are often referred to as inserts). The BTR contains a collection of entities that can be referenced by multiple inserts to save space in the drawing, save time in drawing creation, and guarantee that all inserts will appear the same (except possibly in color and linetype).

### Class Hierarchy

```
Autodesk.AutoCAD.DatabaseServices.DBObject
    Autodesk.AutoCAD.DatabaseServices.SymbolTableRecord
        Autodesk.AutoCAD.DatabaseServices.BlockTableRecord
```

### Visual Basic

```
Public Class BlockTableRecord
Inherits SymbolTableRecord
Inherits IEnumerable
```

### C#

```
public class BlockTableRecord : SymbolTableRecord, IEnumerable;
```

### Links

[BlockTableRecord Methods](https://help.autodesk.com/cloudhelp/2024/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_DatabaseServices_BlockTableRecord.html), [BlockTableRecord Properties](https://help.autodesk.com/cloudhelp/2024/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_DatabaseServices_BlockTableRecord.html), [BlockTableRecord Events](https://help.autodesk.com/cloudhelp/2024/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Events_Autodesk_AutoCAD_DatabaseServices_BlockTableRecord.html)

### See Also

`DBObject`, `Entity`, `BlockTable`, `BlockReference`
