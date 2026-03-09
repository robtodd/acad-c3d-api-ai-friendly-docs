The Alignment class. Alignment objects can represent centerlines, lanes, shoulders, right-of-ways,
or construction baselines.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            Entity\
              Curve\
                Entity\
                  [Autodesk.Civil.DatabaseServicesEntity](Entity.md)\
                    [Autodesk.Civil.DatabaseServicesFeature](Feature.md)\
                      Autodesk.Civil.DatabaseServicesAlignment\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class Alignment : Feature
```

#### VB

```
Public NotInheritable Class Alignment
	Inherits Feature
```

#### C++

```
public ref class Alignment sealed : public Feature
```

The Alignment type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [AlignmentType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/19218b6f-ef81-9cf4-04f9-07b373a8905e.htm) | Gets the alignment type. |
|  | [Application](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6c8eb140-7eee-7c6f-e283-52289fa12db1.htm) | Gets the Application. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [CANTCriticalStaitons](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2741ca6f-2f92-84d3-3469-d376a572e9a3.htm) | Gets a collection of the CANTCriticalStationCollection objects in the Alignment. |
|  | [CANTCurves](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/10b5c00c-58d9-7f24-8aa2-06432250bdf0.htm) | Gets a collection of the SuperElevationCurve objects in the Alignment. If the CANT data is out of sync from alignment geometry, it will try to recalculate it. In this case, the alignment will be upgraded to write mode, the document will be locked, and modified notification could be sent out. |
|  | [ConnectedAlignmentInfo](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/23f15dd2-6dbd-2868-ac7b-d95a68d1b65e.htm) | Gets an ConnectedAlignmentInfo object containing properties specific to Connected Alignment. |
|  | [CreationMode](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6f006362-122f-3170-7c0d-14911785a0dd.htm) | Gets the Alignment creation mode. |
|  | [CriteriaFileName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ab3f3ef4-cdbd-16f3-524e-0cf13eda09ee.htm) | Gets or sets the criteria file name for the current alignment. |
|  | [Description](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/751d9a84-e54f-fe00-8ed3-fcd5e0a052f1.htm) | Gets or sets the Entity object's description.  (Inherited from [Entity](Entity.md)) |
|  | [DesignCheckSetId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/549d9f00-dbf1-1630-01f9-a836fa191564.htm) | Gets the object id of design check set that is used in the alignment. |
|  | [DesignCheckSetName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/628272cd-b286-e2f8-844a-9e7c934b3246.htm) | Gets the name of of design check set that is used in the alignment. |
|  | [DesignSpeeds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e49a0ed3-396e-8684-423c-bfe53b221db0.htm) | Gets the Alignment design speed collection. |
|  | [DisplayName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2629052f-fc61-f600-baa0-f5bc5ba3e4c7.htm) | Gets the Entity object's display name.  (Inherited from [Entity](Entity.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/af463576-0cf6-322d-27b6-7eb56f9e669f.htm) | Gets the Document. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [EndingStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8da8c15e-d06e-ccc1-3352-f9745dcddc7a.htm) | Gets the Alignment's end station. |
|  | [EndingStationWithEquations](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0b9efcac-c91f-9d4c-3cc8-c4d9310a659f.htm) | Gets the Alignment's end station with equations. |
|  | [Entities](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fbdaed84-8acb-ac4a-2e1e-d87aec3883b5.htm) | Gets the Alignment entities collection for the Alignment. |
|  | [FingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ae0e32a3-5a2e-2e79-5ea4-0fb99e170476.htm) | Gets or sets FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [FolderId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b239e15-c3a2-eda5-2a3a-5c9c40d54078.htm) | Gets the folder ObjectId of the Entity Returns ObjectId::Null if the Entity is located in root folder  (Inherited from [Entity](Entity.md)) |
|  | [HasRoundabout](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d53f4e24-dd8b-ff56-b220-65727f36d168.htm) | Gets whether this Alignment has a Roundabout. |
|  | [IsConnectedAlignment](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c77aa03b-7b32-371c-6454-1bf68894d926.htm) | Gets whether this Alignment is a connected alignment. |
|  | [IsCWSReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/baa311eb-b969-c6a7-36fb-35b50fec725e.htm) | Gets whether the Entity is a Civil Worksharing reference object. A Civil Worksharing reference object is a Civil object shared to Shared Space. It is not editable. But it can be updated to the new version in the Shared Space.  (Inherited from [Entity](Entity.md)) |
|  | [IsCWSSourceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a4314eed-319f-dcb5-71df-2c94f905762a.htm) | Gets whether the Entity is a Civil Worksharing source object. A Civil Worksharing source object is a Civil object shared to Shared Space. It is editable and can be updated to Shared Space.  (Inherited from [Entity](Entity.md)) |
|  | [IsEditable](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/60f1abfb-7e4b-4a8b-ab36-4bf7984b473d.htm) | Gets the value indicates whether the Feature derived entity (Alignment,Profile,etc) is editable.  (Inherited from [Feature](Feature.md)) |
|  | [IsOffsetAlignment](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5e4cfcf7-62ae-395b-29c1-37a76e81c67a.htm) | Gets whether this alignment is an offset alignment. |
|  | [IsPartialReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/230a34c2-321a-1d9e-410f-6b68cd8b9e00.htm) | Gets whether the surface is partial reference surface.  (Inherited from [Entity](Entity.md)) |
|  | [IsReadOnlyReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b13576f-032f-00cb-6608-e8d296d4aff2.htm) | Gets whether the Entity is a readonly reference object. A readonly reference object is either a data shortcut referece object or a Civil Worksharing reference object.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferencedSourceExisting](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fe81e385-4784-0d7e-5f43-62b35e998727.htm) | For reference object (IsReferenceObject == true), it will try to get its source entity while opening a drawing. This indicates whether the reference object has source entity.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fe937bd1-a2fb-247f-77dd-bc9792126591.htm) | Gets whether the Entity is a reference object. A reference object is located in another drawing, and linked using a data shortcut or Vault. If the entity is native to the current drawing this property returns false; if it is being referenced via data shortcuts or AutoCAD Vault it returns true.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceStale](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/68011554-3b75-81b6-8b4a-d44de36e91c2.htm) | For reference objects (IsReferenceObject == true), gets whether the Entity object's reference is stale.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceSubObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ec05972c-a5c2-60a0-4d73-e1e090481e43.htm) | For reference objects (IsReferenceObject == true), gets whether the Entity is a reference subobject. For example, when iterating through the structure of a pipe network referenced from another drawing, this property is true for each entity.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceValid](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/14ccd879-453f-ac71-9ee7-9ea6aa76f24f.htm) | For reference objects (IsReferenceObject == true), gets whether the Entity object's reference is valid.  (Inherited from [Entity](Entity.md)) |
|  | [IsSiteless](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/944cfa98-2f0d-b2ba-22f2-eb0f63485cff.htm) | Gets a bool value that indicates whether this Alignment is a siteless Alignment. |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/58470582-4e3c-e5af-7ca7-6e63c595c5e9.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [Entity](Entity.md)) |
|  | [Length](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/24455a1d-ad50-26f2-5e50-422afca3d212.htm) | Gets the Alignment's length. |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/124ec750-1b7b-7c09-e65d-5967901a0606.htm) | Gets or sets the Entity object's name.  (Inherited from [Entity](Entity.md)) |
|  | [OffsetAlignmentInfo](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2ecbe421-4c08-cbde-d078-56a9f03b93f9.htm) | Gets an OffsetAlignmentInfo object containing properties specific to Offset Alignments. |
|  | [RailAlignmentInfo](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3625892c-09d2-6e3b-ccc5-ffdba5ac6772.htm) | Gets a [RailAlignmentInfo](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3625892c-09d2-6e3b-ccc5-ffdba5ac6772.htm) object containing properties specific to Rail Alignments. |
|  | [ReferencePoint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/211c5248-8a2c-99b4-37f2-b698a069174e.htm) | Gets or sets the Alignment reference point. |
|  | [ReferencePointStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7ef460cc-5227-c2ff-46a1-b20924eaa365.htm) | Gets or sets the Alignment reference point station. |
|  | [ShowToolTip](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c92ebb30-3209-0eb4-00f6-5fe43986f900.htm) | Gets or sets whether to show tooltips for the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [SiteId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/07735415-b2ac-5f2d-a503-3ca4767f9c38.htm) | Gets the Id for the Site to which this Alignment belongs. ObjectId.Null for a siteless alignment. |
|  | [SiteName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e6a75d6e-cc49-4208-43c3-1d1aca1a21a6.htm) | Gets the name of the Site to which this Alignment belongs. a string of "" for a siteless alignment. |
|  | [StartingStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/09924487-3529-2d05-b39b-22daeccadcd0.htm) | Gets the Alignment's start station. |
|  | [StationEquations](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3084ebc3-2297-826e-d042-0ee8e7919ab3.htm) | Gets the Alignment's station equation collection. |
|  | [StationIndexIncrement](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a9c93eae-9570-728a-5a0e-2749865fc4f6.htm) | Gets or sets the Alignment station index increment. |
|  | [StyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/24141491-5c37-78f4-cffd-9ca830a8d5d9.htm) | Sets the Alignment's style Id.  (Overrides [EntityStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8ca3cbb7-8f41-cfb4-e030-d60289478846.htm)) |
|  | [StyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1870b47e-5f83-92f6-fc71-0bf78e8806c2.htm) | Sets the Alignment's style name.  (Overrides [EntityStyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b642b40-2d4b-1d6b-ed7d-97cd645ade91.htm)) |
|  | [SuperelevationCriticalStations](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/81440869-4ba5-7a90-d66b-324d9e8a0e18.htm) | Gets a collection of the SuperElevationCriticalStation objects in the Alignment. |
|  | [SuperelevationCurves](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7db43321-20f4-3f3c-5528-e39a63f20b9a.htm) | Gets a collection of the SuperElevationCurve objects in the Alignment. If the superelevation data is out of sync from alignment geometry, it will try to recalculate it. In this case, the alignment will be upgraded to write mode, the document will be locked, and modified notification could be sent out. |
|  | [SuperelevationType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c5634a58-66a5-d9e2-47e7-c5fba4ea1adf.htm) |  |
|  | [UpdateMode](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/02f5221d-608f-4135-a625-86d0104f6036.htm) | **Obsolete.**  Gets the update mode of the alignment. |
|  | [UseDesignCheckSet](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/85639cd1-02b0-2e2b-562c-c28101e3974e.htm) | Gets or sets whether the Alignment uses the design check set. |
|  | [UseDesignCriteriaFile](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/de2cc079-bd51-02d2-39c7-bbea0e94b7ef.htm) | Gets or sets whether the alignment uses the design criteria file. |
|  | [UseDesignSpeed](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4af26d28-e27b-b911-ef33-d0bcdecc0c0a.htm) | Gets or sets a bool value that indicates whether this Alignment uses degign speed. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [ComputeFingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cb83fa6b-3ad5-fb58-59d8-b6d75ecc0da9.htm) | Compute FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [CopyToSameSite](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c4b797bc-e4fb-2971-6c7f-28d404c0ce4e.htm) | Copies the Alignment to the same Site as this Alignment. Calling this method copies all children profiles, profile views and sample line group with this alignment as well. |
|  | [CopyToSite(ObjectId)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/08c4f141-4599-4ed6-3aa1-10fee5b20456.htm) | Copies the Alignment to another specified Site. Specifying ObjectId.Null to copy it to siteless. Calling this method copies all children profiles, profile views and sample line group with this alignment as well. |
|  | [CopyToSite(String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bb6a0fed-ef07-e665-c5e4-f56f1fb7d3c2.htm) | Copies the Alignment to another specified Site. Specifying "" to copy it to siteless. Calling this method copies all children profiles, profile views and sample line group with this alignment as well. |
|  | [Create(CivilDocument, String, ObjectId, ObjectId, ObjectId, ObjectId)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fc4b4000-6464-5d26-1c37-9c4672f8de42.htm) | Creates an Alignment without geometry information. |
|  | [Create(CivilDocument, String, String, String, String, String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/858c3c00-a967-985f-8c9a-750447e4c9e7.htm) | Creates an Alignment without geometry information. |
|  | [Create(CivilDocument, PolylineOptions, String, ObjectId, ObjectId, ObjectId, ObjectId)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/db966ebd-6646-86b2-e219-0a9d707fa35c.htm) | Creates an Alignment from the specified Polyline, Polyline2d or Polyline3d. |
|  | [Create(CivilDocument, PolylineOptions, String, String, String, String, String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bb5c29ce-e1bf-917c-aa1e-902777a8f20d.htm) | Creates an Alignment from the specified Polyline, Polyline2d or Polyline3d. |
|  | [Create(CivilDocument, String, ObjectId, ObjectId, ObjectId, ObjectId, AlignmentType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/49b94859-f9d2-0d55-4cbe-32f907f3ea17.htm) | Creates an Alignment without geometry information, with Alignment Type. |
|  | [Create(CorridorFeatureLine, String, ObjectId, ObjectId, ObjectId, ObjectId, AlignmentType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/24e103e3-d740-cd1d-f620-249f7c6a8a8a.htm) | Creates an Alignment from the specified CorridorFeatureLine. |
|  | [CreateConnectedAlignment](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6b62b385-7301-cc06-e462-85bf0e0dadd3.htm) | Creates an connected alignment. |
|  | [CreateOffsetAlignment(Double)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/dbf07a10-0e0e-dcc3-42c6-5a0f990b7178.htm) | **Obsolete.**  Creates an offset Alignment from the current alignment, returns the offset Alignment ObjectId. A positive value to create an offset alignment to the right side and negative to the left side. |
|  | [CreateOffsetAlignment(String, ObjectId, Double, ObjectId)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/415e9555-77e2-5e79-e0ce-9256a2cd859b.htm) | Creates an offset Alignment from the specified alignment object Id, returns the object Id of the offset alignment. |
|  | [CreateOffsetAlignment(Database, String, String, Double, String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d743515e-f022-63f7-ee99-c7f8ee2ad8d4.htm) | Creates an offset Alignment from the specified alignment name, returns the object Id of the offset alignment. |
|  | [CreateOffsetAlignment(String, ObjectId, Double, ObjectId, Double, Double)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/15c32bda-7f63-5692-2e41-b4fc2d3f0d9f.htm) | Creates an offset Alignment from the specified alignment object Id, returns the object Id of the offset alignment. |
|  | [CreateOffsetAlignment(Database, String, String, Double, String, Double, Double)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c8e55380-864b-430b-b863-d5aa410df19d.htm) | Creates an offset Alignment from the specified alignment name, returns the object Id of the offset alignment. |
|  | [DistanceToAlignment(Double, Alignment, Double, Double)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cd5f2226-d648-2d15-749d-72a487fc9a58.htm) | Computes the distance to another Alignment. If the target Alignment crosses the current Alignment, this method checks the distance to the target Alignment on both sides, and returns the shorter distance. |
|  | [DistanceToAlignment(Double, Alignment, AlignmentSide, Double, Double)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fd5afce5-166f-3e66-4b1c-75422530c7e1.htm) | Computes the distance to another Alignment, specifying the side of current Alignment to look for the target Alignment. |
|  | [GetAlignmentLabelGroupIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bcbfebdd-ae69-e8f6-2c5c-821b9df12253.htm) | Gets the ObjectIdCollection of the Alignment's label group. |
|  | [GetAlignmentLabelIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1926b0f6-7cca-c3e9-5f76-8e73b66d3340.htm) | Gets the ObjectIdCollection of the Alignment's labels. |
|  | [GetChildOffsetAlignmentIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/37a87f5d-b9cd-bf49-5a1d-af41b048d318.htm) | Gets the objectId collection of all child offset alignments, whose parent is this alignment instance. |
|  | [GetChildOffsetAlignmentIds(Boolean)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d9362641-3abf-ed18-8e4a-6d419e76700b.htm) | Gets the objectId collection of all child offset alignments, whose parent is this alignment instance. |
|  | [GetCrossSlopeAtStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/87c0a150-7e7a-7ef4-e4c4-ec1e8c231e16.htm) | Gets the cross slope value at the specified station for the indicated segment type. |
|  | [GetInstantaneousRadius](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/78c201ce-004a-c6b2-9113-2a7532ea1397.htm) | Returns the instantaneous radius at the specified station. |
|  | [GetLabelGroupIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/abb17f78-1ca7-1e5c-df8c-422a793bff9c.htm) | **Obsolete.**  Gets the ObjectIdCollection of the Alignment's label group. |
|  | [GetLabelIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/50603d54-1dd5-d6f9-9984-21651b3fbcdc.htm) | **Obsolete.**  Gets the ObjectIdCollection of the Alignment's labels. |
|  | [GetNextUniqueName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a7e027f2-5e6f-a4bb-ee5e-c3a5f9b0a3fe.htm) | Gets a string indicating a unique name for the Alignment. The input string could be a name template. |
|  | [GetPolyline](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/03cc7ed4-4cb3-f0b9-a9ec-9f364b990f9c.htm) | Gets a polyline from the Alignment geometry. |
|  | [GetProfileIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/13710c82-f2b8-44f6-3574-f73f918fc39e.htm) | Gets the ObjectIdCollection of all profiles belonging to this Alignment. |
|  | [GetProfileViewIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8009e280-e5dc-0f19-bab8-aaed693eca5d.htm) | Gets the ObjectIdCollection of all profile views belonging to this Alignment. |
|  | [GetReferenceInfo](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e00188ee-9ed6-8663-c7f5-cbc64fdc2399.htm) | For Data Shortcut reference entity (IsReferenceObject == true), gets the entity's reference information.  (Inherited from [Entity](Entity.md)) |
|  | [GetRegions](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cc51fede-090a-797f-4727-7fe739ca6eae.htm) | **Obsolete.**  Gets the regions, which are included in offset alignment or curb return. |
|  | [GetSampleLineGroupIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5add2bfc-766e-049b-4588-230539cc5805.htm) | Gets the ObjectIdCollection of all sample line groups belonging to this Alignment. |
|  | [GetStationSet(StationTypes)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4e84098f-2001-5174-2fef-5e49351490b2.htm) | Gets the station set according to the StationType. |
|  | [GetStationSet(StationTypes, Double)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8d951d3d-98f7-6696-867f-723476232606.htm) | Gets the station set according to the StationType and interval. |
|  | [GetStationSet(StationTypes, Double, Double)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cf595a72-f9bc-e217-c5bc-4ddbe702f42c.htm) | Gets the station set according to the StationType and intervals. |
|  | [GetStationSet(StationTypes, Double, Double, Double, Double)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/354a6803-d529-e131-30de-aca2730309c2.htm) | Gets the station set according to the StationType, intervals and station range. |
|  | [GetStationStringWithEquations](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/20c7503d-e650-629d-9527-733f9ddcf38d.htm) | Gets a string indicating the station of an Alignment using the Station equations. |
|  | [GetSuperelevationViewIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/738d26e2-c8ca-63ce-3c30-1824b1563962.htm) | Gets the ObjectIdCollection of all Superelevation views belonging to this Alignment. |
|  | [ImportLabelSet(ObjectId)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/dc86f9bb-822e-39a4-170c-93577a75d462.htm) | Takes the contents of the AlignmentLabelSetStyle template and copies its data into the database object. |
|  | [ImportLabelSet(String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6781a435-c448-c2d7-1d84-c3bafc051197.htm) | Takes the contents of the AlignmentLabelSetStyle template and copies its data into the Database object. |
|  | [PointLocation(Double, Double, Double, Double)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f7b94f73-828d-7988-4347-207ae780cc5c.htm) | Returns the easting and northing of a point on an Alignment given a station and an offset for the Alignment. |
|  | [PointLocation(Double, Double, Double, Double, Double, Double)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/99d3b19c-21bd-ab19-6684-894892a4e34a.htm) | Given station and offset values, returns the easting, northing, and bearing values at that point on the Alignment. |
|  | [RenumerateTags](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2b8e7fc8-24ea-f70f-9087-ff3075ed7cea.htm) | Renumerates the tags for all alignment segment labels (tangent, curve, and spiral) for the specified alignment. This function updates the tag numbers for all existing alignment segment labels according to their order along the alignment. |
|  | [Reverse](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3e88c054-19c2-9d75-ddf1-43778b01267d.htm) | Reverse the Alignment direction. |
|  | [StationOffset(Double, Double, Double, Double)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c6fe2704-261c-3cbd-d159-4d3324963f6f.htm) | Returns the station and offset on an Alignment at given easting and northing values. |
|  | [StationOffset(Double, Double, Double, Double, Double)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/188e5be6-5081-65de-4e6e-083956fb106f.htm) | Returns the nearest station and offset on an Alignment at given easting, northing and tolerance values. |
|  | [StationOffsetAcceptOutOfRange(Double, Double, Double, Double, Boolean)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7330c173-2e13-a316-dad4-e166edf2d7db.htm) | Returns the station and offset on an Alignment at given easting and northing values, the same as the StationOffset method. Whereas the StationOffset method throws an exception if the easting and northing are out of Alignment range, this one does not and instead returns either the starting or ending station as the station, and the offset returned is the distance between the easting and northing point and the first or last station. |
|  | [StationOffsetAcceptOutOfRange(Double, Double, Double, Double, Double, Boolean)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/35435d07-ca2e-d755-ab84-0c16437481de.htm) | Returns the station and offset on an Alignment at given easting and northing values, the same as the StationOffset method. Whereas the StationOffset method throws an exception if the easting and northing are out of Alignment range, this one does not and instead returns either the starting or ending station as the station, and the offset returned is the distance between the easting and northing point and the first or last station. |
|  | [TrackDistanceToAlignment(Double, NullableDouble, ObjectId, NullableDouble, TrackDistanceCalculationMode)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0c650d2c-7cf4-d245-29dc-0d3d9f936a1c.htm) | Computes the distance between tracks of two alignments. |
|  | [TrackDistanceToAlignment(ListDouble, NullableDouble, ObjectId, NullableDouble, TrackDistanceCalculationMode)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6d0a92b4-b0ea-5b2b-688a-6088b36031ba.htm) | Computes the distance between tracks of two alignments. |
|  | [TrackDistanceToAlignment(Double, Double, NullableDouble, ObjectId, NullableDouble, TrackDistanceCalculationMode)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bd4399a3-be34-b00b-1c08-d3ad71bd8b3c.htm) | Computes the minimum distance between tracks of two alignments. |
|  | [Update](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2c51d4a1-27b2-3712-b784-de9b0b329758.htm) | Updates the OffsetAlignmentInfo for an offset alignment object. |

## Remarks

Creating and defining the horizontal alignment is one of the first steps
in roadway, railroad, or site design.
**Note:** Sites are usually associated with a site, though you can create a "siteless" alignment and then associate it
with a site later. This may be useful if you want to create and manipulate an alignment that doesn't interact
with objects in an associated site. An alignment on a site interacts with objects in the site in two ways:

1. If an alignment exists on a site with parcels, the alignment will subdivide any parcels it crosses over.
2. If one or more alignments on a site form a closed region, a parcel will be created from the region.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
