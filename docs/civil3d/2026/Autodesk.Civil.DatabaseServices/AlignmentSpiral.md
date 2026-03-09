The AlignmentSpiral Class.
AlignmentSpiral derives from the abstract AlignmentCurve class, and
represents an AlignmentEntity made up of a single spiral subentity.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      [Autodesk.Civil.DatabaseServicesAlignmentEntity](AlignmentEntity.md)\
        [Autodesk.Civil.DatabaseServicesAlignmentCurve](AlignmentCurve.md)\
          Autodesk.Civil.DatabaseServicesAlignmentSpiral\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public class AlignmentSpiral : AlignmentCurve
```

#### VB

```
Public Class AlignmentSpiral
	Inherits AlignmentCurve
```

#### C++

```
public ref class AlignmentSpiral : public AlignmentCurve
```

The AlignmentSpiral type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [A](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c6f57467-7414-607f-2d4d-1f8bf0c771ae.htm) | Gets the spiral A value. |
|  | [Compound](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4a10ed65-3556-1f56-2eb2-aca4d6ef3f32.htm) | Gets the AlignmentSpiral entity Simple/Compound Flag. |
|  | [Constraint1](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b7a3d721-b58d-7fdf-aed1-a594a9e79fc4.htm) | Gets the AlignmentEntity constraint type, either Fixed, Float or Free.  (Inherited from [AlignmentEntity](AlignmentEntity.md)) |
|  | [Constraint2](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c492c3bb-dfcd-6ef7-3aa5-49a35823f9d2.htm) | Gets the AlignmentSpiral entity constraint type. |
|  | [CurveGroupIndex](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/312d7a71-a4cd-8ae3-ef40-3761035ccb71.htm) | Gets the AlignmentSpiral entity curve group index string. |
|  | [CurveGroupSubEntityIndex](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/288a999e-73ef-29f5-0d31-d87624b43f8f.htm) | Gets the AlignmentSpiral entity curve group subentity index string. |
|  | [CurveType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0a11c246-24b5-2e76-280c-df705db85987.htm) | Gets the AlignmentSpiral entity Incurve/Outcurve type. |
|  | [Delta](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3bfc6baf-e3ee-d2d0-7589-ce38f0cbd1bc.htm) | Gets the AlignmentSpiral entity curve delta angle. |
|  | [Direction](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0bd08f58-21c7-91d0-c2f0-4eae7ba3620b.htm) | Gets the AeccAlignmentSpiralDirectionType enum value that specifies the curve direction as either left or right. |
|  | [EndDirection](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e26a1fdf-7f9e-11b0-a582-fd25576a7848.htm) | Gets the direction value at the end point. |
|  | [EndPoint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c3785214-1e49-8b19-bd3a-19f3ebb9e594.htm) | Gets the end point of the AlignmentCurve.  (Inherited from [AlignmentCurve](AlignmentCurve.md)) |
|  | [EndStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a95b861f-5731-c0ae-3e3c-d532d81433b3.htm) | Gets the end station of the AlignmentCurve.  (Inherited from [AlignmentCurve](AlignmentCurve.md)) |
|  | [EntityAfter](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a4be16b3-2dde-5475-96c7-5bdadfc35aa3.htm) | Gets the ID of the AlignmentEntity after this one.  (Inherited from [AlignmentEntity](AlignmentEntity.md)) |
|  | [EntityBefore](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8337b03e-ba45-f5c7-1e10-97227ecbe985.htm) | Gets the ID of the AlignmentEntity before this one.  (Inherited from [AlignmentEntity](AlignmentEntity.md)) |
|  | [EntityId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7d3c1d56-26b8-4b5c-0ad2-ab2fed1bcb58.htm) | Gets the AlignmentEntity id, which is the unique representation of this alignment entity.  (Inherited from [AlignmentEntity](AlignmentEntity.md)) |
|  | [EntityType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bce8b4a2-52ac-865f-4518-d15a8fcd0ece.htm) | Gets the AlignmentEntity type.  (Inherited from [AlignmentEntity](AlignmentEntity.md)) |
|  | [HighestDesignSpeed](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/07921958-f3ee-ee87-4690-8fa4522a6061.htm) | Gets the highest design speed of the AlignmentCurve.  (Inherited from [AlignmentCurve](AlignmentCurve.md)) |
|  | [Item](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/777c26ab-b360-dbfb-c7d0-e5a47ac7e768.htm) | (Overrides [AlignmentEntityItemInt32](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/808f09f5-fb23-5fda-ffaa-b47e623dd269.htm)) |
|  | [K](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f5a08efa-2226-6780-5325-d037680525a9.htm) | Gets the spiral K value. |
|  | [Length](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d8c47aff-9263-09de-02ef-63658bfe21ab.htm) | Gets or sets the spiral length.  (Overrides [AlignmentCurveLength](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7acf8102-9975-5a8c-8b0b-f5ce4daf765a.htm)) |
|  | [LongTangent](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8ee18098-27ef-90f1-7ffa-e4ed542bb30c.htm) | Gets the spiral long tangent. |
|  | [MinimumTransitionLength](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a80e8a1d-9496-2023-ec4e-2fc038bdc8dd.htm) | Gets the minimum transition length according to the design speed check. |
|  | [P](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e1faa893-312c-c1d6-d1ca-e0b081de31ac.htm) | Gets the spiral P value. |
|  | [RadialPoint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d74bf4e7-49bc-6d5c-03e3-51d2d135d1de.htm) | Gets the AlignmentSpiral subentity radial Point2D coordinate. |
|  | [RadiusIn](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c7468cde-f699-44a8-46b2-5458524299de.htm) | Gets the incoming curve radius. |
|  | [RadiusOut](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bde7fd28-89e2-c55b-b653-89ae3bea8744.htm) | Gets the outgoing curve radius. |
|  | [ShortTangent](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d1a185e5-2165-e1f6-434d-c5aa168a97c0.htm) | Gets the spiral short tangent. |
|  | [SPIAngle](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9def3c34-198a-5fb3-5b1a-d6244ea003fd.htm) | Gets the AlignmentSpiral entity SPI angle. |
|  | [SPIPoint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/86d34743-de1c-118e-6484-c5d9d6fbf211.htm) | Gets the AlignmentSpiral entity SPI Point2D coordinate. |
|  | [SpiralDefinition](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e10e1d7d-f16d-5562-54be-f9542cccca41.htm) | Gets the AlignmentSpiral entity spiral type. |
|  | [SPIStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/85c77215-361c-537f-5185-f297229202c2.htm) | Gets the AlignmentSpiral entity SPI station. |
|  | [StartDirection](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1bfc59f3-36db-61ff-d12a-2b4c8345ce83.htm) | Gets the direction value at the start point. |
|  | [StartPoint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/20774cd4-6beb-54e8-fc1e-c013529cfe6d.htm) | Gets the start point of the AlignmentCurve.  (Inherited from [AlignmentCurve](AlignmentCurve.md)) |
|  | [StartStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/18085e34-130c-c0fa-c5c1-22b07f0d4a9d.htm) | Gets the start station of the AlignmentCurve.  (Inherited from [AlignmentCurve](AlignmentCurve.md)) |
|  | [SubEntityCount](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/46246d2e-4e26-26e9-7774-fd2d8ca2d4e0.htm) | Gets the number of subentities that make up the AlignmentEntity.  (Inherited from [AlignmentEntity](AlignmentEntity.md)) |
|  | [TotalX](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9f52cb11-fea3-57b8-e80c-972d0f8c1017.htm) | Gets the spiral total X value. |
|  | [TotalY](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c437e98a-368b-7de4-dec2-ec010c5ec328.htm) | Gets the spiral total Y value. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [DesignChecks](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f41e78a4-8238-9a48-9514-72b1c9c2681f.htm) | Gets the collection of applicable design checks.  (Inherited from [AlignmentEntity](AlignmentEntity.md)) |
|  | [Equals](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/dc182b21-47fd-4733-584e-155c662c2220.htm) | (Inherited from [AlignmentEntity](AlignmentEntity.md)) |
|  | [ValidateDesignCheck](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/820d06ca-68ab-2b13-c0fe-a7875a7b2b02.htm) | Validate a specific design check on this entity.  (Inherited from [AlignmentEntity](AlignmentEntity.md)) |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
