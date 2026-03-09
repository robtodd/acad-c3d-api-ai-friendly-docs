### Description

This .NET class wraps the [AcUnderlayLayer](http://beehive-stage.autodesk.com/community/service/rest/cloudhelp/resource/cloudhelpchannel/guidcrossbook/jsonp?v=2023&l=ENU&p=OARX&guid=OARX-ManagedRefGuide-AcUnderlayLayer) ObjectARX class.

`UnderlayLayer` is an abstract class that represents underlay layers in the drawing.

Underlays are similar to raster images but their content is snappable. An `UnderlayReference` must reference a compatible `UnderlayDefinition`. The `UnderlayReference` is responsible for the placement of the content within the drawing while `UnderlayDefinition` handles the linkage to the underlay content.

Instances of `UnderlayReference` derived concrete classes are inserted in a block table record. Instances of `UnderlayDefinition` derived concrete classes are inserted into a dictionary of the named object.

### Class Hierarchy

```
Autodesk.AutoCAD.DatabaseServices.UnderlayLayer
```

### Visual Basic

```
Public Class UnderlayLayer
Inherits DisposableWrapper
```

### C#

```
public class UnderlayLayer : DisposableWrapper;
```

### Links

[UnderlayLayer Properties](https://help.autodesk.com/cloudhelp/2023/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_DatabaseServices_UnderlayLayer.html)
