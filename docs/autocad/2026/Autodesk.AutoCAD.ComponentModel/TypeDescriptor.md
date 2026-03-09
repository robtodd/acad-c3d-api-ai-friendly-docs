### Description

This class implements `Autodesk.AutoCAD.ComponentModel Classes.ITypeDescriptor`, which provides methods for adding/removing properties as well as adding and removing per-instance `PropertyProvider`s. There is a single instance for each type.

To get an instance associated with a given type at runtime:

```
ITypeDescriptor td = TypeManager.Instance[typeof(Circle)];
```

The type parameter must specify a class that has been attributed using the `ACDB_TYPEDESCRIPTIONPROVIDER` macro, which inserts an attribute that specifies a custom `TypeDescriptionProvider` class.

### Class Hierarchy

```
Autodesk.AutoCAD.ComponentModel.ITypeDescriptor
    Autodesk.AutoCAD.ComponentModel.TypeDescriptor
```

### C#

```
public class TypeDescriptor : ITypeDescriptor;
```

### Visual Basic

```
Public Class TypeDescriptor
Inherits ITypeDescriptor
```

### Links

[TypeDescriptor Methods](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_ComponentModel_TypeDescriptor.html), [TypeDescriptor Properties](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_ComponentModel_TypeDescriptor.html)
