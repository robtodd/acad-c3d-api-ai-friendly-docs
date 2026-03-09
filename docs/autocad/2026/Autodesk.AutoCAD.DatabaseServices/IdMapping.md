### Description

`IdMapping` is used by the deep clone operation to map `ObjectIds` between original objects and their clones (using `IdPairs`).

### Class Hierarchy

```
Autodesk.AutoCAD.DatabaseServices.IdMapping
```

### C#

```
public sealed class IdMapping : RXObject, IEnumerable;
```

### Visual Basic

```
Public sealed Class IdMapping
Inherits RXObject
Inherits IEnumerable
```

### Notes

There is no method provided to clear all entries in an instance of `IdMapping`. A new instance must be created for each use in a deep clone operation. Making `IdMapping` unique for each deep clone operation makes it possible to use the instance address as a distinguishing identifier in deep clone notification.

`IdPair` instances that have been added to the map are destroyed when the `IDMapping` instance is destroyed.

### Links

[IdMapping Methods](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_DatabaseServices_IdMapping.html), [IdMapping Properties](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_DatabaseServices_IdMapping.html)

### See Also

[IdPair](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-RefGuide/files/OARX-RefGuide-Autodesk.AutoCAD.DatabaseServices.IdPair.htm), `Database.DeepCloneObjects`, `Database.AbortDeepClone`, `DBObject.DeepClone`, `DBObject.WblockClone`
