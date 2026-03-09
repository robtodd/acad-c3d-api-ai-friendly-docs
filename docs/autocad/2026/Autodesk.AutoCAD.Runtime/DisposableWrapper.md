### Description

This class implements the `IDisposable` interface and is the common base class for all ObjectARX managed wrapper classes. It provides the wrapper that creates a managed object from an unmanaged ObjectARX pointer. It also provides access to a wrapper object's underlying unmanaged pointer.

### Class Hierarchy

```
Autodesk.AutoCAD.Runtime.DisposableWrapper
    Autodesk.AutoCAD.Runtime.PointCloudExtractor
    Autodesk.AutoCAD.Runtime.ProfileCurve2d
    Autodesk.AutoCAD.Runtime.ProgressMeter
    Autodesk.AutoCAD.Runtime.RXObject
    Autodesk.AutoCAD.Runtime.SystemVariableEnumerator
    Autodesk.AutoCAD.Runtime.Variable
    Autodesk.AutoCAD.Runtime.Variable.RangeInfo
    Autodesk.AutoCAD.Runtime.Variables
```

### C#

```
public abstract class DisposableWrapper : MarshalByRefObject, IDisposable;
```

### Visual Basic

```
Public abstract Class DisposableWrapper
Inherits MarshalByRefObject
Inherits IDisposable
```

### Links

[DisposableWrapper Constructor](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__OVERLOADED_DisposableWrapper_Autodesk_AutoCAD_Runtime_DisposableWrapper.html), [DisposableWrapper Methods](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_Runtime_DisposableWrapper.html), [DisposableWrapper Operators](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Operators_Autodesk_AutoCAD_Runtime_DisposableWrapper.html), [DisposableWrapper Properties](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_Runtime_DisposableWrapper.html)
