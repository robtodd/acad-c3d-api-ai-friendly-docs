### Description

Whenever a keyword representing a built-in OSNAP mode can be used, the keyword of any of the registered custom OSNAP modes can also be entered. These places include:

* establishing an OSNAP override whenever a point is being acquired.
* establishing the equivalent of running OSNAP modes via the -OSNAP command as explained in *AutoCAD User Guide* and *Reference*.
* invoking the AutoLISP (OSNAP) function

It can be specified as a running mode via the OSNAP command, setting the OSNAP system variable, or by on-the-fly OSNAP qualifiers for specific point acquisition as a transient OSNAP mode, and so on. Ideally, dialogs that correspond to OSNAP modes can be expanded to handle any of the registered OSNAP modes also. Typically, the `LocalModeString` would be visible to the user, and documented, while `GlobalModeString` would be used by programs intended to run on different localized versions of AutoCAD.

`CustomOsnapManager` defines the manager object for registered custom OSNAP modes. A custom OSNAP mode is defined by registering an instance of `CustomOsnapMode` with the `CustomOsnapManager` object. Custom modes are registered and deregistered through this object, they can be activated and deactivated, and the set of currently active modes can be queried through this object.

**Note:** This .NET class wraps the `AcDbCustomOsnapMode` and `AcDbCustomOsnapManager` ObjectARX classes.

### Class Hierarchy

```
Autodesk.AutoCAD.DatabaseServices.CustomObjectSnapMode
```

### C#

```
public sealed class CustomObjectSnapMode : DisposableWrapper;
```

### Visual Basic

```
Public sealed Class CustomObjectSnapMode
Inherits DisposableWrapper
```

### Links

[CustomObjectSnapMode Constructor](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__OVERLOADED_CustomObjectSnapMode_Autodesk_AutoCAD_DatabaseServices_CustomObjectSnapMode.html), [CustomObjectSnapMode Methods](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_DatabaseServices_CustomObjectSnapMode.html), [CustomObjectSnapMode Properties](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_DatabaseServices_CustomObjectSnapMode.html)

### See Also

`InputPoint`, `Glyph`
