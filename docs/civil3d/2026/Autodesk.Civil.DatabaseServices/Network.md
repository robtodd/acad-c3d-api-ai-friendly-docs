The container object used to associate pipes and structures that are part of the same pipe run or pipe network.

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
                      Autodesk.Civil.DatabaseServicesNetwork\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class Network : GeoEntity
```

#### VB

```
Public NotInheritable Class Network
	Inherits GeoEntity
```

#### C++

```
public ref class Network sealed : public GeoEntity
```

The Network type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6c8eb140-7eee-7c6f-e283-52289fa12db1.htm) | Gets the Application. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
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
|  | [ModifiedPipeNetworkSectionLayerName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3baccd86-7494-3d1f-4cdd-2f726cd8f477.htm) | Gets or sets the pipe network section layer name. |
|  | [ModifiedPipePlanLayerName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1fc4ca16-9c03-1c93-2026-239b58fb07d8.htm) | Gets or sets the modified pipe plan layer name, with suffix or prefix (returns the same as PipePlanLayerName if there is no suffix or prefix) |
|  | [ModifiedPipeProfileLayerName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4674807c-bd44-f49e-a29b-add602d11887.htm) | Gets or sets the modified pipe profile layer name, with suffix or prefix (returns the same as PipeProfileLayerName if there is no suffix or prefix) |
|  | [ModifiedStructurePlanLayerName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2ef7587f-1192-833f-2dfa-6de5aeccd031.htm) | Gets or sets the modified structure plan layer name, with suffix or prefix (returns the same as StructurePlanLayerName if there is no suffix or prefix) |
|  | [ModifiedStructureProfileLayerName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f96d47b2-de59-5d2f-f046-f6bbca46353f.htm) | Gets or sets the modified structure profile layer name, with suffix or prefix (returns the same as StructureProfileLayerName if there is no suffix or prefix) |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/124ec750-1b7b-7c09-e65d-5967901a0606.htm) | Gets or sets the Entity object's name.  (Inherited from [Entity](Entity.md)) |
|  | [PartsListId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5870b024-55d6-c99b-200c-87fdd4ea1a60.htm) | Gets or sets the part list id. |
|  | [PartsListName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d4b509a6-3f1d-3328-cd1b-77436671deba.htm) | Gets or sets the part list name. |
|  | [PipeNameTemplate](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/31386c53-7cad-be6b-dc0e-4d6323f954b4.htm) | Gets or sets the pipe name template string. |
|  | [PipeNetworkSectionLayerId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bca64323-1f8c-3309-97be-2e6ef87dcf4b.htm) | Gets or sets the pipe network section layer id. |
|  | [PipeNetworkSectionLayerName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/beb6d240-8270-e02a-c742-2a884379df0b.htm) | Gets or sets the pipe network section layer name. |
|  | [PipePlanLabelStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/329bdf06-3f5c-6543-84cf-bd35e36d5308.htm) | Gets or sets the pipe plan label style id. |
|  | [PipePlanLabelStyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9c530f1c-d997-1d6c-b8fe-596fadaa0ca1.htm) | Gets or sets the pipe plan label style name. |
|  | [PipePlanLayerId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9c2b007d-4d98-bb18-f965-c3c0e07b3353.htm) | Gets or sets the pipe plan layer id. |
|  | [PipePlanLayerName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ce118bcb-b765-f2e6-0b9f-c52e145782fc.htm) | Gets or sets the pipe plan layer name. |
|  | [PipeProfileLabelStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5cda9106-6226-c71b-ff24-1767d0056780.htm) | Gets or sets the pipe profile label style id. |
|  | [PipeProfileLabelStyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cb56c306-a618-65b9-c466-91d2f04a3084.htm) | Gets or sets the pipe profile label style name. |
|  | [PipeProfileLayerId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a785ae41-429b-845c-b08b-c2941ffeddd4.htm) | Gets or sets the pipe profile layer id. |
|  | [PipeProfileLayerName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/729fb898-a7e7-0088-55d0-61e0bf9a254a.htm) | Gets or sets the pipe profile layer name. |
|  | [ReferenceAlignmentId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cc05cd26-d4ad-cc1f-5a82-fc28852b7509.htm) | Gets or sets the reference alignment id. |
|  | [ReferenceAlignmentName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/583a7aef-4339-d4b9-c9ab-8c6e19684ddc.htm) | Gets or sets the reference alignment name. |
|  | [ReferenceSurfaceId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0d9ad5a6-17d0-bbc7-1a4b-d9e1b10efe78.htm) | Gets or sets the reference surface id. |
|  | [ReferenceSurfaceName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6e34afa1-95bb-cc82-e490-b4fe4df53fa9.htm) | Gets or sets the reference surface name. |
|  | [ShowToolTip](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c92ebb30-3209-0eb4-00f6-5fe43986f900.htm) | Gets or sets whether to show tooltips for the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [StructureNameTemplate](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/11e86ea4-9239-5d2e-d10a-e965c8c550aa.htm) | Gets or sets the structure name template string. |
|  | [StructurePlanLabelStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b92e6627-f218-d8c4-3e5b-8872e62576f4.htm) | Gets or sets the structure plan label style id. |
|  | [StructurePlanLabelStyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8ca0069a-2230-4652-b1b4-19cb60f7eb36.htm) | Gets or sets the structure plan label style name. |
|  | [StructurePlanLayerId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a20b3bd6-05a0-1123-4de5-e95f69eb3723.htm) | Gets or sets the structure plan layer id. |
|  | [StructurePlanLayerName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/97142a9e-42e0-3660-8759-85ce0a14ad6c.htm) | Gets or sets the structure plan layer name. |
|  | [StructureProfileLabelStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5388ff57-14e6-dea6-2b65-8e27495b7ee2.htm) | Gets or sets the structure profile label style id. |
|  | [StructureProfileLabelStyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/44d10548-6b86-7993-b04c-e1406aaa474f.htm) | Gets or sets the structure profile label style name. |
|  | [StructureProfileLayerId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3ee487cb-9f34-1a16-f9e4-74b8e8c35c3c.htm) | Gets or sets the structure profile layer id. |
|  | [StructureProfileLayerName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/947be5eb-0d86-8aea-80ea-6593a42971bb.htm) | Gets or sets the structure profile layer name. |
|  | [StyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8ca3cbb7-8f41-cfb4-e030-d60289478846.htm) | Gets or sets the Entity object's style Id.  (Inherited from [Entity](Entity.md)) |
|  | [StyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b642b40-2d4b-1d6b-ed7d-97cd645ade91.htm) | Gets or sets the Entity object's style name.  (Inherited from [Entity](Entity.md)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [AddCurvePipe(ObjectId, ObjectId, PipeCurveGeometry, Boolean)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/946cc391-259b-65ad-6e37-479b65cb94da.htm) | Add a curve pipe by using the geometry information of an input curve. |
|  | [AddCurvePipe(ObjectId, ObjectId, Curve3d, Boolean, ObjectId, Boolean)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f8849798-9545-537b-051d-53c82ec59452.htm) | **Obsolete.**  Add a curve pipe by using the geometry information of an input curve. |
|  | [AddLinePipe](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ef5e51e3-c20a-f2b6-1840-bab775a2d88f.htm) | Add a line pipe by using the geometry information of an input line. |
|  | [AddStructure(ObjectId)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2b15a582-3747-8b5a-85b4-ff5c02749c9a.htm) | Add an existing structure into the network. |
|  | [AddStructure(ObjectId, ObjectId, Point3d, Double, ObjectId, Boolean)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/47c531fa-f2c6-4a0d-d3a2-71fcb8be154a.htm) | Create and add a new structure into the network. |
|  | [BreakPipe](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4587d91f-61a0-c49e-6fe0-1e6551ae2b4b.htm) | Break the specified pipe with a specified existing structure at a point. |
|  | [ComputeFingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cb83fa6b-3ad5-fb58-59d8-b6d75ecc0da9.htm) | Compute FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [Create](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/45fec93e-f4c7-e5fc-6112-0ce7d676cfe2.htm) | Creates a pipe network specified by name. |
|  | [FindShortestNetworkPath](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4e245ebc-ede6-291d-0ead-7c0d2b3f86d9.htm) | Find a shortest path in the network. |
|  | [GetPipeIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b14e69c1-fe0a-4486-3406-44c28c1630e7.htm) | Gets the objectId collection of all pipes belonging to this pipe network. |
|  | [GetReferenceInfo](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e00188ee-9ed6-8663-c7f5-cbc64fdc2399.htm) | For Data Shortcut reference entity (IsReferenceObject == true), gets the entity's reference information.  (Inherited from [Entity](Entity.md)) |
|  | [GetSpanningPipePlanLabelIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cc139c36-664b-1063-c0c3-161857260d76.htm) | Gets the spanning pipe plan label collection. |
|  | [GetSpanningPipeProfileLabelIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/085898e3-0ab6-98a3-23c5-8cef089afb09.htm) | Get the spanning pipe profile label collection. |
|  | [GetStructureIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e2146e32-a233-3db4-946b-3e75ef8eaf32.htm) | Gets the objectId collection of all structures belonging to this pipe network. |
|  | [MoveParts](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/90ba51f0-38b7-09c2-6285-c093f9a61271.htm) | Moves the specified parts of the network into another network. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
