### Description

This .NET class wraps the AduiPaletteSet ObjectARX class. This class now supports themed icons for the Palette set icon that is displayed in the caption of the palette set. The new Theme-based Icon methods supercede the SetIcon and GetIcon methods of a Winforms of WPF palette set is to be themed. If a palette set does not support theming, then the new themed APIs need not be used.

### Class Hierarchy

```
Autodesk.AutoCAD.Windows.PaletteSet
```

### Visual Basic

```
Public Class PaletteSet
Inherits Autodesk.AutoCAD.Windows.Window
Inherits ICollection
```

### C#

```
public class PaletteSet : Autodesk.AutoCAD.Windows.Window, ICollection;
```

### Links

[PaletteSet Constructor](https://help.autodesk.com/cloudhelp/2023/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__OVERLOADED_PaletteSet_Autodesk_AutoCAD_Windows_PaletteSet.html), [PaletteSet Methods](https://help.autodesk.com/cloudhelp/2023/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_Windows_PaletteSet.html), [PaletteSet Properties](https://help.autodesk.com/cloudhelp/2023/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_Windows_PaletteSet.html), [PaletteSet Events](https://help.autodesk.com/cloudhelp/2023/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Events_Autodesk_AutoCAD_Windows_PaletteSet.html)
