### Description

This .NET class wraps the `AcDbXrefObjectId` ObjectARX class.

The purpose of `XrefObjectId` is to provide a convenient way to refer to a specific `DBObject` within an xref'd database. `XrefObjectId` is persistent across drawing sessions.

Note that if the object in question is wblock'd into another file, the `XrefObjectId` still refers to the original object, and not to the new object.

### C#

```
public struct XrefObjectId {
}
```

### Visual Basic

```
Public Structure XrefObjectId
End Structure
```

### Links

[XrefObjectId Constructor](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__OVERLOADED_XrefObjectId_Autodesk_AutoCAD_DatabaseServices_XrefObjectId.html), [XrefObjectId Methods](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_DatabaseServices_XrefObjectId.html), [XrefObjectId Operators](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Operators_Autodesk_AutoCAD_DatabaseServices_XrefObjectId.html), [XrefObjectId Properties](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_DatabaseServices_XrefObjectId.html)
