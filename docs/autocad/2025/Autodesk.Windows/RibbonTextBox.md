### Description

This class is used to create text box in ribbon.

RibbonTextBox supports editing values of any data type. If any data type other than string is required you need to derive from this class and implement the virtual methods for converting the value from and to string.

### Class Hierarchy

```
Autodesk.Windows.RibbonItem
    Autodesk.Windows.RibbonTextBox
```

### Visual Basic

```
Public Class RibbonTextBox
Inherits RibbonItem
Inherits IResizableWidget
Inherits IRibbonTextProperties
```

### C#

```
public class RibbonTextBox : RibbonItem, IResizableWidget, IRibbonTextProperties;
```

### Links

[RibbonTextBox Fields](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Fields_Autodesk_Windows_RibbonTextBox.html), [RibbonTextBox Methods](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_Windows_RibbonTextBox.html), [RibbonTextBox Properties](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_Windows_RibbonTextBox.html)
