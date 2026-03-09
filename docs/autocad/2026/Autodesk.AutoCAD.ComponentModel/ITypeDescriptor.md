### Description

This interface is implemented by `TypeDescriptor` and provides facilities for adding/removing `PropertyDescriptors` and `IPropertyProviders`. There is a single instance for each type. To access it, try:

```
ITypeDescriptor td = TypeManager.Instance[typeof(Circle)];
```

### Class Hierarchy

```
Autodesk.AutoCAD.ComponentModel.ITypeDescriptor
    Autodesk.AutoCAD.ComponentModel.TypeDescriptor
```

### C#

```
public interface ITypeDescriptor;
```

### Visual Basic

```
Public Interface ITypeDescriptor
```

### Links

[ITypeDescriptor Methods](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_ComponentModel_ITypeDescriptor.html), [ITypeDescriptor Properties](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_ComponentModel_ITypeDescriptor.html)
