### Description

This .NET class wraps the `AcDbGeoData` ObjectARX class.

This class maintains geo-location data, including `DwgPoint`, `UpDirection`, `NorthDirection` in drawing space, and latitude, longitude and elevation in geographic space. It is stored in the extension dictionary of model space block table record of `BlockTableRecord` object.

`GeoLocationData` also provides coordinate transformation functions to convert coordinates between DWG drawing space and geographic space.

### Class Hierarchy

```
Autodesk.AutoCAD.DatabaseServices.DBObject
    Autodesk.AutoCAD.DatabaseServices.GeoLocationData
```

### Visual Basic

```
Public Class GeoLocationData
Inherits DBObject
```

### C#

```
public class GeoLocationData : DBObject;
```

### Links

[GeoLocationData Methods](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Methods_Autodesk_AutoCAD_DatabaseServices_GeoLocationData.html), [GeoLocationData Properties](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-__MEMBERTYPE_Properties_Autodesk_AutoCAD_DatabaseServices_GeoLocationData.html)
