### Description

This class defines a custom attribute that marks an assembly as an ObjectDBX/AutoCAD extension. The type that this attribute represents must implement the `IExtensionApplication` interface. When the assembly is loaded, this attribute is used to create an instance of the application's entry point type.

### Class Hierarchy

```
Autodesk.AutoCAD.Runtime.ExtensionApplicationAttribute
```

### C#

```
public sealed class ExtensionApplicationAttribute : Attribute;
```

### Visual Basic

```
Public sealed Class ExtensionApplicationAttribute
Inherits Attribute
```

### Links

[ExtensionApplicationAttribute Properties](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_Runtime_ExtensionApplicationAttribute.html)
