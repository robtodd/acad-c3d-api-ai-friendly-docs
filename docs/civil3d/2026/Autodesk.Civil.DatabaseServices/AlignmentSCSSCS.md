The Alignment SpiralCurveSpiralSpiralCurveSpiral class.
This class represents an AlignmentEntity made up of the following subentities:
an in spiral, then an arc, spiral, spiral, arc, and an out spiral.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      [Autodesk.Civil.DatabaseServicesAlignmentEntity](AlignmentEntity.md)\
        [Autodesk.Civil.DatabaseServicesAlignmentCurve](AlignmentCurve.md)\
          Autodesk.Civil.DatabaseServicesAlignmentSCSSCS\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public class AlignmentSCSSCS : AlignmentCurve
```

#### VB

```
Public Class AlignmentSCSSCS
	Inherits AlignmentCurve
```

#### C++

```
public ref class AlignmentSCSSCS : public AlignmentCurve
```

The AlignmentSCSSCS type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Arc1](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b6494740-7a7f-8881-2bb7-7d57119c348a.htm) | Gets the first arc of the SCSSCS group. |
|  | [Arc2](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fedf59d1-d8db-eff7-70b9-7008e4e3e878.htm) | Gets the second arc of the SCSSCS group. |
|  | [Constraint1](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b7a3d721-b58d-7fdf-aed1-a594a9e79fc4.htm) | Gets the AlignmentEntity constraint type, either Fixed, Float or Free.  (Inherited from [AlignmentEntity](AlignmentEntity.md)) |
|  | [Constraint2](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2fee26de-f3a0-067d-cb2c-045e38ddabbb.htm) | Gets the AlignmentSCSSCS entity constraint type. |
|  | [EndPoint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c3785214-1e49-8b19-bd3a-19f3ebb9e594.htm) | Gets the end point of the AlignmentCurve.  (Inherited from [AlignmentCurve](AlignmentCurve.md)) |
|  | [EndStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a95b861f-5731-c0ae-3e3c-d532d81433b3.htm) | Gets the end station of the AlignmentCurve.  (Inherited from [AlignmentCurve](AlignmentCurve.md)) |
|  | [EntityAfter](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a4be16b3-2dde-5475-96c7-5bdadfc35aa3.htm) | Gets the ID of the AlignmentEntity after this one.  (Inherited from [AlignmentEntity](AlignmentEntity.md)) |
|  | [EntityBefore](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8337b03e-ba45-f5c7-1e10-97227ecbe985.htm) | Gets the ID of the AlignmentEntity before this one.  (Inherited from [AlignmentEntity](AlignmentEntity.md)) |
|  | [EntityId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7d3c1d56-26b8-4b5c-0ad2-ab2fed1bcb58.htm) | Gets the AlignmentEntity id, which is the unique representation of this alignment entity.  (Inherited from [AlignmentEntity](AlignmentEntity.md)) |
|  | [EntityType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bce8b4a2-52ac-865f-4518-d15a8fcd0ece.htm) | Gets the AlignmentEntity type.  (Inherited from [AlignmentEntity](AlignmentEntity.md)) |
|  | [HighestDesignSpeed](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/07921958-f3ee-ee87-4690-8fa4522a6061.htm) | Gets the highest design speed of the AlignmentCurve.  (Inherited from [AlignmentCurve](AlignmentCurve.md)) |
|  | [Item](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/808f09f5-fb23-5fda-ffaa-b47e623dd269.htm) | (Inherited from [AlignmentEntity](AlignmentEntity.md)) |
|  | [Length](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7acf8102-9975-5a8c-8b0b-f5ce4daf765a.htm) | Gets the length of the AlignmentCurve.  (Inherited from [AlignmentCurve](AlignmentCurve.md)) |
|  | [Spiral1](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0662452a-23ba-3973-b1dd-51a1d87039a8.htm) | Gets the first spiral of the SCSSCS group. |
|  | [Spiral2](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/62163276-bd49-d47e-6d97-3450972e2e14.htm) | Gets the second spiral of the SCSSCS group. |
|  | [Spiral3](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8554d322-d9bd-bff9-f584-01ef3396b185.htm) | Gets the third spiral of the SCSSCS group. |
|  | [Spiral4](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5e02644f-9430-3def-12ad-bf1018145e77.htm) | Gets the fourth spiral of the SCSSCS group. |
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
