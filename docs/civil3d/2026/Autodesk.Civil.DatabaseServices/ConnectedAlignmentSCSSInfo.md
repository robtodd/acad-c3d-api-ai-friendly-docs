This class encapsulates the properties and operations of a connected alignment object with curve type SCSS.

## Inheritance Hierarchy

SystemObject\
  [Autodesk.Civil.DatabaseServicesConnectedAlignmentInfo](ConnectedAlignmentInfo.md)\
    Autodesk.Civil.DatabaseServicesConnectedAlignmentSCSSInfo\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class ConnectedAlignmentSCSSInfo : ConnectedAlignmentInfo
```

#### VB

```
Public NotInheritable Class ConnectedAlignmentSCSSInfo
	Inherits ConnectedAlignmentInfo
```

#### C++

```
public ref class ConnectedAlignmentSCSSInfo sealed : public ConnectedAlignmentInfo
```

The ConnectedAlignmentSCSSInfo type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [ConnectionOverlapLengthIn](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0c37ca5d-4806-c58c-014d-26c6b36aab4a.htm) | Gets or sets overlap length to generate profile from the profile of incoming Alignment.  (Inherited from [ConnectedAlignmentInfo](ConnectedAlignmentInfo.md)) |
|  | [ConnectionOverlapLengthOut](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6929b569-7cb2-b516-ac31-e063af93bf5f.htm) | Gets or sets overlap length to generate profile from the profile of outgoing Alignment.  (Inherited from [ConnectedAlignmentInfo](ConnectedAlignmentInfo.md)) |
|  | [CurveGroupType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e7112920-4bdc-cedb-f26d-6a6df87a18e5.htm) | Gets the curve group type of the connected Alignment.  (Inherited from [ConnectedAlignmentInfo](ConnectedAlignmentInfo.md)) |
|  | [CurveRadius](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7d2a7639-e32f-fefc-a7ce-adde8c9fd8f2.htm) | Gets or sets the curve radius of the SCSS. |
|  | [GreaterThan180](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8675dcd8-b33e-281a-d2a8-f0162c52180d.htm) | Gets whether the curve group is greater than 180 or less than 180. set GreaterThan180 is not exposed because changing this property after creation will cause issues  (Inherited from [ConnectedAlignmentInfo](ConnectedAlignmentInfo.md)) |
|  | [IncomingParentAlignmentId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b7a3802c-1c07-d620-68ce-f9f04f4a8896.htm) | Gets the ObjectId of the incoming parent alignment.  (Inherited from [ConnectedAlignmentInfo](ConnectedAlignmentInfo.md)) |
|  | [OffsetIn](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2379202a-274a-03b9-3d7d-16eae9c4a1f2.htm) | Gets or sets the offset value for incoming component.  (Inherited from [ConnectedAlignmentInfo](ConnectedAlignmentInfo.md)) |
|  | [OffsetOut](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/591337a8-78b4-4246-2a11-d8415712cf28.htm) | Gets or sets the offset value for outgoing component.  (Inherited from [ConnectedAlignmentInfo](ConnectedAlignmentInfo.md)) |
|  | [OutgoingParentAlignmentId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2ea1ae1e-fb69-a691-3575-dad6a51c0279.htm) | Gets the ObjectId of the outgoing parent alignment.  (Inherited from [ConnectedAlignmentInfo](ConnectedAlignmentInfo.md)) |
|  | [ReverseSpiralOutLength](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2ab710dc-52b4-28d1-0abd-cba017630b71.htm) | Gets or sets the spiral out length of the spiral after Arc with the reverse direction. It's valid for SCSS and SSCSS. |
|  | [SpiralDefinition](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/58578c54-6e44-581d-165f-bbec8e7aa742.htm) | Gets the spiral entity spiral type. |
|  | [SpiralInLength](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/749959d8-d362-f517-0e79-939502634e2f.htm) | Gets or sets the spiral in length of the spiral before Arc with the same direction. |
|  | [SpiralOutLength](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f83e6d82-2d65-7c77-d7cc-518d860b511e.htm) | Gets or sets the spiral out length of the spiral after Arc with the same direction. |
|  | [UpdateMode](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9d3dda3a-4eba-d73a-d8b9-570f722e229f.htm) | Gets or sets the update mode in relationship to the parent Alignment.  (Inherited from [ConnectedAlignmentInfo](ConnectedAlignmentInfo.md)) |

## Remarks

ConnectedAlignmentSCSSInfo object would be invalid if the parent alignment is deleted.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
