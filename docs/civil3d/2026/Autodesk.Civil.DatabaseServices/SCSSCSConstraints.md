The SCSSCSConstraints class. This class defines contraints
for creating Spiral-Curve-Spiral-Spiral-Curve-Spiral
(AlignmentSCSSCS) compound Alignment entities.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccGeSCSSCSConstraints>]\
    Autodesk.Civil.DatabaseServicesSCSSCSConstraints\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public class SCSSCSConstraints : [T:Autodesk.Civil.CivilWrapper<AeccGeSCSSCSConstraints>]
```

#### VB

```
Public Class SCSSCSConstraints
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccGeSCSSCSConstraints>]
```

#### C++

```
public ref class SCSSCSConstraints : public [T:Autodesk.Civil.CivilWrapper<AeccGeSCSSCSConstraints>]
```

The SCSSCSConstraints type exposes the following members.

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [CreateByArc1Angle](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5be1bcc1-8a54-b28a-b7ac-0f2eef219f2a.htm) | Creates an SCSSCSConstraints object that constrains the SCSSCS group by the angle of the first arc. |
|  | [CreateByArc1Length](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f6bda148-5b6f-958a-7e1a-6bb3aaae1c68.htm) | Creates an SCSSCSConstraints object that constrains the SCSSCS group by the length of the first arc. |
|  | [CreateByArc1PassPt](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/39173183-189d-6eec-740d-2dd14910f5d7.htm) | Creates an SCSSCSConstraints object that constrains the SCSSCS group by the pass-through point of the first arc. |
|  | [CreateByArc2Angle](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3ad4e3fc-e136-e0fb-3f40-aa0cb4a8b9b6.htm) | Creates an SCSSCSConstraints object that constrains the SCSSCS group by the second arc angle. |
|  | [CreateByArc2Length](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/274471c6-1ad5-ddbb-0941-8e8da8964a43.htm) | Creates an SCSSCSConstraints object that constrains the SCSSCS group by the second arc length. |
|  | [CreateByArc2PassPt](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3d5f85de-b510-d42d-5c47-d8ef32bc73ad.htm) | Creates an SCSSCSConstraints object that constrains the SCSSCS group by the pass-through point for the second arc. |
|  | [CreateByEndPoint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/48376d00-9058-e111-3fbe-3b8d1074607a.htm) | Creates an SCSSCSConstraints object that constrains the SCSSCS group by the end point. |
|  | [CreateByStartPoint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/01a1138e-8a28-6c95-4d25-4ebec89c60e4.htm) | Creates an SCSSCSConstraints object that constrains the SCSSCS group by the start point. |

## Remarks

An object of this type is required by the
AlignmentEntityCollection::AddFreeSCSSCS method.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
