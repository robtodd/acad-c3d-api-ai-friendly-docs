### Description

This .NET class wraps the `AcDbSectionManager` ObjectARX class.

This class is used to manage the section planes in a database. This class cannot be instantiated. An object of this class can be obtained form the database using the `Database.getSectionManager()` method.

### Class Hierarchy

```
Autodesk.AutoCAD.DatabaseServices.DBObject
    Autodesk.AutoCAD.DatabaseServices.SectionManager
```

### Visual Basic

```
Public Class SectionManager
Inherits DBObject
Inherits IEnumerable
```

### C#

```
public class SectionManager : DBObject, IEnumerable;
```

### Links

[SectionManager Methods](https://help.autodesk.com/cloudhelp/2024/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_DatabaseServices_SectionManager.html), [SectionManager Properties](https://help.autodesk.com/cloudhelp/2024/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_DatabaseServices_SectionManager.html)
