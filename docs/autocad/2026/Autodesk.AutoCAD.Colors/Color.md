### Description

This .NET class wraps the `AcCmColor` ObjectARX class.

`Color` represents colors in AutoCAD, either as RGB or AutoCAD color index.

Most color clients should use this existing class. Other clients (such as `Entity` and `SubEntityTraits`) will use `EntityColor` directly to save memory.

### Class Hierarchy

```
Autodesk.AutoCAD.Colors.Color
```

### C#

```
public sealed class Color : DisposableWrapper, IComparable, ICloneable;
```

### Visual Basic

```
Public sealed Class Color
Inherits DisposableWrapper
Inherits IComparable
Inherits ICloneable
```

### Links

[Color](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__OVERLOADED_Color_Autodesk_AutoCAD_Colors_Color.html), [Color Methods](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_Colors_Color.html), [Color Operators](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Operators_Autodesk_AutoCAD_Colors_Color.html), [Color Properties](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_Colors_Color.html)

### See Also

`Entity`
