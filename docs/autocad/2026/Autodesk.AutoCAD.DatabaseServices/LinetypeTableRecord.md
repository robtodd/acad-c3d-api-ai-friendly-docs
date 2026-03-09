### Description

This .NET class wraps the `AcDbLinetypeTableRecord` ObjectARX class.

Objects of this class represent records in the `LinetypeTable`. Each of these records contains the information about a linetype in the drawing database.

Within the `LinetypeTableRecord`, the dashes (line segments that make up characteristics of the linetype) are stored in a list with an index that is zero based. If the linetype is complex, then embedded shapes or text strings are stored in the list at the same index as the dash that preceded them in the linetype definition. So there will always be a `dashLength` for any valid index in the list, even if there is a shape or text string sharing the same index. When the linetype is elaborated, a shape's insertion point will coincide with the end of the dash that it shares an index with.

### Class Hierarchy

```
Autodesk.AutoCAD.DatabaseServices.DBObject
    Autodesk.AutoCAD.DatabaseServices.SymbolTableRecord
        Autodesk.AutoCAD.DatabaseServices.LinetypeTableRecord
```

### C#

```
public class LinetypeTableRecord : SymbolTableRecord;
```

### Visual Basic

```
Public Class LinetypeTableRecord
Inherits SymbolTableRecord
```

### Links

[LinetypeTableRecord Methods](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_DatabaseServices_LinetypeTableRecord.html), [LinetypeTableRecord Properties](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_DatabaseServices_LinetypeTableRecord.html)
