The AlignmentArc class.
AlignmentArc derives from the abstract AlignmentCurve class,
and represents an AlignmentEntity made up of a single
AlignmentSubEntityArc object.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      [Autodesk.Civil.DatabaseServicesAlignmentEntity](AlignmentEntity.md)\
        [Autodesk.Civil.DatabaseServicesAlignmentCurve](AlignmentCurve.md)\
          Autodesk.Civil.DatabaseServicesAlignmentArc\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public class AlignmentArc : AlignmentCurve
```

#### VB

```
Public Class AlignmentArc
	Inherits AlignmentCurve
```

#### C++

```
public ref class AlignmentArc : public AlignmentCurve
```

The AlignmentArc type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [CenterPoint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f8424342-a5b9-ede6-f151-3f93b145b45e.htm) | Gets or sets the AlignmentArc's center point. |
|  | [ChordDirection](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/404d545a-22c4-c835-654d-2e487a749aaf.htm) | Gets the AlignmentArc's chord direction. |
|  | [ChordLength](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/49ec3257-90a6-d1d6-3164-cf1d77c2ca3e.htm) | Gets or sets the AlignmentArc's chord length. |
|  | [Clockwise](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/81eaec78-df99-c64a-9a4b-feb7d9bade81.htm) | Gets a bool value that specifies whether the curve entity is a reverse curve. |
|  | [Constraint1](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b7a3d721-b58d-7fdf-aed1-a594a9e79fc4.htm) | Gets the AlignmentEntity constraint type, either Fixed, Float or Free.  (Inherited from [AlignmentEntity](AlignmentEntity.md)) |
|  | [Constraint2](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b337c11b-9f7f-6384-8ef8-b7178aaa1811.htm) | Gets the AlignmentArc entity constraint type. |
|  | [CurveGroupIndex](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2122034d-528a-132e-6b85-f499b55738a7.htm) | Gets or sets the AlignmentArc's group index. |
|  | [CurveGroupSubEntityIndex](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f012f2fb-f298-7d32-fc11-e953b692fb8c.htm) | Gets or sets the AlignmentArc's group subentity index. |
|  | [DeflectedAngle](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/07cebdf8-b683-7801-04b2-7fac94063eec.htm) | Gets or sets the AlignmentArc's deflected angle. |
|  | [Delta](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a8892488-1c44-4825-50dd-2516b08be2de.htm) | Gets or sets the AlignmentArc's delta. |
|  | [DirectionAtPoint1](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8403bbbe-2404-7f26-9d10-60d6b54c2d22.htm) | Gets or sets the AlignmentArc's direction at point1. |
|  | [DirectionAtPoint2](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9ccf9f7b-c092-3a15-0a50-08230d59566b.htm) | Gets the AlignmentArc's direction at point2. |
|  | [EndDirection](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8a9343a7-bbcd-466e-5003-8a9cf2457de5.htm) | Gets the AlignmentArc's end direction. |
|  | [EndPoint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c3785214-1e49-8b19-bd3a-19f3ebb9e594.htm) | Gets the end point of the AlignmentCurve.  (Inherited from [AlignmentCurve](AlignmentCurve.md)) |
|  | [EndStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a95b861f-5731-c0ae-3e3c-d532d81433b3.htm) | Gets the end station of the AlignmentCurve.  (Inherited from [AlignmentCurve](AlignmentCurve.md)) |
|  | [EntityAfter](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a4be16b3-2dde-5475-96c7-5bdadfc35aa3.htm) | Gets the ID of the AlignmentEntity after this one.  (Inherited from [AlignmentEntity](AlignmentEntity.md)) |
|  | [EntityBefore](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8337b03e-ba45-f5c7-1e10-97227ecbe985.htm) | Gets the ID of the AlignmentEntity before this one.  (Inherited from [AlignmentEntity](AlignmentEntity.md)) |
|  | [EntityId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7d3c1d56-26b8-4b5c-0ad2-ab2fed1bcb58.htm) | Gets the AlignmentEntity id, which is the unique representation of this alignment entity.  (Inherited from [AlignmentEntity](AlignmentEntity.md)) |
|  | [EntityType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bce8b4a2-52ac-865f-4518-d15a8fcd0ece.htm) | Gets the AlignmentEntity type.  (Inherited from [AlignmentEntity](AlignmentEntity.md)) |
|  | [ExternalSecant](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/be527af6-e1fe-9d57-702c-65b5b4b0e393.htm) | Gets or sets the AlignmentArc's external secant. |
|  | [ExternalTangent](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cd46aa63-b02b-8d62-22f5-9cc3389bc178.htm) | Gets or sets the AlignmentArc's external tangent. |
|  | [GreaterThan180](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ed12672b-6f10-277e-dd45-a1bfb40938e6.htm) | Gets or sets a bool value indicating whether the Arc solution angle is > 180 Degrees. |
|  | [HighestDesignSpeed](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/07921958-f3ee-ee87-4690-8fa4522a6061.htm) | Gets the highest design speed of the AlignmentCurve.  (Inherited from [AlignmentCurve](AlignmentCurve.md)) |
|  | [Item](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/113d35cd-47df-b6f4-ca13-e916cd4c1fbc.htm) | (Overrides [AlignmentEntityItemInt32](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/808f09f5-fb23-5fda-ffaa-b47e623dd269.htm)) |
|  | [Length](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/43ffc148-3509-0a1d-f9ec-48eef5f20e4c.htm) | Gets or sets the AlignmentArc's length.  (Overrides [AlignmentCurveLength](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7acf8102-9975-5a8c-8b0b-f5ce4daf765a.htm)) |
|  | [MidOrdinate](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0e2c4611-1da6-a619-6c0d-490692af20de.htm) | Gets or sets the AlignmentArc's mid ordinate. |
|  | [MinimumRadius](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/21af7aeb-dcfe-6c9c-1ba2-e63aecdd96a1.htm) | Gets the minimum radius according to the design speed check. |
|  | [PassThroughPoint1](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cc9a88b2-93e6-eb94-89d5-3b4609bacef9.htm) | Gets or sets the AlignmentArc's first pass-through point. |
|  | [PassThroughPoint2](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a7189ff7-25cf-5697-72e8-2295f26215f3.htm) | Gets or sets the AlignmentArc's second pass-through point. |
|  | [PassThroughPoint3](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/571ee40f-9be6-7c6f-39d2-e5e34df5dde8.htm) | Gets or sets the AlignmentArc's third pass-through point. |
|  | [PIStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cf99e487-4d6f-ed10-cb8b-f991a015d69a.htm) | Gets the AlignmentArc's PI station. |
|  | [Radius](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7147093f-8a11-3eb6-3326-7e8a7fdc6ae5.htm) | Gets or sets the AlignmentArc's radius. |
|  | [ReverseCurve](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e02aee03-df3d-64e4-d866-35c05dea1a2a.htm) | Gets a bool value that specifies whether the curve entity is a reverse curve. |
|  | [StartDirection](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/eea7d158-ad2b-cb28-4d78-10576509178f.htm) | Gets the AlignmentArc's start direction. |
|  | [StartPoint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/20774cd4-6beb-54e8-fc1e-c013529cfe6d.htm) | Gets the start point of the AlignmentCurve.  (Inherited from [AlignmentCurve](AlignmentCurve.md)) |
|  | [StartStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/18085e34-130c-c0fa-c5c1-22b07f0d4a9d.htm) | Gets the start station of the AlignmentCurve.  (Inherited from [AlignmentCurve](AlignmentCurve.md)) |
|  | [SubEntityCount](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/46246d2e-4e26-26e9-7774-fd2d8ca2d4e0.htm) | Gets the number of subentities that make up the AlignmentEntity.  (Inherited from [AlignmentEntity](AlignmentEntity.md)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [DesignChecks](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f41e78a4-8238-9a48-9514-72b1c9c2681f.htm) | Gets the collection of applicable design checks.  (Inherited from [AlignmentEntity](AlignmentEntity.md)) |
|  | [Equals](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/dc182b21-47fd-4733-584e-155c662c2220.htm) | (Inherited from [AlignmentEntity](AlignmentEntity.md)) |
|  | [ValidateDesignCheck](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/820d06ca-68ab-2b13-c0fe-a7875a7b2b02.htm) | Validate a specific design check on this entity.  (Inherited from [AlignmentEntity](AlignmentEntity.md)) |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
