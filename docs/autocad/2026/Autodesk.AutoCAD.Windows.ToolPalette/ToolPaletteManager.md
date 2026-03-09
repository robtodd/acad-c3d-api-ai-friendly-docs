### Description

This .NET class wraps the `AcTcManager` ObjectARX class.

`ToolPaletteManager`, the tool manager, contains and manages stock tool and workspace catalogs. Stock tools are stored in stock tool files (as either one stock tool per file or multiple stock tools in a catalog file). Stock tool files are stored in the stock tool catalog directory.

Workspace catalogs are stored as catalog files in the workspace catalogs directory. At startup, the tool manager reads the stock tool files and loads the stock tools found in them. Then it loads the workspace catalogs from the workspace catalogs directory.

### Class Hierarchy

```
Autodesk.AutoCAD.Windows.ToolPalette.ToolPaletteManager
```

### C#

```
public sealed class ToolPaletteManager : DisposableWrapper;
```

### Visual Basic

```
Public sealed Class ToolPaletteManager
Inherits DisposableWrapper
```

### Links

[ToolPaletteManager Methods](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_Windows_ToolPalette_ToolPaletteManager.html), [ToolPaletteManager Properties](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_Windows_ToolPalette_ToolPaletteManager.html)
