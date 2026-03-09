### Description

This .NET class wraps the `AcDbFilter` ObjectARX class.

This class defines a "query." It provides the "key" to the `CompositeFilteredBlockIterator`, for which the corresponding index is obtained through the `IndexClass` property.

The `AcDbSpatialFilter.IndexClass` property will return `SpatialIndex.Desc`.

Applications that need to provide their own indexing scheme need to provide versions of these three classes:

* [Index](Index.md)
* `Filter`
* `FilteredBlockIterator`

### Class Hierarchy

```
Autodesk.AutoCAD.DatabaseServices.DBObject
    Autodesk.AutoCAD.DatabaseServices.Filters.Filter
        Autodesk.AutoCAD.DatabaseServices.Filters.LayerFilter
        Autodesk.AutoCAD.DatabaseServices.Filters.SpatialFilter
```

### C#

```
public abstract class Filter : DBObject;
```

### Visual Basic

```
Public abstract Class Filter
Inherits DBObject
```

### Links

[Filter Properties](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_DatabaseServices_Filters_Filter.html)
