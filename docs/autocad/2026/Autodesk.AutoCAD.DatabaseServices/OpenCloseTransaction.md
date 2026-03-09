### Description

This class may be used instead of the transaction class in certain scenarios.. It wraps the `ObjectId.Open`/`Close` functions, but makes it easier to correctly pair these functions by storing references to every object opened and automatically closing them.

### Class Hierarchy

```
Autodesk.AutoCAD.DatabaseServices.Transaction
    Autodesk.AutoCAD.DatabaseServices.OpenCloseTransaction
```

### C#

```
public class OpenCloseTransaction : Transaction;
```

### Visual Basic

```
Public Class OpenCloseTransaction
Inherits Transaction
```

### Links

[OpenCloseTransaction Methods](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_DatabaseServices_OpenCloseTransaction.html), [OpenCloseTransaction Properties](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_DatabaseServices_OpenCloseTransaction.html)

### See Also

`Transaction`
