### Description

This delegate acts as a call back for the `TaskDialog` class.

The methods which are encapsulated by this delegate include:

* `BeginInvoke()`
* `EndInvoke()`
* `Invoke()`

### C#

```
public delegate bool TaskDialogCallback(ActiveTaskDialog taskDialog, TaskDialogCallbackArgs args, object mpCallbackData);
```

### Visual Basic

```
Public Delegate Sub TaskDialogCallback(ActiveTaskDialog taskDialog, TaskDialogCallbackArgs args, object mpCallbackData) As bool
```
