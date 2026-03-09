### Description

This class can be used with the `TypeDescriptionProviderAttribute` to associate a custom `TypeDescriptor` with a class (specified with T). The `GetTypeDescriptor()` method returns an instance of `TypeDescriptor`.

Usage:

```
[TypeDescriptionProviderAttribute(typeof(TypeDescriptionProvider))] class MyClass { ...
```

### Class Hierarchy

```
Autodesk.AutoCAD.ComponentModel.TypeDescriptionProvider
```

### Visual Basic

```
Public Class TypeDescriptionProvider(Of T)
Inherits TypeDescriptionProvider
```

### C#

```
public class TypeDescriptionProvider<T> : TypeDescriptionProvider;
```

### Links

[TypeDescriptionProvider Methods](https://help.autodesk.com/cloudhelp/2024/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_ComponentModel_TypeDescriptionProvider.html)
