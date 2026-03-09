### Description

This .NET class wraps the `AcPlPlotProgress` ObjectARX class.

The `PlotProgress` interface defines the behaviors that a plot progress dialog must implement. Applications can derive from this class or instantiate a default implementation of a plot progress dialog using `acplCreatePlotProgressDialog()`. Applications pass the dialog to the `PlotEngine`, which manages the dialog during the plotting operation.

### Class Hierarchy

```
Autodesk.AutoCAD.PlottingServices.PlotProgress
    Autodesk.AutoCAD.PlottingServices.PlotProgressDialog
```

### C#

```
public class PlotProgress : DisposableWrapper;
```

### Visual Basic

```
Public Class PlotProgress
Inherits DisposableWrapper
```

### Links

[PlotProgress Methods](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_PlottingServices_PlotProgress.html), [PlotProgress Properties](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_PlottingServices_PlotProgress.html)
