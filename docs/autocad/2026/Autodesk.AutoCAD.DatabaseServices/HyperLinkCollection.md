### Description

This .NET class wraps the `AcDbHyperlinkCollection` ObjectARX class.

This class is a collection of `Hyperlink` objects. The `HyperlinkCollection` deletes its contents when they are removed, and when the collection object itself is deleted. Hyperlinks in the collection are numbered from 0.

See the *ObjectARX Developer's Guide* for an example of how to use this class.

### Class Hierarchy

```
Autodesk.AutoCAD.DatabaseServices.HyperLinkCollection
```

### C#

```
public sealed class HyperLinkCollection : DisposableWrapper, IList;
```

### Visual Basic

```
Public sealed Class HyperLinkCollection
Inherits DisposableWrapper
Inherits IList
```

### Links

[HyperLinkCollection Methods](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_DatabaseServices_HyperLinkCollection.html), [HyperLinkCollection Properties](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_DatabaseServices_HyperLinkCollection.html)
