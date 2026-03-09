The settings class for the unit zone.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        Autodesk.Civil.SettingsSettingsUnitZone\
\
\
**Namespace:** [Autodesk.Civil.Settings](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class SettingsUnitZone : TreeOidWrapper
```

#### VB

```
Public NotInheritable Class SettingsUnitZone
	Inherits TreeOidWrapper
```

#### C++

```
public ref class SettingsUnitZone sealed : public TreeOidWrapper
```

The SettingsUnitZone type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [AngularUnits](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d4353a87-c0fc-70a5-4a29-6c80528c9ea5.htm) | Gets or sets the AngleUnitType enum value that specifies the units in which angles are displayed. |
|  | [CoordinateSystemCode](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/01b9fc65-2b39-c792-391c-907ac402de80.htm) | Gets the coordinate system code string. |
|  | [DrawingScale](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e7a52f77-176e-2fb0-c01a-7f6d63d1a3f2.htm) | Gets the plotted size of various annotation-related components, such as label text, ticks, and band heights. If you change the scale, all annotation objects adjust accordingly. |
|  | [DrawingUnits](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/55a64796-1017-6157-d12f-6ef934f3c739.htm) | Gets the linear unit, either meters or feet, for distances, lengths, widths, and offsets in a drawing. |
|  | [ImperialToMetricConversion](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ee2567f6-649b-bf87-4558-a17649b43b88.htm) | Gets or sets the foot to meter conversion flag that determines what the unit "foot" means. |
|  | [MatchAutoCADVariables](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4aa1dee9-e446-aecf-9361-b1b19796c637.htm) | Synchronizes AutoCAD settings with Autodesk Civil 3D settings. Deprecated. |
|  | [ScaleObjectsFromOtherDrawings](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e225aff1-3f1f-1973-3beb-971e2bb2278d.htm) | Gets or sets the boolean value that specifies whether objects inserted from another drawing will be scaled if necessary to match drawing units in the current drawing. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [GetAllCodes](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7f013b49-89f9-8ba0-eb6b-1552f5d23e4b.htm) | Gets an array that specifies all avilable code strings. |
|  | [GetCoordinateSystemByCode](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/146d315d-d30e-c337-cbfe-e22e382f94e0.htm) | Gets an coordinate system by an code string. |

## See Also

#### Reference

[Autodesk.Civil.Settings Namespace](_index.md)
