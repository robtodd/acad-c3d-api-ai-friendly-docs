Slope patterns are slope indicator lines. They have one or more repeating lines that are aligned with the flow direction. The lines can be the length of the slope or less. They can have a predefined symbol or an AutoCAD block inserted at one end.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]\
    Autodesk.Civil.DatabaseServicesCorridorSlopePattern\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class CorridorSlopePattern : [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
```

#### VB

```
Public NotInheritable Class CorridorSlopePattern
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
```

#### C++

```
public ref class CorridorSlopePattern sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
```

The CorridorSlopePattern type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [BaselineGuid](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/7e414945-c768-495c-3128-8646e6f72d0d.htm) | Gets the GUID of baseline which [FeatureLine1](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1bce4c14-f98e-d218-b013-4fe874313005.htm) relates to. |
|  | [BaselineId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/062f6cf0-6aab-506b-c442-c0caef4bc8fa.htm) | Gets the object id of baseline which [FeatureLine1](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1bce4c14-f98e-d218-b013-4fe874313005.htm) relates to. For corridor baselines using alginment, it is the alignment id. For corridor baselines using feature line, it is the temp hidden alignment id. |
|  | [CorridorId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a88184e3-ba76-1388-1579-43f7fe5087e1.htm) | Gets the ObjectId of the parent Corridor. |
|  | [EndStation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1f54d79e-d961-255b-68cc-499d392edf53.htm) | Gets or sets the end station for this CorridorSlopePattern. |
|  | [FeatureLine1](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1bce4c14-f98e-d218-b013-4fe874313005.htm) | Gets the first corridor feature line of the CorridorSlopePattern. |
|  | [FeatureLine2](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/30a47f49-665f-3ec7-fe47-716e45d6f8b7.htm) | Gets the second corridor feature line of the CorridorSlopePattern. |
|  | [StartStation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b9d7ea8e-ad06-3c18-8759-0690f437f467.htm) | Gets or sets the start station for this CorridorSlopePattern. |
|  | [StyleId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/aec3b998-facd-c040-ccbd-cb5a14bbd12b.htm) | Gets or Sets the CorridorSlopePattern's style Id. |
|  | [StyleName](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/e758a771-322c-4e51-3a9c-30621c5e2c8d.htm) | Gets or Sets the CorridorSlopePattern's style name. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [GetGeometries](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/d731a092-d3ba-18f7-f821-4ab70c61f406.htm) | Gets an in-memory DBObjectCollection that are drawn in the canvas for this CorridorSlopePattern. |
|  | [GetGeometries(Int32)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/072007e3-3db2-d102-b5c1-6eda7bd17719.htm) | Gets an in-memory DBObjectCollection that are drawn in the canvas within a corridor region of this CorridorSlopePattern. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
