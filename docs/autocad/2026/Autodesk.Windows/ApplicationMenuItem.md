### Description

The ApplicationMenuItem class is used to manage a single menu item and its sub-menu items in a hierarchical structure in the application menu.

This class supports the following menu item types:

* regular menu item, which executes a command
* split button type menu item
* popup menu item, which opens a sub-menu.

The split button type menu item is supported only in the first-level menu.

### Class Hierarchy

```
Autodesk.Windows.RibbonItem
    Autodesk.Windows.RibbonCommandItem
        Autodesk.Windows.RibbonMenuItem
            Autodesk.Windows.ApplicationMenuItem
```

### C#

```
public class ApplicationMenuItem : RibbonMenuItem;
```

### Visual Basic

```
Public Class ApplicationMenuItem
Inherits RibbonMenuItem
```

### Links

[ApplicationMenuItem Properties](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_Windows_ApplicationMenuItem.html)
