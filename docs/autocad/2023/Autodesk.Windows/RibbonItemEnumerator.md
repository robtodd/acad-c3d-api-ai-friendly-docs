### Description

The class RibbonItemEnumerator is used to recursively enumerate all the ribbon items in a panel source.

This class cannot be instantiated directly. An instance of this class is returned by the method RibbonPanelSource.GetItemEnumerator. This enumerator recursively enumerates all the items in the panel source, including the items in sub-panels (i.e., items in RibbonRowPanel objects).

### Class Hierarchy

```
Autodesk.Windows.RibbonItemEnumerator
```

### Visual Basic

```
Public Class RibbonItemEnumerator
Inherits IEnumerator
Inherits IDisposable
```

### C#

```
public class RibbonItemEnumerator : IEnumerator, IDisposable;
```

### Links

[RibbonItemEnumerator Methods](https://help.autodesk.com/cloudhelp/2023/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_Windows_RibbonItemEnumerator.html), [RibbonItemEnumerator Properties](https://help.autodesk.com/cloudhelp/2023/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_Windows_RibbonItemEnumerator.html)
