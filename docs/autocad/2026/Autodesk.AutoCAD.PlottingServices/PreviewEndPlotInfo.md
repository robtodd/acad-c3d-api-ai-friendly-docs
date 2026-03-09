### Description

This .NET class wraps the `ACPL_PREVIEWENDPLOT` ObjectARX class.

`ACPL_PREVIEWENDPLOT` contains information about the results of a plot preview operation.

Callers use `PlotEngine.EndPlot()` in order to obtain information about how the preview was terminated. Upon successful termination of `EndPlot()`, this structure is updated to contain information about how the preview was terminated. The `nStatus` member will be set to one of the `PreviewStatus` values.

### Class Hierarchy

```
Autodesk.AutoCAD.PlottingServices.PreviewEndPlotInfo
```

### C#

```
public sealed class PreviewEndPlotInfo : DisposableWrapper;
```

### Visual Basic

```
Public sealed Class PreviewEndPlotInfo
Inherits DisposableWrapper
```

### Links

[PreviewEndPlotInfo Properties](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_PlottingServices_PreviewEndPlotInfo.html)
