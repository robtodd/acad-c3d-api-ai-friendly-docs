### Description

This .NET class wraps the `IAcadToolProperties` ObjectARX class.

`IAcadToolProperties` can be used by the tool's COM object to get and set properties of the tool, such as name, description, and image. After the COM object is created, the framework passes the `IAcadToolProperties` interface to the COM object in `IAcadTool.SetToolProperties()`. The COM object should cache this pointer and use it to get and set the display properties of the tool.

### Class Hierarchy

```
Autodesk.AutoCAD.Windows.ToolPalette.IAcadToolProperties
```

### Visual Basic

```
Public Interface IAcadToolProperties
```

### C#

```
public interface IAcadToolProperties;
```

### Links

[IAcadToolProperties Methods](https://help.autodesk.com/cloudhelp/2023/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_Windows_ToolPalette_IAcadToolProperties.html), [IAcadToolProperties Properties](https://help.autodesk.com/cloudhelp/2023/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_Windows_ToolPalette_IAcadToolProperties.html)
