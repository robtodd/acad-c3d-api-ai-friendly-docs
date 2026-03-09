### Description

This type allows users to extend various context (shortcut) menus in AutoCAD. There are 3 scenarios where this class can be used:

* Extending the default context (shortcut) menu. (See Application.AddDefaultContextMenuExtension>.)
* Extending the object context (shortcut) menu. (See Application.AddObjectContextMenuExtension>.)
* Extending the command context (shortcut) menu. (See CommandMethod.ContextMenuExtension>.)

### Class Hierarchy

```
Autodesk.AutoCAD.Windows.Menu
    Autodesk.AutoCAD.Windows.ContextMenuExtension
```

### Visual Basic

```
Public Class ContextMenuExtension
Inherits Menu
Inherits IDisposable
```

### C#

```
public class ContextMenuExtension : Menu, IDisposable;
```

### Links

[ContextMenuExtension Properties](https://help.autodesk.com/cloudhelp/2023/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_Windows_ContextMenuExtension.html), [ContextMenuExtension Events](https://help.autodesk.com/cloudhelp/2023/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Events_Autodesk_AutoCAD_Windows_ContextMenuExtension.html)
