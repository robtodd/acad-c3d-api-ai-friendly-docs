### Description

This .NET class wraps the `AcTcCatalogItem` ObjectARX class.

`CatalogItem` is the base class for all catalog items. It encapsulates an item's common properties and behavior. This class is used to derive from and implement the following catalog items:

* Tool
* Package
* Palette
* Category
* Catalog
* Stock Tool

### Class Hierarchy

```
Autodesk.AutoCAD.Windows.ToolPalette.CatalogItem
    Autodesk.AutoCAD.Windows.ToolPalette.Category
    Autodesk.AutoCAD.Windows.ToolPalette.Package
    Autodesk.AutoCAD.Windows.ToolPalette.StockTool
    Autodesk.AutoCAD.Windows.ToolPalette.Tool
```

### Visual Basic

```
Public Class CatalogItem
Inherits DisposableWrapper
```

### C#

```
public class CatalogItem : DisposableWrapper;
```

### Links

[CatalogItem Constructor](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__OVERLOADED_CatalogItem_Autodesk_AutoCAD_Windows_ToolPalette_CatalogItem.html), [CatalogItem Methods](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_Windows_ToolPalette_CatalogItem.html), [CatalogItem Properties](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_Windows_ToolPalette_CatalogItem.html)
