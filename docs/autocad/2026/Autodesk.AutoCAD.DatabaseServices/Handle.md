### Description

This .NET class wraps the `AcDbHandle` ObjectARX class.

The `Handle` class is the ObjectARX class designed to encapsulate the 64-bit integer handle identifiers that have been in AutoCAD for several releases before R13. A handle uniquely identifies an `DBObject` within a single database and is saved with that object in the database so that it persists from session to session. Handles are not unique across databases, however. In fact, duplication across databases is almost a certainty, since all databases start with the same hand seed value of 1 and go up from there.

### C#

```
public struct Handle {
}
```

### Visual Basic

```
Public Structure Handle
End Structure
```

### Notes

If you have a handle and want the `objectId` of the object it goes to, then you need to use the `Database.GetObjectId()` function.

If you have an `objectId` and want to get the handle of the object it identifies, then you need to open the object and use its `DBObject.GetHandle()` function.

### Links

[Handle Methods](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_DatabaseServices_Handle.html), [Handle Operators](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Operators_Autodesk_AutoCAD_DatabaseServices_Handle.html), [Handle Properties](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_DatabaseServices_Handle.html)
