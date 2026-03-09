### Description

This is the base class of RibbonRowPanel and RibbonFoldPanel. It is mostly for internal use except for providing some common properties between the two panels. Please use RibbonRowPanel and RibbonFoldPanel in your applications.

### Class Hierarchy

```
Autodesk.AutoCAD.Customization.ElementBase
    Autodesk.AutoCAD.Customization.VersionableElement
        Autodesk.AutoCAD.Customization.CustomizationElement
            Autodesk.AutoCAD.Customization.RibbonItem
            Autodesk.AutoCAD.Customization.ICustomizationContainer
                Autodesk.AutoCAD.Customization.AbstractRibbonSubPanel
                    Autodesk.AutoCAD.Customization.RibbonFoldPanel
                    Autodesk.AutoCAD.Customization.RibbonRowPanel
```

### Visual Basic

```
Public abstract Class AbstractRibbonSubPanel
Inherits RibbonItem
Inherits ICustomizationContainer
```

### C#

```
public abstract class AbstractRibbonSubPanel : RibbonItem, ICustomizationContainer;
```

### Links

[AbstractRibbonSubPanel Methods](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_Customization_AbstractRibbonSubPanel.html), [AbstractRibbonSubPanel Properties](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_Customization_AbstractRibbonSubPanel.html)
