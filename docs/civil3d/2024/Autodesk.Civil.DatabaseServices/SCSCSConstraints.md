The SCSCSConstraints class. This class defines contraints for creating
Spiral-Curve-Spiral-Curve-Spiral (AlignmentSCSCS) compound Alignment entities.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccGeSCSCSConstraints>]\
    Autodesk.Civil.DatabaseServicesSCSCSConstraints\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public class SCSCSConstraints : [T:Autodesk.Civil.CivilWrapper<AeccGeSCSCSConstraints>]
```

#### VB

```
Public Class SCSCSConstraints
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccGeSCSCSConstraints>]
```

#### C++

```
public ref class SCSCSConstraints : public [T:Autodesk.Civil.CivilWrapper<AeccGeSCSCSConstraints>]
```

The SCSCSConstraints type exposes the following members.

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [CreateByArc1Angle](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f158ec69-b52e-57b0-b7d9-cf6a676ba3a4.htm) | Creates an SCSCSConstraints object that constrains the SCSCS group by the angle of the first arc. |
|  | [CreateByArc1Length](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/a7a0fffc-efee-9104-70f4-15a30dd28452.htm) | Creates an SCSCSConstraints object that constrains the SCSCS group by the length of the first arc. |
|  | [CreateByArc1PassPt](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/a6d44cf5-3e36-6640-f469-a6217b883147.htm) | Creates an SCSCSConstraints object that constrains the SCSCS group by a pass-through point for the first arc. |
|  | [CreateByArc2Angle](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f79a9be3-8661-d7b6-f36b-0678b974a57c.htm) | Creates an SCSCSConstraints object that constrains the SCSCS group by an end point. |
|  | [CreateByArc2Length](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/93cb8709-bf7d-7bd4-300f-da171c6d6a0a.htm) | Creates an SCSCSConstraints object that constrains the SCSCS group by the second arc length. |
|  | [CreateByArc2PassPt](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ca3f3fab-b3e2-d031-80a1-3f0d5731691d.htm) | Creates an SCSCSConstraints object that constrains the SCSCS group by the second arc pass through point. |
|  | [CreateByEndPoint](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/9a4d0c15-6aa8-aa99-4e5c-4a8b2f6a6308.htm) | Creates an SCSCSConstraints object that constrains the SCSCS group by an end point. |
|  | [CreateByStartPoint](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/31551144-f455-775c-b4a4-3efc57b1e294.htm) | Creates an SCSCSConstraints object that constrains the SCSCS group by the start point. |
|  | [CreateByTan1Length](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f816ca6f-6006-864c-e869-cf99bb6bc3e4.htm) | Creates an SCSCSConstraints object that constrains the SCSCS group by the first tangent length. |
|  | [CreateByTan2Length](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/52e58ade-44ee-cc95-76ce-7dd845c79e80.htm) | Creates an SCSCSConstraints object that constrains the SCSCS group by the length of the second tangent. |

## Remarks

An object of this type is required by the AlignmentEntityCollection::AddFreeSCSCS()
method.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
