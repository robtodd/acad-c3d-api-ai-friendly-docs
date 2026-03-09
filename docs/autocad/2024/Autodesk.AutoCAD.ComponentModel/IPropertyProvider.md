### Description

Provides access to optional or "per-instance" properties. Objects that implement this interface can be used by the `TypeDescriptor` class to provide access to per-instance properties. The system will automatically call the `GetProperties` method if the `Provider` has been added to the `TypeDescriptor` either via the `PropertyProviderAttribute` or at runtime via `TypeDescriptor.AddPropertyProvider`.

### Class Hierarchy

```
Autodesk.AutoCAD.ComponentModel.IPropertyProvider
```

### Visual Basic

```
Public Interface IPropertyProvider
```

### C#

```
public interface IPropertyProvider;
```

### Links

[IPropertyProvider Methods](https://help.autodesk.com/cloudhelp/2024/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_ComponentModel_IPropertyProvider.html)
