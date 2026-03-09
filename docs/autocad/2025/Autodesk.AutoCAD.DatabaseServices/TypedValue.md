### Description

This value type may contain objects of various types. The type of the value is indicated by this object's `TypeCode` property, which is analogous to the `restype` member of the ObjectARX resbuf structure. See *ObjectARX Developer's Guide* for more information on `resbuf`.

This type also defines XML serialization elements that correspond to the data types supported by the `resbuf` struct.

### Visual Basic

```
Public Structure TypedValue
Inherits IFormattable
End Structure
```

### C#

```
public struct TypedValue : IFormattable {
}
```

### Links

[TypedValue Constructor](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__OVERLOADED_TypedValue_Autodesk_AutoCAD_DatabaseServices_TypedValue.html), [TypedValue Methods](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_DatabaseServices_TypedValue.html), [TypedValue Properties](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_DatabaseServices_TypedValue.html), [TypedValue Operators](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Operators_Autodesk_AutoCAD_DatabaseServices_TypedValue.html)
