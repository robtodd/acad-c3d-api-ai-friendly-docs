### Description

Represents an x and y pair of scale factors in two-dimensional space.

### Visual Basic

```
Public Structure ScaleFactor2D
Inherits IEquatable
  Public X As ScaleFactor = > this.<X>k__BackingField
  Public Y As ScaleFactor = > this.<Y>k__BackingField
  Public static One As ScaleFactor2D = > <One>k__BackingField
  Public static Zero As ScaleFactor2D = > <Zero>k__BackingField
  Public static System As ScaleFactor2D = > DisplayDeviceInfo.Primary.Scale2D
End Structure
```

### C#

```
public struct ScaleFactor2D : IEquatable<ScaleFactor2D> {
  public ScaleFactor X = > this.<X>k__BackingField;
  public ScaleFactor Y = > this.<Y>k__BackingField;
  public static ScaleFactor2D One = > <One>k__BackingField;
  public static ScaleFactor2D Zero = > <Zero>k__BackingField;
  public static ScaleFactor2D System = > DisplayDeviceInfo.Primary.Scale2D;
}
```

### Dynamic-Link Library (DLL)

AdUIMgd.dll

### Links

[ScaleFactor2D Constructor](https://help.autodesk.com/cloudhelp/2024/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__OVERLOADED_ScaleFactor2D_Autodesk_Windows_ScaleFactor2D.html), [ScaleFactor2D Fields](https://help.autodesk.com/cloudhelp/2024/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Fields_Autodesk_Windows_ScaleFactor2D.html), [ScaleFactor2D Methods](https://help.autodesk.com/cloudhelp/2024/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_Windows_ScaleFactor2D.html), [ScaleFactor2D Operators](https://help.autodesk.com/cloudhelp/2024/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Operators_Autodesk_Windows_ScaleFactor2D.html)
