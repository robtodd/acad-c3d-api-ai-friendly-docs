### Description

This is the base class for CUI file collections.

### Class Hierarchy

```
Autodesk.AutoCAD.Customization.CuiFileCollectionBase
    Autodesk.AutoCAD.Customization.LspFileCollection
    Autodesk.AutoCAD.Customization.PartialCuiFileCollection
```

### Visual Basic

```
Public Class CuiFileCollectionBase
Inherits StringCollection
```

### C#

```
public class CuiFileCollectionBase : StringCollection;
```

### Remarks

Beginning in AutoCAD 2011, this collection stores a unique set of filenames (including extension). A unique path alone is not sufficient to qualify a file's uniqueness within this set. When adding, inserting, or searching for an existing entry, the path is no longer considered.

### Links

[CuiFileCollectionBase Methods](https://help.autodesk.com/cloudhelp/2024/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_Customization_CuiFileCollectionBase.html)
