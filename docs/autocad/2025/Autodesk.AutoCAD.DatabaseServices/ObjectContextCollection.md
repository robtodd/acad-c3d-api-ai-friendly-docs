### Description

This .NET class wraps the `AcDbObjectContextCollection` ObjectARX class.

An interface to an application-defined collection of `ObjectContext` objects.

Applications implement this interface to define custom object contexts for their context-sensitive objects. Applications must instantiate an instance of the collection (typically one instance for each database) and register it with the `ObjectContextManager` for each `Database` which needs to support the context type. Each context collection has a state; this is represented by the collection of contexts, the "current" context, and the ability to lock or unlock context instances.

### Class Hierarchy

```
Autodesk.AutoCAD.DatabaseServices.ObjectContextCollection
```

### Visual Basic

```
Public abstract Class ObjectContextCollection
Inherits RXObject
Inherits IEnumerable
```

### C#

```
public abstract class ObjectContextCollection : RXObject, IEnumerable;
```

### Links

[ObjectContextCollection Methods](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_DatabaseServices_ObjectContextCollection.html), [ObjectContextCollection Properties](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_DatabaseServices_ObjectContextCollection.html)
