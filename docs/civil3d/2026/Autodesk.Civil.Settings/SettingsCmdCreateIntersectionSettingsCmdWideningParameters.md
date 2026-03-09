Settings for the default widening parameters of new intersection

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        Autodesk.Civil.SettingsSettingsCmdCreateIntersectionSettingsCmdWideningParameters\
\
\
**Namespace:** [Autodesk.Civil.Settings](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class SettingsCmdWideningParameters : TreeOidWrapper
```

#### VB

```
Public NotInheritable Class SettingsCmdWideningParameters
	Inherits TreeOidWrapper
```

#### C++

```
public ref class SettingsCmdWideningParameters sealed : public TreeOidWrapper
```

The SettingsCmdCreateIntersectionSettingsCmdWideningParameters type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [LinearTransitionType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/986b562e-3c11-02aa-1e35-d5cfff873073.htm) | When Linear is selected as the Transition Type, this option lets you specify the type of linear transition used for the widening: By Length or By Taper Ratio. |
|  | [RadiusofCurve1](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0523b8ba-b093-eeb0-59c1-1afafe335240.htm) | When a curve option is selected as the Transition Type, this option lets you specify the radius for the first curve used in the widening. |
|  | [RadiusofCurve2](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/dfc76073-8a44-6936-8ed5-5d741c5070f5.htm) | When a curve option is selected as the Transition Type, this option lets you specify the radius for the second curve used in the widening. |
|  | [RadiusOfReverseCurve](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/63e7ab92-3693-0d47-26cc-51aafd5be4e7.htm) | When Curve-Curve - Reverse Curve is selected as the Transition Type, this option lets you specify the radius for the first and second curves used in the widening. |
|  | [TaperRation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f327b3c8-881d-8e19-36a1-d5a3d00676bd.htm) | When By Taper Ratio is selected as the Linear Transition Type, this option lets you specify the ratio of the tapering for the widening. |
|  | [TransitionLength](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/57b30675-25b6-df3e-c8fc-025a800ae616.htm) | When By Length is selected as the Linear Transition Type, this option lets you specify the length of the transition for the widening. |
|  | [TransitionType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/20f0b08f-5d94-92a4-76d3-2ad5c13ca0ff.htm) | Specifies the type of transition used for the widening: Linear, Curve-Line-Curve, Curve-Curve -Reverse Curve, or Curve - Reverse Curve. |
|  | [WidenedOffset](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5b75545b-989f-36a7-4f0b-a0a453950dc7.htm) | Specifies the elevation for the offset alignment that has been widened, at both the entrance to the intersection, and as it exits the intersection. |
|  | [WideningAtIncomingLane](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1d58cc2f-5e9e-8bc5-970b-e2c008b9ea4a.htm) | Specifies whether or not to widen the incoming lane as it enters the intersection. |
|  | [WideningAtOutgoingLane](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/28187037-dc37-891b-7a65-4574647bffd1.htm) | Specifies whether or not to widen the outgoing lane as it exits the intersection. |
|  | [WideningSegmentLength](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7ef0793f-7344-ef4d-2011-62af905f5a18.htm) | Specifies the length of the offset alignment that will be widened, at both the entrance to the intersection, and as it exits the intersection. |

## See Also

#### Reference

[Autodesk.Civil.Settings Namespace](_index.md)
