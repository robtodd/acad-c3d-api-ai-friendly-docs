### Description

This .NET class wraps the `AcArray<AcPlPlotConfigInfo, AcArrayObjectCopyReallocator<PlotConfigInfo> >` ObjectARX class.

`AcArrayObjectCopyReallocator` is a template class for dynamic arrays.

If the class you intend to contain requires the use of `operator=()` for the copying during reallocation, use `AcArrayObjectCopyReallocator` with the array. If the contained class can be copied safely by the `memcpy` operator, use the `AcArrayMemCopyReallocator` template instead.

### Class Hierarchy

```
Autodesk.AutoCAD.PlottingServices.PlotConfigInfoCollection
```

### C#

```
public sealed class PlotConfigInfoCollection : DisposableWrapper, ICollection, IEnumerable;
```

### Visual Basic

```
Public sealed Class PlotConfigInfoCollection
Inherits DisposableWrapper
Inherits ICollection
Inherits IEnumerable
```

### Links

[PlotConfigInfoCollection Methods](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_PlottingServices_PlotConfigInfoCollection.html), [PlotConfigInfoCollection Properties](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_PlottingServices_PlotConfigInfoCollection.html)
