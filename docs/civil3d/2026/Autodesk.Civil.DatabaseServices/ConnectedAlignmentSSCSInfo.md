This class encapsulates the properties and operations of a connected alignment object with curve type SSCS.

## Inheritance Hierarchy

SystemObject\
  [Autodesk.Civil.DatabaseServicesConnectedAlignmentInfo](ConnectedAlignmentInfo.md)\
    Autodesk.Civil.DatabaseServicesConnectedAlignmentSSCSInfo\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class ConnectedAlignmentSSCSInfo : ConnectedAlignmentInfo
```

#### VB

```
Public NotInheritable Class ConnectedAlignmentSSCSInfo
	Inherits ConnectedAlignmentInfo
```

#### C++

```
public ref class ConnectedAlignmentSSCSInfo sealed : public ConnectedAlignmentInfo
```

The ConnectedAlignmentSSCSInfo type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [ConnectionOverlapLengthIn](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0c37ca5d-4806-c58c-014d-26c6b36aab4a.htm) | Gets or sets overlap length to generate profile from the profile of incoming Alignment.  (Inherited from [ConnectedAlignmentInfo](ConnectedAlignmentInfo.md)) |
|  | [ConnectionOverlapLengthOut](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6929b569-7cb2-b516-ac31-e063af93bf5f.htm) | Gets or sets overlap length to generate profile from the profile of outgoing Alignment.  (Inherited from [ConnectedAlignmentInfo](ConnectedAlignmentInfo.md)) |
|  | [CurveGroupType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e7112920-4bdc-cedb-f26d-6a6df87a18e5.htm) | Gets the curve group type of the connected Alignment.  (Inherited from [ConnectedAlignmentInfo](ConnectedAlignmentInfo.md)) |
|  | [CurveRadius](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/594a44a1-efbd-cd38-bb85-15928f853120.htm) | Gets or sets the curve radius of the SSCS. |
|  | [GreaterThan180](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8675dcd8-b33e-281a-d2a8-f0162c52180d.htm) | Gets whether the curve group is greater than 180 or less than 180. set GreaterThan180 is not exposed because changing this property after creation will cause issues  (Inherited from [ConnectedAlignmentInfo](ConnectedAlignmentInfo.md)) |
|  | [IncomingParentAlignmentId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b7a3802c-1c07-d620-68ce-f9f04f4a8896.htm) | Gets the ObjectId of the incoming parent alignment.  (Inherited from [ConnectedAlignmentInfo](ConnectedAlignmentInfo.md)) |
|  | [OffsetIn](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2379202a-274a-03b9-3d7d-16eae9c4a1f2.htm) | Gets or sets the offset value for incoming component.  (Inherited from [ConnectedAlignmentInfo](ConnectedAlignmentInfo.md)) |
|  | [OffsetOut](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/591337a8-78b4-4246-2a11-d8415712cf28.htm) | Gets or sets the offset value for outgoing component.  (Inherited from [ConnectedAlignmentInfo](ConnectedAlignmentInfo.md)) |
|  | [OutgoingParentAlignmentId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2ea1ae1e-fb69-a691-3575-dad6a51c0279.htm) | Gets the ObjectId of the outgoing parent alignment.  (Inherited from [ConnectedAlignmentInfo](ConnectedAlignmentInfo.md)) |
|  | [ReverseSpiralInLength](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/82f78908-1a81-0c94-0392-7b419ec61c8f.htm) | Gets or sets the spiral in length of the spiral before Arc with the reverse direction. |
|  | [SpiralDefinition](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e231f72e-292c-f5f8-7cb4-9e8b41ee590d.htm) | Gets the spiral entity spiral type. |
|  | [SpiralInLength](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e33dc46d-4333-fa24-0d11-b7bff6fa2b6c.htm) | Gets or sets the spiral in length of the spiral before Arc with the same direction. |
|  | [SpiralOutLength](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ba56292c-8798-3f89-bcfb-caca879c9c64.htm) | Gets or sets the spiral out length of the spiral after Arc with the same direction. |
|  | [UpdateMode](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9d3dda3a-4eba-d73a-d8b9-570f722e229f.htm) | Gets or sets the update mode in relationship to the parent Alignment.  (Inherited from [ConnectedAlignmentInfo](ConnectedAlignmentInfo.md)) |

## Remarks

ConnectedAlignmentSSCSInfo object would be invalid if the parent alignment is deleted.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
