A corridor feature line is a connected series of points along a corridor created by joining those points from each assembly that share a particular code. Feature lines are used to build the 3D model of a corridor.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]\
    Autodesk.Civil.DatabaseServicesCorridorFeatureLine\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class CorridorFeatureLine : [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
```

#### VB

```
Public NotInheritable Class CorridorFeatureLine
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
```

#### C++

```
public ref class CorridorFeatureLine sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
```

The CorridorFeatureLine type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [CodeName](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f4f72b05-9478-c1b9-6d73-2141d31a2fc1.htm) | Gets the code name used to construct the feature line. |
|  | [CorridorId](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/a8f06cb2-eb3d-32c1-c84a-1e8fe948bc49.htm) | Gets the ObjectId of the parent Corridor. |
|  | [FeatureLinePoints](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/7494e27f-cd83-1d38-b15f-e244908fc0b7.htm) | Gets the collection of all points that make up the feature line. |
|  | [StyleId](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/e5b5b163-9012-9752-1b2d-54d71d4eed41.htm) | Gets or Sets the FeatureLine's style Id. |
|  | [StyleName](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/c5c10eee-7f28-3381-bb97-b72793df3ebf.htm) | Gets or Sets the FeatureLine's style name. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [ExportAsAlignment](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/0234ca7f-aee2-1be8-2a48-a1d11f803e1e.htm) | Exports a corridor feature line as an alignment. |
|  | [ExportAsGradingFeatureLine(ObjectId, Boolean)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/29c556a9-3410-c58f-791a-1c43762f8a86.htm) | Exports the feature line as a grading feature line. |
|  | [ExportAsGradingFeatureLine(ObjectId, Boolean, String, ObjectId, ObjectId, GradingSmoothOption)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/9fd63504-ffc8-24f6-1dff-89898cf1fcfa.htm) | Exports the feature line as a grading feature line. |
|  | [ExportAsPolyline3d](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/dbd9093a-5c93-6443-774d-7a871943f339.htm) | **Obsolete.**  Exports the feature line as a polyline. |
|  | [ExportAsPolyline3dCollection](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/847a69d8-f8be-2be0-c1fc-070269b147b3.htm) | Exports the feature line as a collection of polyline. |
|  | [ExportAsProfile](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/a4581220-a4c9-51d1-c76b-d95892529c8a.htm) | Exports a corridor feature line as a profile. |

## Example

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
