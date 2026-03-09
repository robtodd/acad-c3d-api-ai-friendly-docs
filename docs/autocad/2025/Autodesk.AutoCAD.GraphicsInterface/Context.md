### Description

This .NET class wraps the `AcGiContext` ObjectARX class.

The context can be thought of as the root object of the regeneration. A single instance of an `Context`-derived class serves as a point of reference during a given regen. It is accessible via both `WorldDraw` and `ViewportDraw` and hence is always available to the client.

It is guaranteed that the `ViewportDraw` passed in to `ViewportDraw()` will return the same instance of `Context` as that returned by the instance of `WorldDraw` passed into the preceding call to `WorldDraw()`.

### Class Hierarchy

```
Autodesk.AutoCAD.GraphicsInterface.Context
```

### Visual Basic

```
Public abstract Class Context
Inherits RXObject
```

### C#

```
public abstract class Context : RXObject;
```

### Links

[Context Constructor](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__OVERLOADED_Context_Autodesk_AutoCAD_GraphicsInterface_Context.html), [Context Methods](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_GraphicsInterface_Context.html), [Context Properties](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_GraphicsInterface_Context.html)
