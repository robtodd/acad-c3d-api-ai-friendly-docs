### Description

This .NET class wraps the `IAcPiPropertyDisplay` ObjectARX class.

Objects and commands implement `IAcPiPropertyDisplay` to customize display properties on a per-property basis.

If this interface is implemented, the Property Inspector invokes its methods to identify custom display attributes for every property. For static properties, the interface is queried on the `IUnknown` of the object/command. For dynamic properties, it is queried on either `IDynamicProperty` or `IDynamicProperty2` interface pointers.

### Class Hierarchy

```
Autodesk.AutoCAD.Windows.ToolPalette.IAcPiPropertyDisplay
    Autodesk.AutoCAD.Windows.ToolPalette.CustomToolBase
```

### Visual Basic

```
Public Interface IAcPiPropertyDisplay
```

### C#

```
public interface IAcPiPropertyDisplay;
```

### Links

[IAcPiPropertyDisplay Methods](https://help.autodesk.com/cloudhelp/2023/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_Windows_ToolPalette_IAcPiPropertyDisplay.html)
