This class encapsulates the properties and operations of a connected alignment object with curve type CCC.

## Inheritance Hierarchy

SystemObject\
  [Autodesk.Civil.DatabaseServicesConnectedAlignmentInfo](ConnectedAlignmentInfo.md)\
    Autodesk.Civil.DatabaseServicesConnectedAlignmentCCCInfo\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class ConnectedAlignmentCCCInfo : ConnectedAlignmentInfo
```

#### VB

```
Public NotInheritable Class ConnectedAlignmentCCCInfo
	Inherits ConnectedAlignmentInfo
```

#### C++

```
public ref class ConnectedAlignmentCCCInfo sealed : public ConnectedAlignmentInfo
```

The ConnectedAlignmentCCCInfo type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [ArcInLength](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/c00abdeb-eb55-5e81-2c6d-12c4cd06db29.htm) | Gets or sets the length of the incoming Arc. |
|  | [ArcInRadius](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/df48bfd4-c1af-1de6-4192-49212714dc11.htm) | Gets or sets the radius of the incoming Arc. |
|  | [ArcMiddleRadius](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/46e3d862-07b5-73a4-938b-5292135fad93.htm) | Gets or sets the radius of the middle Arc. |
|  | [ArcOutLength](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5288ebf2-6cf0-c7c1-459a-0575f5f60dba.htm) | Gets or sets the length of the outgoing Arc. |
|  | [ArcOutRadius](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5af03c67-8ed5-14c2-cea5-8c3d767cf078.htm) | Gets or sets the radius of the outgoing Arc. |
|  | [ConnectionOverlapLengthIn](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/0c37ca5d-4806-c58c-014d-26c6b36aab4a.htm) | Gets or sets overlap length to generate profile from the profile of incoming Alignment.  (Inherited from [ConnectedAlignmentInfo](ConnectedAlignmentInfo.md)) |
|  | [ConnectionOverlapLengthOut](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6929b569-7cb2-b516-ac31-e063af93bf5f.htm) | Gets or sets overlap length to generate profile from the profile of outgoing Alignment.  (Inherited from [ConnectedAlignmentInfo](ConnectedAlignmentInfo.md)) |
|  | [CurveGroupType](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/e7112920-4bdc-cedb-f26d-6a6df87a18e5.htm) | Gets the curve group type of the connected Alignment.  (Inherited from [ConnectedAlignmentInfo](ConnectedAlignmentInfo.md)) |
|  | [GreaterThan180](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/8675dcd8-b33e-281a-d2a8-f0162c52180d.htm) | Gets whether the curve group is greater than 180 or less than 180. set GreaterThan180 is not exposed because changing this property after creation will cause issues  (Inherited from [ConnectedAlignmentInfo](ConnectedAlignmentInfo.md)) |
|  | [IncomingParentAlignmentId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b7a3802c-1c07-d620-68ce-f9f04f4a8896.htm) | Gets the ObjectId of the incoming parent alignment.  (Inherited from [ConnectedAlignmentInfo](ConnectedAlignmentInfo.md)) |
|  | [OffsetIn](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2379202a-274a-03b9-3d7d-16eae9c4a1f2.htm) | Gets or sets the offset value for incoming component.  (Inherited from [ConnectedAlignmentInfo](ConnectedAlignmentInfo.md)) |
|  | [OffsetOut](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/591337a8-78b4-4246-2a11-d8415712cf28.htm) | Gets or sets the offset value for outgoing component.  (Inherited from [ConnectedAlignmentInfo](ConnectedAlignmentInfo.md)) |
|  | [OutgoingParentAlignmentId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2ea1ae1e-fb69-a691-3575-dad6a51c0279.htm) | Gets the ObjectId of the outgoing parent alignment.  (Inherited from [ConnectedAlignmentInfo](ConnectedAlignmentInfo.md)) |
|  | [UpdateMode](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/9d3dda3a-4eba-d73a-d8b9-570f722e229f.htm) | Gets or sets the update mode in relationship to the parent Alignment.  (Inherited from [ConnectedAlignmentInfo](ConnectedAlignmentInfo.md)) |

## Remarks

ConnectedAlignmentCCCInfo object would be invalid if the parent alignment is deleted.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
