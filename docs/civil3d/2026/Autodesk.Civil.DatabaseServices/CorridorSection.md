A section of a Corridor.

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
                    [Autodesk.Civil.DatabaseServicesGeoEntity](GeoEntity.md)\
                      [Autodesk.Civil.DatabaseServicesSection](Section.md)\
                        Autodesk.Civil.DatabaseServicesCorridorSection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class CorridorSection : Section
```

#### VB

```
Public NotInheritable Class CorridorSection
	Inherits Section
```

#### C++

```
public ref class CorridorSection sealed : public Section
```

The CorridorSection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6c8eb140-7eee-7c6f-e283-52289fa12db1.htm) | Gets the Application. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [CorridorSurfaceId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5183556b-e6c7-998f-1b3d-cbe5662760f9.htm) | Get corridor surface object id.  (Inherited from [Section](Section.md)) |
|  | [Description](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/751d9a84-e54f-fe00-8ed3-fcd5e0a052f1.htm) | Gets or sets the Entity object's description.  (Inherited from [Entity](Entity.md)) |
|  | [DisplayName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2629052f-fc61-f600-baa0-f5bc5ba3e4c7.htm) | Gets the Entity object's display name.  (Inherited from [Entity](Entity.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/af463576-0cf6-322d-27b6-7eb56f9e669f.htm) | Gets the Document. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [FingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ae0e32a3-5a2e-2e79-5ea4-0fb99e170476.htm) | Gets or sets FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [FolderId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b239e15-c3a2-eda5-2a3a-5c9c40d54078.htm) | Gets the folder ObjectId of the Entity Returns ObjectId::Null if the Entity is located in root folder  (Inherited from [Entity](Entity.md)) |
|  | [IsCWSReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/baa311eb-b969-c6a7-36fb-35b50fec725e.htm) | Gets whether the Entity is a Civil Worksharing reference object. A Civil Worksharing reference object is a Civil object shared to Shared Space. It is not editable. But it can be updated to the new version in the Shared Space.  (Inherited from [Entity](Entity.md)) |
|  | [IsCWSSourceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a4314eed-319f-dcb5-71df-2c94f905762a.htm) | Gets whether the Entity is a Civil Worksharing source object. A Civil Worksharing source object is a Civil object shared to Shared Space. It is editable and can be updated to Shared Space.  (Inherited from [Entity](Entity.md)) |
|  | [IsPartialReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/230a34c2-321a-1d9e-410f-6b68cd8b9e00.htm) | Gets whether the surface is partial reference surface.  (Inherited from [Entity](Entity.md)) |
|  | [IsReadOnlyReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b13576f-032f-00cb-6608-e8d296d4aff2.htm) | Gets whether the Entity is a readonly reference object. A readonly reference object is either a data shortcut referece object or a Civil Worksharing reference object.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferencedSourceExisting](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fe81e385-4784-0d7e-5f43-62b35e998727.htm) | For reference object (IsReferenceObject == true), it will try to get its source entity while opening a drawing. This indicates whether the reference object has source entity.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fe937bd1-a2fb-247f-77dd-bc9792126591.htm) | Gets whether the Entity is a reference object. A reference object is located in another drawing, and linked using a data shortcut or Vault. If the entity is native to the current drawing this property returns false; if it is being referenced via data shortcuts or AutoCAD Vault it returns true.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceStale](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/68011554-3b75-81b6-8b4a-d44de36e91c2.htm) | For reference objects (IsReferenceObject == true), gets whether the Entity object's reference is stale.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceSubObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ec05972c-a5c2-60a0-4d73-e1e090481e43.htm) | For reference objects (IsReferenceObject == true), gets whether the Entity is a reference subobject. For example, when iterating through the structure of a pipe network referenced from another drawing, this property is true for each entity.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceValid](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/14ccd879-453f-ac71-9ee7-9ea6aa76f24f.htm) | For reference objects (IsReferenceObject == true), gets whether the Entity object's reference is valid.  (Inherited from [Entity](Entity.md)) |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/58470582-4e3c-e5af-7ca7-6e63c595c5e9.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [Entity](Entity.md)) |
|  | [LeftOffset](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b31ddde0-e7f6-0bba-6efe-00b6b385f787.htm) | Gets the left offset value of the Section.  (Inherited from [Section](Section.md)) |
|  | [LeftSwathWidth](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/646f718f-156b-8f75-c787-6f456a5ee3a2.htm) | Gets or Sets the left swath width value of the Section.  (Inherited from [Section](Section.md)) |
|  | [MaximumElevation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c4b8fdae-421e-1dd0-3e1b-38c83c0eb8b7.htm) | Gets the maximum elevation of the Section.  (Inherited from [Section](Section.md)) |
|  | [MinmumElevation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d9d15824-013f-eef9-6f20-d9baadf34b70.htm) | Gets the minimum elevation of the Section.  (Inherited from [Section](Section.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/124ec750-1b7b-7c09-e65d-5967901a0606.htm) | Gets or sets the Entity object's name.  (Inherited from [Entity](Entity.md)) |
|  | [ParentId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0cae43fb-9df1-9e21-623c-564d885663c6.htm) | **Obsolete.**  Gets the ObjectId of the Section object's parent.  (Inherited from [Section](Section.md)) |
|  | [RightOffset](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bb4aafef-5171-b4b4-d16c-fc815e29dcde.htm) | Gets the right offset value of the Section.  (Inherited from [Section](Section.md)) |
|  | [RightSwathWidth](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b28c01cc-c037-0684-1e97-cbe292051716.htm) | Gets or Sets the right swath width value of the Section.  (Inherited from [Section](Section.md)) |
|  | [SampleLineId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d5c06006-2c74-6b18-c5de-00a2520e0192.htm) | Gets the ObjectId of the Section object's parent sample line.  (Inherited from [Section](Section.md)) |
|  | [SectionPoints](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6a7885c4-7fec-e770-d066-57b3bc1337f6.htm) | Gets all the geometry points of the Section.  (Inherited from [Section](Section.md)) |
|  | [ShowToolTip](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c92ebb30-3209-0eb4-00f6-5fe43986f900.htm) | Gets or sets whether to show tooltips for the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [SourceId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2134a683-145d-dea8-9ea8-2034e7d25a5d.htm) | Gets the ObjectId of the Section's Source  (Inherited from [Section](Section.md)) |
|  | [SourceName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2947ecf6-c68e-db8d-b2ca-61b5296f57b9.htm) | Gets the source name of the Section.  (Inherited from [Section](Section.md)) |
|  | [SourceType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e37cd2ff-b951-6153-7575-7bb7416fe5fd.htm) | Gets the data type of Section.  (Inherited from [Section](Section.md)) |
|  | [Station](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f02eead5-3cd5-d8da-82d4-8604e3a60b70.htm) | Gets the station of parent of Sampleline.  (Inherited from [Section](Section.md)) |
|  | [StyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/caf3b4fc-edbf-68c0-5dd0-84d89b0f12cf.htm) | Sets the CodeSetStyleId.  (Overrides [SectionStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/aca96b7e-5b54-675c-1c97-5873d443b445.htm)) |
|  | [StyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/21721d7b-1842-1262-3931-0e334a0a8eb5.htm) | Sets the CodeSetStyle by name.  (Overrides [SectionStyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0c301d58-d0b9-bbed-0d4a-26b052f0d87c.htm)) |
|  | [UpdateMode](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/aee60c78-dcf7-db13-b073-d13b07ba177d.htm) | Gets or sets the update mode of Section.  (Inherited from [Section](Section.md)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [ComputeFingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cb83fa6b-3ad5-fb58-59d8-b6d75ecc0da9.htm) | Compute FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [GetCorridor](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/11b1d4e7-5b77-2ad5-5b41-05e94aad1c52.htm) | Gets the ObjectId of the parent Corridor. |
|  | [GetLinkCodes](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/13a14e1b-054a-b9b3-6d4a-f2d04c0297f5.htm) | Gets the link codes from current CorridorSection's subassemblies. |
|  | [GetPointCodes](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1c916758-1763-ff8d-b6a8-b4e74cf09dae.htm) | Gets the point codes from current CorridorSection's subassemblies. |
|  | [GetReferenceInfo](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e00188ee-9ed6-8663-c7f5-cbc64fdc2399.htm) | For Data Shortcut reference entity (IsReferenceObject == true), gets the entity's reference information.  (Inherited from [Entity](Entity.md)) |
|  | [GetShapeCodes](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c7f50745-b9e3-4ebb-5855-4a25f82c7f82.htm) | Gets the shape codes from current CorridorSection's subassemblies. |
|  | [SetCorridor(ObjectId)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a0bc7341-5c3f-c80b-e54b-72280d1e8465.htm) | Sets the source Corridor for the section. |
|  | [SetCorridor(String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d36a5ec0-bfce-3703-c61b-49548562271a.htm) | Sets the source Corridor for the section. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
