### Description

This .NET class wraps the `AcDbAttribute` ObjectARX class.

The `Attribute` class represents the ATTRIB entity within AutoCAD. ATTRIB entities are associated with INSERT entities (`BlockReference` objects).

### Class Hierarchy

```
Autodesk.AutoCAD.DatabaseServices.DBObject
    Autodesk.AutoCAD.DatabaseServices.Entity
        Autodesk.AutoCAD.DatabaseServices.DBText
            Autodesk.AutoCAD.DatabaseServices.AttributeReference
```

### Visual Basic

```
Public Class AttributeReference
Inherits DBText
```

### C#

```
public class AttributeReference : DBText;
```

### Notes

To set all the non-`AttributeReference`-specific properties such as position, text string, text height, text rotation, and others, for the attribute, use the methods inherited from `Text`.

### Links

[AttributeReference Constructor](https://help.autodesk.com/cloudhelp/2023/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__OVERLOADED_AttributeReference_Autodesk_AutoCAD_DatabaseServices_AttributeReference.html), [AttributeReference Methods](https://help.autodesk.com/cloudhelp/2023/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_DatabaseServices_AttributeReference.html), [AttributeReference Properties](https://help.autodesk.com/cloudhelp/2023/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_DatabaseServices_AttributeReference.html)

### See Also

`DBObject`, `Entity`, `BlockReference`, `AttributeDefinition`
