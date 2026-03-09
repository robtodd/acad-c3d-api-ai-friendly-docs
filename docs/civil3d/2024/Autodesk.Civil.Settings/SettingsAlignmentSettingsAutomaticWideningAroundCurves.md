## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        Autodesk.Civil.SettingsSettingsAlignmentSettingsAutomaticWideningAroundCurves\
\
\
**Namespace:** [Autodesk.Civil.Settings](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class SettingsAutomaticWideningAroundCurves : TreeOidWrapper
```

#### VB

```
Public NotInheritable Class SettingsAutomaticWideningAroundCurves
	Inherits TreeOidWrapper
```

#### C++

```
public ref class SettingsAutomaticWideningAroundCurves sealed : public TreeOidWrapper
```

The SettingsAlignmentSettingsAutomaticWideningAroundCurves type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [AutomaticWideningAtCurves](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/1dc6273d-6bc8-87d4-8063-d2163e247a39.htm) | Boolean property to specify if automatic widenings should be added to curves. |
|  | [ManualTransitionLength](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/8bdc1e03-06ba-9282-64e4-724cc9f9198b.htm) | Property to specify the default transition length when the widening method is set to manual. |
|  | [ManualWideningWidth](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/1df58667-00cb-8e72-7b20-43d619e318dc.htm) | Property to specify the default widening width when the widening method is set to manual. |
|  | [WheelbaseLength](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/a8eb2e80-3c10-304d-131c-27e99f5dc7b6.htm) | Property to specify the default Wheelbase length. |
|  | [WideningApplySide](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/313b4fe5-5eb9-32f2-2fb4-1550049a77bb.htm) | Enumeration property to specified the side of the curve to where apply widenings. The values represent 'Inside of the Curve', 'Outside of the Curve', or 'Both sides of the Curve'. |
|  | [WideningMethod](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/e36a6b15-fcb5-7469-e02f-7163b2f37de7.htm) | Enumeration property to specify the widening method. The values represent 'Through Design Standards' or 'Manual'. |

## See Also

#### Reference

[Autodesk.Civil.Settings Namespace](_index.md)
