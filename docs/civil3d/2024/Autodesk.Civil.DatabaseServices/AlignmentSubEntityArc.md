The Alignment arc subentity class.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      [Autodesk.Civil.DatabaseServicesAlignmentSubEntity](AlignmentSubEntity.md)\
        Autodesk.Civil.DatabaseServicesAlignmentSubEntityArc\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class AlignmentSubEntityArc : AlignmentSubEntity
```

#### VB

```
Public NotInheritable Class AlignmentSubEntityArc
	Inherits AlignmentSubEntity
```

#### C++

```
public ref class AlignmentSubEntityArc sealed : public AlignmentSubEntity
```

The AlignmentSubEntityArc type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [CenterPoint](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/249f3cbe-0ef5-7f7e-d218-3f5fbf6e8b03.htm) | Gets or sets the arc's center point. |
|  | [ChordDirection](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ca4833aa-b49b-c042-a7cf-916762f0a20f.htm) | Gets the arc's chord direction. |
|  | [ChordLength](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f23f2b9b-bbe8-9235-b4f9-2903b79653a7.htm) | Gets or sets the arc's chord length. |
|  | [Clockwise](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/e2f0b6db-2757-221e-7c08-10c125f177b6.htm) | Gets a bool value that specifies whether the curve entity is clockwise. |
|  | [CurveGroupIndex](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/35114338-2abb-1913-8c1b-795685a1356d.htm) | Gets or sets the alignment sub-entity group index.  (Inherited from [AlignmentSubEntity](AlignmentSubEntity.md)) |
|  | [CurveGroupSubEntityIndex](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/31ee233b-107e-cda3-9a1c-606a71e23b3b.htm) | Gets or sets the alignment sub-entity group subentity index.  (Inherited from [AlignmentSubEntity](AlignmentSubEntity.md)) |
|  | [DeflectedAngle](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/649c1464-645f-d3dd-0c85-3afc0229362d.htm) | Gets or sets the arc's deflected angle. |
|  | [Delta](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/4ceb06fb-cfd5-d4af-c124-8f034cfc8b9a.htm) | Gets or sets the arc's delta. |
|  | [DirectionAtPoint1](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/10e5ad81-2a3e-8326-5421-0e03d401cda0.htm) | Gets or sets the arc's direction at point1. |
|  | [DirectionAtPoint2](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/bb114afc-3cdf-03af-2b4c-31cba76a706a.htm) | Gets the arc's direction at point2. |
|  | [EndDirection](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/b7f8d3d3-db8f-4d5c-4aba-baab2ec65ebc.htm) | Gets the arc's end direction. |
|  | [EndPoint](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/893cbc5e-1062-60be-c849-193216e65a7c.htm) | Gets the alignment sub-entity end point coordinate.  (Inherited from [AlignmentSubEntity](AlignmentSubEntity.md)) |
|  | [EndStation](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/04fab881-5424-a0b1-3a45-6e44df374005.htm) | Gets the alignment sub-entity ending station.  (Inherited from [AlignmentSubEntity](AlignmentSubEntity.md)) |
|  | [ExternalSecant](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/d50b805d-461e-c7a7-ed2f-0071bd41619f.htm) | Gets or sets the arc's external secant. |
|  | [ExternalTangent](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/b6f0ce2c-2bd9-9d9b-a9e8-6682a909070e.htm) | Gets or sets the arc's external tangent. |
|  | [GreaterThan180](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/42034a80-a92f-04f6-c92a-a9d2048eb5c0.htm) | Gets or sets a bool value that indicates whether the arc solution angle is greather than 180 Degrees. |
|  | [Length](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/70e9726f-1b52-535d-9393-45fcbfbde3ca.htm) | Gets or sets the alignment sub-entity length.  (Inherited from [AlignmentSubEntity](AlignmentSubEntity.md)) |
|  | [MidOrdinate](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/6f06eca3-7072-d087-0785-db6c8a48228e.htm) | Gets or sets the arc's mid ordinate. |
|  | [MinimumRadius](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/7201abd1-e925-9319-3362-b99225b691c4.htm) | Gets the minimum radius according to the design speed check. |
|  | [PassThroughPoint1](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f2c48710-68a3-a654-41b9-d59faca0fa0f.htm) | Gets or sets the arc's first pass-through point. |
|  | [PassThroughPoint2](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/60a16261-bfdb-e4ec-9c1d-1074d02c9852.htm) | Gets or sets the arc's second pass-through point. |
|  | [PassThroughPoint3](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f4119ef6-2a1c-dc3b-e0c0-1bdda66d1bad.htm) | Gets or sets the arc's third pass-through point. |
|  | [PIPoint](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/b79b9749-86f8-e926-761d-05a54a356cd7.htm) | Gets the arc's PI point. |
|  | [PIStation](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/0e8a206d-6518-046c-daa8-94f0a10ed779.htm) | Gets the arc's PI station. |
|  | [Radius](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/60eb1351-cd44-3d0d-5c30-ad21420a0a8c.htm) | Gets or sets the arc's radius. |
|  | [ReverseCurve](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/5fe20b61-af1f-a178-6335-832c16c19058.htm) | Gets a bool value that specifies whether the curve entity is a reverse curve. |
|  | [StartDirection](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/0de45fa9-90fc-5ef5-9315-d900a8680dfd.htm) | Gets the arc's start direction. |
|  | [StartPoint](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/33553c2a-1742-a0e5-7ed4-03ab82c9ec8c.htm) | Gets the alignment sub-entity start point coordinate.  (Inherited from [AlignmentSubEntity](AlignmentSubEntity.md)) |
|  | [StartStation](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/23294205-6c93-c846-8874-945821cb1241.htm) | Gets the alignment sub-entity starting station.  (Inherited from [AlignmentSubEntity](AlignmentSubEntity.md)) |
|  | [SubEntityType](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/743e80b8-3af5-f429-82a2-cab641066d25.htm) | (Overrides [AlignmentSubEntitySubEntityType](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/095ca92a-f0c1-211f-f858-3ecd19f51366.htm)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [DesignChecks](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/bcc25b83-4c20-c62f-3235-bcb2953b5b2c.htm) | Gets the collection of applicable design checks.  (Inherited from [AlignmentSubEntity](AlignmentSubEntity.md)) |
|  | [Equals](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/a3f86753-a43f-cf99-9c41-37037de0446d.htm) | (Inherited from [AlignmentSubEntity](AlignmentSubEntity.md)) |
|  | [ValidateDesignCheck](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/9c86c2bc-0cfe-1121-d076-6ec7832847be.htm) | Validate a specific design check on this entity.  (Inherited from [AlignmentSubEntity](AlignmentSubEntity.md)) |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
