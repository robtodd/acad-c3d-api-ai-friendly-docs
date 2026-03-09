### Description

This .NET class wraps ObjectARX class AcDbDimensionStyleOverrule. it overrules a subset of dimension style related operations that Dimension (AcDbDimension) class specifies. It is intended as a base class for clients who want to alter some or all behavior of a given AcDbDimension-derived class. At the base level, each default implementation simply calls the corresponding method in the target class.

### Class Hierarchy

```
Autodesk.AutoCAD.DatabaseServices.DimensionStyleOverrule
```

### C#

```
public abstract class DimensionStyleOverrule : Overrule;
```

### Visual Basic

```
Public abstract Class DimensionStyleOverrule
Inherits Overrule
```

### Links

[DimensionStyleOverrule Methods](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_DatabaseServices_DimensionStyleOverrule.html)
