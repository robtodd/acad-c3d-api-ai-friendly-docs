This class encapsulates the properties and operations of a connected alignment object with curve type SCS.

## Inheritance Hierarchy

SystemObject\
  [Autodesk.Civil.DatabaseServicesConnectedAlignmentInfo](ConnectedAlignmentInfo.md)\
    Autodesk.Civil.DatabaseServicesConnectedAlignmentSCSInfo\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class ConnectedAlignmentSCSInfo : ConnectedAlignmentInfo
```

#### VB

```
Public NotInheritable Class ConnectedAlignmentSCSInfo
	Inherits ConnectedAlignmentInfo
```

#### C++

```
public ref class ConnectedAlignmentSCSInfo sealed : public ConnectedAlignmentInfo
```

The ConnectedAlignmentSCSInfo type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [ConnectionOverlapLengthIn](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/0c37ca5d-4806-c58c-014d-26c6b36aab4a.htm) | Gets or sets overlap length to generate profile from the profile of incoming Alignment.  (Inherited from [ConnectedAlignmentInfo](ConnectedAlignmentInfo.md)) |
|  | [ConnectionOverlapLengthOut](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6929b569-7cb2-b516-ac31-e063af93bf5f.htm) | Gets or sets overlap length to generate profile from the profile of outgoing Alignment.  (Inherited from [ConnectedAlignmentInfo](ConnectedAlignmentInfo.md)) |
|  | [CurveGroupType](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/e7112920-4bdc-cedb-f26d-6a6df87a18e5.htm) | Gets the curve group type of the connected Alignment.  (Inherited from [ConnectedAlignmentInfo](ConnectedAlignmentInfo.md)) |
|  | [CurveRadius](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/98502292-9ee0-cc35-5127-b1e86ae5f2cb.htm) | Gets or sets the curve radius of the SCS. |
|  | [GreaterThan180](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/8675dcd8-b33e-281a-d2a8-f0162c52180d.htm) | Gets whether the curve group is greater than 180 or less than 180. set GreaterThan180 is not exposed because changing this property after creation will cause issues  (Inherited from [ConnectedAlignmentInfo](ConnectedAlignmentInfo.md)) |
|  | [IncomingParentAlignmentId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b7a3802c-1c07-d620-68ce-f9f04f4a8896.htm) | Gets the ObjectId of the incoming parent alignment.  (Inherited from [ConnectedAlignmentInfo](ConnectedAlignmentInfo.md)) |
|  | [OffsetIn](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2379202a-274a-03b9-3d7d-16eae9c4a1f2.htm) | Gets or sets the offset value for incoming component.  (Inherited from [ConnectedAlignmentInfo](ConnectedAlignmentInfo.md)) |
|  | [OffsetOut](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/591337a8-78b4-4246-2a11-d8415712cf28.htm) | Gets or sets the offset value for outgoing component.  (Inherited from [ConnectedAlignmentInfo](ConnectedAlignmentInfo.md)) |
|  | [OutgoingParentAlignmentId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2ea1ae1e-fb69-a691-3575-dad6a51c0279.htm) | Gets the ObjectId of the outgoing parent alignment.  (Inherited from [ConnectedAlignmentInfo](ConnectedAlignmentInfo.md)) |
|  | [SpiralDefinition](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/9b4e7efa-6f05-7024-8ab6-4cebf1d4750b.htm) | Gets the spiral entity spiral type. |
|  | [SpiralInLength](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/134ef841-925f-798e-5add-16760eb62465.htm) | Gets or sets the spiral in length of the spiral before Arc with the same direction. |
|  | [SpiralOutLength](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/44c1cb8f-26eb-b798-2128-c68bbda6785f.htm) | Gets or sets the spiral out length of the spiral after Arc with the same direction. |
|  | [UpdateMode](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/9d3dda3a-4eba-d73a-d8b9-570f722e229f.htm) | Gets or sets the update mode in relationship to the parent Alignment.  (Inherited from [ConnectedAlignmentInfo](ConnectedAlignmentInfo.md)) |

## Remarks

ConnectedAlignmentSCSInfo object would be invalid if the parent alignment is deleted.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
