### Description

This .NET class wraps the `AcGsDevice` ObjectARX class.

`Device` is an abstraction of a drawing surface and encapsulates the underlying device to which graphics are rendered. At present, an `Device` corresponds to a GUI display window. Eventually, other classes of devices will be supported (such as hardcopy, file [.bmp, .wmf, .dwf], and clipboard).

An `Device` owns one or more `View`s and must manage damaged areas and delegate updates to these views. In addition, it responds to operating system notifications such as a change in window size forwarded from the underlying device by the graphics system (GS) client.

### Class Hierarchy

```
Autodesk.AutoCAD.GraphicsSystem.Device
```

### C#

```
public class Device : DisposableWrapper;
```

### Visual Basic

```
Public Class Device
Inherits DisposableWrapper
```

### Links

[Device Constructor](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__OVERLOADED_Device_Autodesk_AutoCAD_GraphicsSystem_Device.html), [Device Methods](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_GraphicsSystem_Device.html), [Device Properties](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_GraphicsSystem_Device.html)

### See Also

`Drawable`, `View`, `Model`, `Configuration`, `Manager`
