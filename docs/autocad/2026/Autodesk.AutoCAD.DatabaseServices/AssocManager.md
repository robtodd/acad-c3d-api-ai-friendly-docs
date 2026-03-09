### Description

This wraps the ObjectARX [AcDbAssocManager](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-RefGuide/files/OARX-RefGuide-AcDbAssocManager.html) class.

This class currently just contains static methods to evaluate the top-level network of a given database and to add/remove global evaluation callbacks.

There is currently no need to create an object of AssocManager class and add it to the database, but this object is still derived from DBObject, in case in the future there is a need to have a database-resident instance of AssocManager class that might keep additional data.

### Class Hierarchy

```
Autodesk.AutoCAD.DatabaseServices.DBObject
    Autodesk.AutoCAD.DatabaseServices.AssocManager
```

### C#

```
public class AssocManager : DBObject;
```

### Visual Basic

```
Public Class AssocManager
Inherits DBObject
```

### Links

[AssocManager Methods](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_DatabaseServices_AssocManager.html)
