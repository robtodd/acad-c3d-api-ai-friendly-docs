### Description

This .NET class wraps the `AcDbRadialDimension` ObjectARX class.

The `RadialDimension` class represents the radius dimension type in AutoCAD.

This dimension type requires a center point and a point on the curve being dimensioned in order to be able to draw the dimension line from the center point through the point on the curve. In addition, it utilizes a "leader length" value to determine how far the dimension line extends out past the curve before doing a horizontal dogleg (if necessary) to the annotation text.

### Class Hierarchy

```
Autodesk.AutoCAD.DatabaseServices.DBObject
    Autodesk.AutoCAD.DatabaseServices.Entity
        Autodesk.AutoCAD.DatabaseServices.Dimension
            Autodesk.AutoCAD.DatabaseServices.RadialDimension
```

### Visual Basic

```
Public Class RadialDimension
Inherits Dimension
```

### C#

```
public class RadialDimension : Dimension;
```

### Notes

When a newly created dimension entity is first closed, an anonymous block (an `BlockTableRecord` that contains all the appropriate line, arc, arrowhead solids, text, etc. and with \*D as the block name prefix) will automatically be created for it to reference for display.

The `leaderLength` setting is only used during the creation of the dimension (and even then only if the dimension is set to use the default text position value). After the dimension has been closed for the first time, changing the `leaderLength` value does not affect how the dimension displays, but the new setting is stored and shows up in DXF, AutoLISP, ADSRX, and the `leaderLength()` method.

If the dimension has been set to use the text position value rather than the default text position (that is, `Dimension.TextPosition` has been called), then the text position takes precedence over the `chordPoint` setting as well as the `leaderLength` value in placing the dimension line so that it is positioned properly relative to the text position.

So, when creating an `RadialDimension` for which the dimension line must align with the `centerPoint` and `chordPoint`, then the dimension should be set to use the default text position and the `leaderLength` should be used to position the text.

On the other hand, if the text position is more important than the chord points, then set the dimension to ignore the default text position and set the text position as desired.

### Links

[RadialDimension Constructor](https://help.autodesk.com/cloudhelp/2023/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__OVERLOADED_RadialDimension_Autodesk_AutoCAD_DatabaseServices_RadialDimension.html), [RadialDimension Properties](https://help.autodesk.com/cloudhelp/2023/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_DatabaseServices_RadialDimension.html)

### See Also

`DBObject`, `Entity`
