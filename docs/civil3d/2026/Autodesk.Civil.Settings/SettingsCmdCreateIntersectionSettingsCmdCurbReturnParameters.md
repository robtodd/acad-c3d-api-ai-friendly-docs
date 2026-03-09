Settings for the default curb return parameters of new intersection

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        Autodesk.Civil.SettingsSettingsCmdCreateIntersectionSettingsCmdCurbReturnParameters\
\
\
**Namespace:** [Autodesk.Civil.Settings](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class SettingsCmdCurbReturnParameters : TreeOidWrapper
```

#### VB

```
Public NotInheritable Class SettingsCmdCurbReturnParameters
	Inherits TreeOidWrapper
```

#### C++

```
public ref class SettingsCmdCurbReturnParameters sealed : public TreeOidWrapper
```

The SettingsCmdCreateIntersectionSettingsCmdCurbReturnParameters type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [ChamferFilletLengthAlongIncomingLane](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4ebf2215-1b56-df35-5562-cf49cba57a33.htm) | When Chamfer is selected as the curb return type, this option lets you specify the length of the curb return’s chamfer fillet along the incoming lane. |
|  | [ChamferFilletLengthAlongOutgoingLane](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/90da1199-e2e6-4364-04a8-5b7cf6e1ea99.htm) | When Chamfer is selected as the curb return type, this option lets you specify the length of the curb return’s chamfer fillet along the outgoing lane. |
|  | [CircularFilletRadius](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4646486f-46c1-52c9-bc22-0abf1727993d.htm) | When Circular Fillet is selected as the curb return type, this option lets you specify the radius for the circular fillet on the curb return. |
|  | [CurbReturnType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cb08c907-1939-23e8-e536-38b37480729c.htm) | Specifies the type of curb return used for the intersection: Chamfer, Circular Fillet, or 3-Centered Arcs. |
|  | [LengthOfCurve1](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0be4d66a-ef41-607d-430c-24098f82e1ce.htm) | When 3-Centered Arcs is selected as the curb return type, this option lets you specify the length for the first curve on the curb return. |
|  | [LengthOfCurve3](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/04be0980-9d87-bd01-a6b5-a6e0ffdd80fa.htm) | When 3-Centered Arcs is selected as the curb return type, this option lets you specify the length for the third curve on the curb return. |
|  | [RadiusOfCurve1](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/08d97e2e-e47c-e843-93b6-b4750bc311ad.htm) | When 3-Centered Arcs is selected as the curb return type, this option lets you specify the radius for the first curve on the curb return. |
|  | [RadiusOfCurve2](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2c087b5a-1a75-1f76-9e51-1bcc851100d2.htm) | When 3-Centered Arcs is selected as the curb return type, this option lets you specify the radius for the second curve on the curb return. |
|  | [RadiusOfCurve3](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8e25e8a6-10aa-9b68-e178-da2c78e41595.htm) | When 3-Centered Arcs is selected as the curb return type, this option lets you specify the radius for the third curve on the curb return. |

## See Also

#### Reference

[Autodesk.Civil.Settings Namespace](_index.md)
