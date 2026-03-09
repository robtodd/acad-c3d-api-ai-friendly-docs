### Description

Represents a scale factor.

### Visual Basic

```
Public Structure ScaleFactor
Inherits IComparable
Inherits IEquatable
  Public static One As ScaleFactor = > <One>k__BackingField
  Public static Zero As ScaleFactor = > <Zero>k__BackingField
  Public static System As ScaleFactor = > DisplayDeviceInfo.Primary.Scale
End Structure
```

### C#

```
public struct ScaleFactor : IComparable<ScaleFactor>, IEquatable<ScaleFactor> {
  public static ScaleFactor One = > <One>k__BackingField;
  public static ScaleFactor Zero = > <Zero>k__BackingField;
  public static ScaleFactor System = > DisplayDeviceInfo.Primary.Scale;
}
```

### Dynamic-Link Library (DLL)

AdUIMgd.dll

### Links

[ScaleFactor Constructor](https://help.autodesk.com/cloudhelp/2023/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__OVERLOADED_ScaleFactor_Autodesk_Windows_ScaleFactor.html), [ScaleFactor Fields](https://help.autodesk.com/cloudhelp/2023/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Fields_Autodesk_Windows_ScaleFactor.html), [ScaleFactor Methods](https://help.autodesk.com/cloudhelp/2023/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_Windows_ScaleFactor.html), [ScaleFactor Operators](https://help.autodesk.com/cloudhelp/2023/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Operators_Autodesk_Windows_ScaleFactor.html)
