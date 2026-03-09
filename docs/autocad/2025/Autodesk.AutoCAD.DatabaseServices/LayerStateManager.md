### Description

This .NET class wraps the `AcDbLayerStateManager` ObjectARX class.

The `LayerStateManager` class is used to access and manipulate individual layer states associated with a drawing database. The layer state manager is not implemented as a collection class. Instead it is intended for high-level access to layer state manager functions. For enumerating, listing, and other lower-level functions, developers should use the existing APIs to access the layer state dictionary within the layer table's extension dictionary. The specific name of the layer state dictionary is `ACAD_LAYERSTATES`.

### Class Hierarchy

```
Autodesk.AutoCAD.DatabaseServices.LayerStateManager
```

### Visual Basic

```
Public sealed Class LayerStateManager
Inherits RXObject
```

### C#

```
public sealed class LayerStateManager : RXObject;
```

### Links

[LayerStateManager Methods](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_DatabaseServices_LayerStateManager.html), [LayerStateManager Properties](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_DatabaseServices_LayerStateManager.html), [LayerStateManager Events](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Events_Autodesk_AutoCAD_DatabaseServices_LayerStateManager.html)
