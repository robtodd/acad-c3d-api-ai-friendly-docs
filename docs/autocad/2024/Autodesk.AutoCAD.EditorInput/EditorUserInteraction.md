### Description

This class allows users to interact with AutoCAD from within an application-defined modal dialog box. The application that defines the modal dialog box gets an instance of this class by calling the `Editor.StartUserInteraction()` method, typically from the dialog box handler. While using this object, the dialog box can invoke the AutoCAD editor to allow the user to make selections. After the user finishes selecting, the window focus automatically returns to the dialog box.

### Class Hierarchy

```
Autodesk.AutoCAD.EditorInput.EditorUserInteraction
```

### Visual Basic

```
Public sealed Class EditorUserInteraction
Inherits IDisposable
```

### C#

```
public sealed class EditorUserInteraction : IDisposable;
```

### Links

[EditorUserInteraction Methods](https://help.autodesk.com/cloudhelp/2024/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_EditorInput_EditorUserInteraction.html)
