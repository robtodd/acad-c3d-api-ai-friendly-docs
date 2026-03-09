### Description

This .NET class wraps the `AcDbHostApplicationServices` ObjectARX class.

The `HostApplicationServices` class provides various services to host applications at runtime. These services are defined by the RealDWG client.

A RealDWG host application must provide a class derived from `HostApplicationServices`. A default service is not provided.

The controller and transaction methods of this class specify the undo controller and transaction manager that your application will use. You are not required to override or call these methods. The Internet methods allow your application to use URLs (Uniform Resource Locators) directly in your code or through a browser. The methods in the system functions group should generally not be overridden in your host application services class. These methods are set during construction of `HostApplicationServices` and do not need to be changed.

### Class Hierarchy

```
Autodesk.AutoCAD.DatabaseServices.HostApplicationServices
```

### Visual Basic

```
Public abstract Class HostApplicationServices
Inherits RXObject
```

### C#

```
public abstract class HostApplicationServices : RXObject;
```

### Links

[HostApplicationServices Methods](https://help.autodesk.com/cloudhelp/2023/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_DatabaseServices_HostApplicationServices.html), [HostApplicationServices Properties](https://help.autodesk.com/cloudhelp/2023/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_DatabaseServices_HostApplicationServices.html)
