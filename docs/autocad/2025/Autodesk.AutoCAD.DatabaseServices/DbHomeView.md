### Description

This .NET class wraps the `AcDbHomeView` ObjectARX class.

This class objectifies the navigation home view.

### Class Hierarchy

```
Autodesk.AutoCAD.DatabaseServices.DbHomeView
```

### Visual Basic

```
Public Class DbHomeView
Inherits DisposableWrapper
Inherits ICloneable
```

### C#

```
public class DbHomeView : DisposableWrapper, ICloneable;
```

### Example

```
DbHomeView hv = HostApplicationServices.WorkingDatabase.HomeView;
AutoCAD.Geometry.Point3d pt = new AutoCAD.Geometry.Point3d(-1, -1, -1);
hv.Center = pt;
HostApplicationServices.WorkingDatabase.HomeView = hv;
```

### Links

[DbHomeView Methods](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_DatabaseServices_DbHomeView.html), [DbHomeView Operators](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Operators_Autodesk_AutoCAD_DatabaseServices_DbHomeView.html), [DbHomeView Properties](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_DatabaseServices_DbHomeView.html)
