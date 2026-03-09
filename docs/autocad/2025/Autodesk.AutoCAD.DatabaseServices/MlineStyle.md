### Description

This .NET class wraps the `AcDbMlineStyle` ObjectARX class.

`MlineStyle` class objects are used to store the information about the number, linetypes, and offsets of multi-line line patterns to be used by `Mline` entities.

An mline style consists of a series of elements, each of which is a line at a given offset from an axis (there may or may not be an element on the axis).

`MlineStyle` objects are stored in the ACAD\_MLINESTYLE dictionary within the Named Object Dictionary of `Database`.

### Class Hierarchy

```
Autodesk.AutoCAD.DatabaseServices.DBObject
    Autodesk.AutoCAD.DatabaseServices.MlineStyle
```

### Visual Basic

```
Public Class MlineStyle
Inherits DBObject
```

### C#

```
public class MlineStyle : DBObject;
```

### Links

[MlineStyle Methods](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_DatabaseServices_MlineStyle.html), [MlineStyle Properties](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_DatabaseServices_MlineStyle.html)

### See Also

`Dictionary`, `Database`
