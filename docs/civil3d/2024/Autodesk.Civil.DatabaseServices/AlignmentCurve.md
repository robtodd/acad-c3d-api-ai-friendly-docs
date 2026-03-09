The AlignmentCurve class. This is an abstract base class for other Alignment Entity classes,
such as AlignmentArc, AlignmentSCS, and AlignmentLine.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      [Autodesk.Civil.DatabaseServicesAlignmentEntity](AlignmentEntity.md)\
        Autodesk.Civil.DatabaseServicesAlignmentCurve\
          [More](#fullInheritance)\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public abstract class AlignmentCurve : AlignmentEntity
```

#### VB

```
Public MustInherit Class AlignmentCurve
	Inherits AlignmentEntity
```

#### C++

```
public ref class AlignmentCurve abstract : public AlignmentEntity
```

The AlignmentCurve type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Constraint1](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/b7a3d721-b58d-7fdf-aed1-a594a9e79fc4.htm) | Gets the AlignmentEntity constraint type, either Fixed, Float or Free.  (Inherited from [AlignmentEntity](AlignmentEntity.md)) |
|  | [EndPoint](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/c3785214-1e49-8b19-bd3a-19f3ebb9e594.htm) | Gets the end point of the AlignmentCurve. |
|  | [EndStation](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/a95b861f-5731-c0ae-3e3c-d532d81433b3.htm) | Gets the end station of the AlignmentCurve. |
|  | [EntityAfter](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/a4be16b3-2dde-5475-96c7-5bdadfc35aa3.htm) | Gets the ID of the AlignmentEntity after this one.  (Inherited from [AlignmentEntity](AlignmentEntity.md)) |
|  | [EntityBefore](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/8337b03e-ba45-f5c7-1e10-97227ecbe985.htm) | Gets the ID of the AlignmentEntity before this one.  (Inherited from [AlignmentEntity](AlignmentEntity.md)) |
|  | [EntityId](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/7d3c1d56-26b8-4b5c-0ad2-ab2fed1bcb58.htm) | Gets the AlignmentEntity id, which is the unique representation of this alignment entity.  (Inherited from [AlignmentEntity](AlignmentEntity.md)) |
|  | [EntityType](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/bce8b4a2-52ac-865f-4518-d15a8fcd0ece.htm) | Gets the AlignmentEntity type.  (Inherited from [AlignmentEntity](AlignmentEntity.md)) |
|  | [HighestDesignSpeed](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/07921958-f3ee-ee87-4690-8fa4522a6061.htm) | Gets the highest design speed of the AlignmentCurve. |
|  | [Item](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/808f09f5-fb23-5fda-ffaa-b47e623dd269.htm) | (Inherited from [AlignmentEntity](AlignmentEntity.md)) |
|  | [Length](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/7acf8102-9975-5a8c-8b0b-f5ce4daf765a.htm) | Gets the length of the AlignmentCurve. |
|  | [StartPoint](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/20774cd4-6beb-54e8-fc1e-c013529cfe6d.htm) | Gets the start point of the AlignmentCurve. |
|  | [StartStation](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/18085e34-130c-c0fa-c5c1-22b07f0d4a9d.htm) | Gets the start station of the AlignmentCurve. |
|  | [SubEntityCount](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/46246d2e-4e26-26e9-7774-fd2d8ca2d4e0.htm) | Gets the number of subentities that make up the AlignmentEntity.  (Inherited from [AlignmentEntity](AlignmentEntity.md)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [DesignChecks](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f41e78a4-8238-9a48-9514-72b1c9c2681f.htm) | Gets the collection of applicable design checks.  (Inherited from [AlignmentEntity](AlignmentEntity.md)) |
|  | [Equals](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/dc182b21-47fd-4733-584e-155c662c2220.htm) | (Inherited from [AlignmentEntity](AlignmentEntity.md)) |
|  | [ValidateDesignCheck](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/820d06ca-68ab-2b13-c0fe-a7875a7b2b02.htm) | Validate a specific design check on this entity.  (Inherited from [AlignmentEntity](AlignmentEntity.md)) |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      [Autodesk.Civil.DatabaseServicesAlignmentEntity](AlignmentEntity.md)\
        Autodesk.Civil.DatabaseServicesAlignmentCurve\
          [Autodesk.Civil.DatabaseServicesAlignmentArc](AlignmentArc.md)\
          [Autodesk.Civil.DatabaseServicesAlignmentCCRC](AlignmentCCRC.md)\
          [Autodesk.Civil.DatabaseServicesAlignmentCRC](AlignmentCRC.md)\
          [Autodesk.Civil.DatabaseServicesAlignmentCTC](AlignmentCTC.md)\
          [Autodesk.Civil.DatabaseServicesAlignmentLine](AlignmentLine.md)\
          [Autodesk.Civil.DatabaseServicesAlignmentMultipleSegments](AlignmentMultipleSegments.md)\
          [Autodesk.Civil.DatabaseServicesAlignmentSCS](AlignmentSCS.md)\
          [Autodesk.Civil.DatabaseServicesAlignmentSCSCS](AlignmentSCSCS.md)\
          [Autodesk.Civil.DatabaseServicesAlignmentSCSSCS](AlignmentSCSSCS.md)\
          [Autodesk.Civil.DatabaseServicesAlignmentSpiral](AlignmentSpiral.md)\
          [Autodesk.Civil.DatabaseServicesAlignmentSSCSS](AlignmentSSCSS.md)\
          [Autodesk.Civil.DatabaseServicesAlignmentSTS](AlignmentSTS.md)\
