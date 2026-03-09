### Description

This .NET class wraps the `AcDbAttributeDefinition` ObjectARX class.

The `AttributeDefinition` class represents the ATTDEF entity within AutoCAD. ATTDEF entities are used within block definitions (`BlockTableRecord`s) for AutoCAD to use as templates for creating ATTRIB entities (`Attribute` objects) when an INSERT (`BlockReference`) is created that references the block definition.

### Class Hierarchy

```
Autodesk.AutoCAD.DatabaseServices.DBObject
    Autodesk.AutoCAD.DatabaseServices.Entity
        Autodesk.AutoCAD.DatabaseServices.DBText
            Autodesk.AutoCAD.DatabaseServices.AttributeDefinition
```

### Visual Basic

```
Public Class AttributeDefinition
Inherits DBText
```

### C#

```
public class AttributeDefinition : DBText;
```

### Notes

To set all the non-`AttributeReference`-specific properties such as position, text string, text height, text rotation, etc. for the attribute, use the methods inherited from `Text`.

### Links

[AttributeDefinition Constructor](https://help.autodesk.com/cloudhelp/2024/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__OVERLOADED_AttributeDefinition_Autodesk_AutoCAD_DatabaseServices_AttributeDefinition.html), [AttributeDefinition Methods](https://help.autodesk.com/cloudhelp/2024/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_DatabaseServices_AttributeDefinition.html), [AttributeDefinition Properties](https://help.autodesk.com/cloudhelp/2024/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_DatabaseServices_AttributeDefinition.html)

### See Also

`DBObject`, `Entity`, `AttributeReference`
