The Alignment spiral subentity class.
This class represents spiral object in AlignmentEntity objects.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      [Autodesk.Civil.DatabaseServicesAlignmentSubEntity](AlignmentSubEntity.md)\
        Autodesk.Civil.DatabaseServicesAlignmentSubEntitySpiral\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class AlignmentSubEntitySpiral : AlignmentSubEntity
```

#### VB

```
Public NotInheritable Class AlignmentSubEntitySpiral
	Inherits AlignmentSubEntity
```

#### C++

```
public ref class AlignmentSubEntitySpiral sealed : public AlignmentSubEntity
```

The AlignmentSubEntitySpiral type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [A](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5079d96c-4256-c5f5-688b-e0e8af09eadd.htm) | Gets the spiral A value. |
|  | [Compound](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ba51533e-3fad-1f31-634a-4a6bed90761f.htm) | Gets the alignment spiral entity Simple/Compound Flag. |
|  | [CurveGroupIndex](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/35114338-2abb-1913-8c1b-795685a1356d.htm) | Gets or sets the alignment sub-entity group index.  (Inherited from [AlignmentSubEntity](AlignmentSubEntity.md)) |
|  | [CurveGroupSubEntityIndex](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/31ee233b-107e-cda3-9a1c-606a71e23b3b.htm) | Gets or sets the alignment sub-entity group subentity index.  (Inherited from [AlignmentSubEntity](AlignmentSubEntity.md)) |
|  | [CurveType](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5aa82677-c5b5-4b8f-9e19-04c596b85555.htm) | Gets the alignment spiral entity Incurve/Outcurve type. |
|  | [Delta](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a080ade3-2c3f-e297-d34f-709255ba5693.htm) | Gets the curve delta angle. |
|  | [Direction](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/3810fecc-f074-bbdc-bb73-f8fbd8794dd3.htm) | Gets the AeccAlignmentSpiralDirectionType enum value that specifies the curve direction as either left or right. |
|  | [EndDirection](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ad527619-239c-802f-cc99-8f2f7aca1226.htm) | Gets the direction value at the end point. |
|  | [EndPoint](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/893cbc5e-1062-60be-c849-193216e65a7c.htm) | Gets the alignment sub-entity end point coordinate.  (Inherited from [AlignmentSubEntity](AlignmentSubEntity.md)) |
|  | [EndStation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/04fab881-5424-a0b1-3a45-6e44df374005.htm) | Gets the alignment sub-entity ending station.  (Inherited from [AlignmentSubEntity](AlignmentSubEntity.md)) |
|  | [K](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/fece0075-9ba4-7e72-dd4c-72812935c05b.htm) | Gets the spiral K value. |
|  | [Length](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/70e9726f-1b52-535d-9393-45fcbfbde3ca.htm) | Gets or sets the alignment sub-entity length.  (Inherited from [AlignmentSubEntity](AlignmentSubEntity.md)) |
|  | [LongTangent](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/3e5b4cb1-e58c-1a00-e3cf-aafcf41f1d07.htm) | Gets the spiral long tangent. |
|  | [MinimumTransitionLength](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5195d14d-192b-a0d4-902e-dca2c7765d10.htm) | Gets the minimum transition length according to the design speed check. |
|  | [P](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/8935dfb3-79ab-1aa2-e504-23df6b0fd0d3.htm) | Gets the spiral P value. |
|  | [RadialPoint](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/e122e310-940e-c506-3b7d-58a29341ea72.htm) | Gets the alignment spiral subentity radial Point2D coordinate. |
|  | [RadiusIn](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b5c4a850-f13e-af73-bd34-b4ecea142da8.htm) | Gets the incoming curve radius, in radians. |
|  | [RadiusOut](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a474deca-f3e6-4429-9464-8acb7b366980.htm) | Gets the outgoing curve radius, in radians. |
|  | [ShortTangent](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/d141fb4f-6be6-aa6f-c7a4-f433149a2d10.htm) | Gets the spiral short tangent. |
|  | [SPIAngle](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/4531549d-fb67-7350-5a4e-a62fcd4185ce.htm) | Gets the alignment spiral entity SPI angle. |
|  | [SPIPoint](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/afbd75a4-a56a-31b1-b529-f1b30c1a131c.htm) | Gets the alignment spiral entity SPI Point2D coordinate. |
|  | [SpiralDefinition](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/8aac4380-7e8b-044d-c0b4-9ff942d4e24d.htm) | Gets the alignment spiral entity spiral type. |
|  | [SPIStation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1fa0f7c7-d030-2702-6904-d1a0d351d412.htm) | Gets the alignment spiral entity SPI station. |
|  | [StartDirection](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/98332fef-1c2e-367f-e03e-e1c3ac1ff375.htm) | Gets the direction value at the start point. |
|  | [StartPoint](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/33553c2a-1742-a0e5-7ed4-03ab82c9ec8c.htm) | Gets the alignment sub-entity start point coordinate.  (Inherited from [AlignmentSubEntity](AlignmentSubEntity.md)) |
|  | [StartStation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/23294205-6c93-c846-8874-945821cb1241.htm) | Gets the alignment sub-entity starting station.  (Inherited from [AlignmentSubEntity](AlignmentSubEntity.md)) |
|  | [SubEntityType](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b994ec2c-6893-baeb-b45e-0bd2befcc0ee.htm) | (Overrides [AlignmentSubEntitySubEntityType](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/095ca92a-f0c1-211f-f858-3ecd19f51366.htm)) |
|  | [TotalX](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/3a66725c-8763-1147-8770-c70434b4ca22.htm) | Gets the spiral total X value. |
|  | [TotalY](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/817156e9-b165-cd87-e0f4-bec1a17d4a5d.htm) | Gets the spiral total Y value. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [DesignChecks](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/bcc25b83-4c20-c62f-3235-bcb2953b5b2c.htm) | Gets the collection of applicable design checks.  (Inherited from [AlignmentSubEntity](AlignmentSubEntity.md)) |
|  | [Equals](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a3f86753-a43f-cf99-9c41-37037de0446d.htm) | (Inherited from [AlignmentSubEntity](AlignmentSubEntity.md)) |
|  | [ValidateDesignCheck](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/9c86c2bc-0cfe-1121-d076-6ec7832847be.htm) | Validate a specific design check on this entity.  (Inherited from [AlignmentSubEntity](AlignmentSubEntity.md)) |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
