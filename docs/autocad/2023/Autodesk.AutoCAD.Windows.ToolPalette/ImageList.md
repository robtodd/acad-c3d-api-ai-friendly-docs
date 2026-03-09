### Description

This .NET class wraps the `AcTcImageList` ObjectARX class.

`ImageList` is used to manage the images associated with a catalog item. Multiple images with different sizes can be associated with a catalog item. Images of closely matching size are used for rendering the image. The constructor of this class is protected, so it cannot be created. The pointer to this object can be obtained using `CCatalogItem.GetImageList()`.

### Class Hierarchy

```
Autodesk.AutoCAD.Windows.ToolPalette.ImageList
```

### Visual Basic

```
Public sealed Class ImageList
Inherits DisposableWrapper
```

### C#

```
public sealed class ImageList : DisposableWrapper;
```

### Links

[ImageList Methods](https://help.autodesk.com/cloudhelp/2023/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_Windows_ToolPalette_ImageList.html), [ImageList Properties](https://help.autodesk.com/cloudhelp/2023/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_Windows_ToolPalette_ImageList.html)
