### Description

This abstract class derives from `System.ComponentModelClasses.PropertyDescriptor` and provides some of the basic `PropertyDescriptor` functionality. Your derived class will need to provide implementation for `SetValue()` and `GetValue()`. Your constructor must also provide the name of the property to the baseclass constructor. This name will be used as a resource id/key.

The `DisplayName` property will use this as a key to locate the corresponding localized string within the resource file.

### Class Hierarchy

```
Autodesk.AutoCAD.ComponentModel.PropertyDescriptorBase
```

### Visual Basic

```
Public abstract Class PropertyDescriptorBase(Of TComponent, TPropertyValue)
Inherits PropertyDescriptor
```

### C#

```
public abstract class PropertyDescriptorBase<TComponent, TPropertyValue> : PropertyDescriptor;
```

### Links

[PropertyDescriptorBase Constructor](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__OVERLOADED_PropertyDescriptorBase_Autodesk_AutoCAD_ComponentModel_PropertyDescriptorBase.html), [PropertyDescriptorBase Methods](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_ComponentModel_PropertyDescriptorBase.html), [PropertyDescriptorBase Properties](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_ComponentModel_PropertyDescriptorBase.html)
