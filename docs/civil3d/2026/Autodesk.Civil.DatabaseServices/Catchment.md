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
                    Autodesk.Civil.DatabaseServicesCatchment\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class Catchment : Entity
```

#### VB

```
Public NotInheritable Class Catchment
	Inherits Entity
```

#### C++

```
public ref class Catchment sealed : public Entity
```

The Catchment type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [AntecedentWetness](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5526b251-c320-07d1-569f-09865595cb9a.htm) | **Obsolete.**  This property has been deprecated. |
|  | [Application](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6c8eb140-7eee-7c6f-e283-52289fa12db1.htm) | Gets the Application. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [Area2d](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f9a1289a-484d-7882-ac2a-c46b932bdbeb.htm) | Gets the 2d Area of the boundary. |
|  | [AverageSlope](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/eb7f1d4c-cf0e-69b3-fe5f-1d8560b48fef.htm) | Gets/Sets the average slope of the catchment area. |
|  | [BoundaryPolyline2d](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1effa064-aac2-941e-97c0-38013ad2269c.htm) | Gets the 2d boundary polyline. |
|  | [BoundaryPolyline3d](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d3140831-672f-d9bb-3be7-9886a0e19f5c.htm) | Gets/Sets the 3d boundary polyline. |
|  | [ChannelFlowSegments](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/18d7da46-e33a-2fd0-9e57-1a3e2041eb6f.htm) | Gets the count of Channel Flow Segments for TR-55 TOC method. |
|  | [ChannelFlowTravelTime](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b9bd7e5d-ad29-3f20-ce3a-1d84ee8e6819.htm) | Gets the Channel time(hours) of Sheet Flow Segments for TR-55 TOC method. |
|  | [CompositeCurveNumber](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4fa4ee3c-0b70-ea05-7974-eb573d9f5a74.htm) | Gets/Sets the compiste curve number of the catchment area. |
|  | [Conductivity](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/62519a38-9cc3-123b-3f78-6a2b5230a182.htm) | Gets/Sets the conductivity of the catchment area. |
|  | [ContainingGroupId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b2dbe2f7-0958-50f6-0a56-111ebfc73e3e.htm) | Gets the containing group Id of the catchment area. |
|  | [CurveNumber](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b382b22e-c654-96d6-578e-74662749769d.htm) | **Obsolete.**  This property has been deprecated use [CompositeCurveNumber](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4fa4ee3c-0b70-ea05-7974-eb573d9f5a74.htm) instead. |
|  | [CurveNumberDryingTime](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2107544f-3c3e-112c-bf65-d2c95aa4cfbc.htm) | Gets/Sets the drying time of the catchment area. |
|  | [DecayConstant](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5cde7733-7b3f-2100-ac48-b88dde9dc355.htm) | Gets/Sets the decay constant of the catchment area. |
|  | [Description](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/751d9a84-e54f-fe00-8ed3-fcd5e0a052f1.htm) | Gets or sets the Entity object's description.  (Inherited from [Entity](Entity.md)) |
|  | [DischargePoint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/429779a2-fbf2-0cc9-1216-be9f1d28c6ef.htm) | Gets the discharge point of the catchment area. |
|  | [DisplayName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2629052f-fc61-f600-baa0-f5bc5ba3e4c7.htm) | Gets the Entity object's display name.  (Inherited from [Entity](Entity.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/af463576-0cf6-322d-27b6-7eb56f9e669f.htm) | Gets the Document. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [DurationOfPeak](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8449a811-3ed2-3604-34bb-79cec02c5b1e.htm) | Gets/Sets the duration of peak for the catchment area. |
|  | [EquivalentWidth](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e931da99-2cd0-c8e4-61e5-9d3a29497a1c.htm) | Gets/Sets the equivalent width of the catchment area. |
|  | [Exclusionary](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f0255a78-507c-5e4a-169e-2f6c8f0ff7b5.htm) | Gets the exclusionary flag of the catchment area. |
|  | [FingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ae0e32a3-5a2e-2e79-5ea4-0fb99e170476.htm) | Gets or sets FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [FlowPath](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/23bd10b9-5d0c-31d4-f544-f849f7591fd2.htm) | Gets the FlowPath of the Catchment. |
|  | [FlowPathLength](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a5c634b6-90fd-3000-a28f-18784153f74e.htm) | Gets the flow path lenght of the catchment area. |
|  | [FolderId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b239e15-c3a2-eda5-2a3a-5c9c40d54078.htm) | Gets the folder ObjectId of the Entity Returns ObjectId::Null if the Entity is located in root folder  (Inherited from [Entity](Entity.md)) |
|  | [HortonDryingTime](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/08b23f7a-13a9-27b7-fb91-c9a4838e90e3.htm) | Gets/Sets the drying time of the catchment area. |
|  | [HydrologicallyMostDistantLength](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7ef578e1-3681-1ab0-096c-4ed2366cb0d6.htm) | **Obsolete.**  This property has been deprecated use [FlowPathLength](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a5c634b6-90fd-3000-a28f-18784153f74e.htm) instead. |
|  | [HydrologicallyMostDistantPoint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/094f1434-65b9-0eb1-41aa-88cd0ea90f6d.htm) | Gets the hydrologically most distant point of the catchment area. |
|  | [HydrologicalSoilGroup](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bc407555-7610-1a2b-1afa-64bbfcfcba27.htm) | **Obsolete.**  This property has been deprecated. |
|  | [ImperviousArea](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d983112d-acb0-b861-ef4c-558e02726144.htm) | Gets/Sets the Impervious Area Percentage. |
|  | [ImperviousDeppressionStorageDepth](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9de8b143-7bf8-fe74-24e2-495a73cb2d6a.htm) | **Obsolete.**  This property has been deprecated use [ImperviousDepressionStorageDepth](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c940a46c-1f5d-f863-f948-65f6dea0bbdb.htm) instead. |
|  | [ImperviousDepressionStorageDepth](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c940a46c-1f5d-f863-f948-65f6dea0bbdb.htm) | Gets/Sets the impervious deppression storage depth of the catchment area. |
|  | [ImperviousManningsN](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ad8d4694-e49d-ed42-ca5c-31e390e0cb07.htm) | Gets/Sets the impervious Manning's N of the catchment area. |
|  | [ImperviousNoDepression](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a60933d3-68c2-37dd-b7ef-7d11b855d7dc.htm) | Gets/Sets the impervious no depression of the catchment area. |
|  | [InfiltrationMethod](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d20f92f4-a182-0094-dfe5-f1a694daf4bd.htm) | Gets/Sets the infiltration method of the catchment area. |
|  | [InitialAbstractionDepth](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1008e8b4-5371-b809-d64c-247f217b626f.htm) | Gets/Sets the initial abstraction depth value for the catchment area. |
|  | [InitialAbstractionFraction](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/95ac7357-03fe-4c53-b391-50ad9c509ff4.htm) | Gets/Sets the initial abstraction fraction value for the catchment area. |
|  | [InitialAbstractionType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/59dff70f-3397-10cc-264c-658545b4b7b9.htm) | Gets/Sets the initial abstraction type for the catchment area. |
|  | [InitialDeficit](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0db257d7-5ca4-a163-6d90-33cca2c80205.htm) | Gets/Sets the initial deficit of the catchment area. |
|  | [InternalRouting](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7f41b78b-242d-f997-cc5b-7d42854dfeb2.htm) | Gets/Sets the internal routing of the catchment area. |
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
|  | [ManningsCoefficient](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c0bd5f61-7980-6b0f-bf2a-b2f7ddb292c7.htm) | **Obsolete.**  This property has been deprecated. |
|  | [MaxInfiltrationRate](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/63c236cf-5939-d1b8-bd99-d24afcb3758b.htm) | Gets/Sets the max. infiltration rate of the catchment area. |
|  | [MaxInfiltrationVolume](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cc269ccf-f1c9-3dfd-e151-2aa7229d2886.htm) | Gets/Sets the max. infiltration volume of the catchment area. |
|  | [MinInfiltrationRate](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/804dfa4d-43db-f6ad-c52d-7e746c64dd75.htm) | Gets/Sets the min. infiltration rate of the catchment area. |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/124ec750-1b7b-7c09-e65d-5967901a0606.htm) | Gets or sets the Entity object's name.  (Inherited from [Entity](Entity.md)) |
|  | [Perimeter2d](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/06861266-55cd-4f4b-554b-810bd55a296f.htm) | Gets the 2d Perimeter of the boundary polyline. |
|  | [PerviousDeppressionStorageDepth](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/64d03332-e5bc-83c5-321b-d3b494a2a285.htm) | **Obsolete.**  This property has been deprecated use [PerviousDepressionStorageDepth](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0624302f-b777-ab55-6351-f952cbb23b6b.htm) instead. |
|  | [PerviousDepressionStorageDepth](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0624302f-b777-ab55-6351-f952cbb23b6b.htm) | Gets/Sets the pervious deppression storage depth of the catchment area. |
|  | [PerviousManningsN](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8b886055-b48a-c238-5061-ed8734c26b7e.htm) | Gets/Sets the pervious Manning's N of the catchment area. |
|  | [RecessionMultiplier](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/82f8167e-4230-36b0-85be-be8408325754.htm) | Gets/Sets the recession multiplier for the catchment area. |
|  | [ReferenceDischargeObjectId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1da450e6-4ac2-93ef-3af8-75122287bcb9.htm) | Gets/Sets the reference discharge object id for the catchment area. |
|  | [ReferenceDischargeObjectName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e5211a89-a5a8-501b-2e97-c854ab217a07.htm) | Gets the reference discharge object name for the catchment area. |
|  | [ReferencePipeNetworkId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8d9a56ec-1b01-c8bc-5afb-0bee49d24bc7.htm) | Gets the reference pipe network for the catchment area. |
|  | [ReferencePipeNetworkName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/15df9c57-6c5f-bacb-ac4f-a6b71a598c1b.htm) | Gets the reference pipe network for the catchment area. |
|  | [ReferencePipeNetworkStructureId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ee149c25-861c-0223-bdb3-c398dd536023.htm) | **Obsolete.**  This property has been deprecated use [ReferenceDischargeObjectId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1da450e6-4ac2-93ef-3af8-75122287bcb9.htm) instead. |
|  | [ReferencePipeNetworkStructureName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f009771c-ecc0-f19d-cc2b-e603fa717c0f.htm) | **Obsolete.**  This property has been deprecated use [ReferenceDischargeObjectName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e5211a89-a5a8-501b-2e97-c854ab217a07.htm) instead. |
|  | [ReferenceSurfaceId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/042fd37d-1da1-cf38-dab1-4a233f085b0f.htm) | Gets/Sets the reference surface for the catchment area. |
|  | [ReferenceSurfaceName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/094f0a6b-214b-5497-0982-e812b8107acc.htm) | Gets the reference surface for the catchment area. |
|  | [RoutingPercentage](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cc3baca6-59d0-3faa-ae66-4f8bce311f03.htm) | Gets/Sets the routing percentage of the catchment area. |
|  | [RunoffCoefficient](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/76b7463c-999a-c7e2-aded-550251a95c28.htm) | Gets/Sets the runoff coefficient for the catchment area. |
|  | [RunoffMethod](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e430d496-120e-960c-d38d-68805d832a8a.htm) | Gets/Sets runoff method for the catchment area. |
|  | [ShallowFlowSegments](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/31c7705e-74f4-3c24-f5a3-27781a96dfb6.htm) | Gets the count of Shallow Flow Segments for TR-55 TOC method. |
|  | [ShallowFlowTravelTime](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9aee88ed-84f3-3c63-d587-1bb962d7ce9e.htm) | Gets the travel time(hours) of Shallow Flow Segments for TR-55 TOC method. |
|  | [ShapeFactor](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cf134f17-b46e-ad7f-d5f7-616804ce11c0.htm) | Gets/Sets the shape factor value for the catchment area. |
|  | [ShapeType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b77d7c8f-f02a-ad1b-4bcd-708b6cd544eb.htm) | Gets/Sets the shape type for the catchment area. |
|  | [SheetFlowSegments](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5af6cee7-6d3b-63be-cd35-baef3ed31ac4.htm) | Gets the count of Sheet Flow Segments for TR-55 TOC method. |
|  | [SheetFlowTravelTime](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/39bd9d90-0686-ca37-dd5d-f231133e02d3.htm) | Gets the travel time(hours) of Sheet Flow Segments for TR-55 TOC method. |
|  | [ShowToolTip](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c92ebb30-3209-0eb4-00f6-5fe43986f900.htm) | Gets or sets whether to show tooltips for the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [StyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b6c0d3d5-a251-99df-255f-9d4ecabf74f7.htm) | Gets / Sets the catchment style.  (Overrides [EntityStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8ca3cbb7-8f41-cfb4-e030-d60289478846.htm)) |
|  | [StyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b642b40-2d4b-1d6b-ed7d-97cd645ade91.htm) | Gets or sets the Entity object's style name.  (Inherited from [Entity](Entity.md)) |
|  | [SuctionHead](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1ae3ccf2-7f9d-5a6d-5ac1-62162e1557ce.htm) | Gets/Sets the suction head of the catchment area. |
|  | [TimeOfConcentration](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/da74320e-4fc6-a5d2-76dc-6256e5d23834.htm) | Gets the time of concentration for the catchment area. |
|  | [TimeOfConcentrationCalculationMethod](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f2f798ac-7c23-9a12-dac9-ea56c41c25ce.htm) | Gets/Sets the time of concentration method for the catchment area. |
|  | [UnconnectedImperviousArea](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/82926e82-a1bd-e36d-e719-d309cfecd756.htm) | **Obsolete.**  This property has been deprecated. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [ComputeFingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cb83fa6b-3ad5-fb58-59d8-b6d75ecc0da9.htm) | Compute FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [Create](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d4029e5f-fff7-5396-5156-e65182c1fa0c.htm) | Creates a new catchment given a name, style id, reference surface id, polyline. |
|  | [CreateCopy](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/52c8b290-b39f-4651-7503-413ff664579a.htm) | Creates a copy of the catchment and assigns it to a new group. This is equivalent to a Copy Catchment To Group operation. To be consistent with the user interface, the user shall change the name of the new catchment (if desired) after the copy operation has been performed. |
|  | [GetAvailableCatchmentLabelIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/784169e1-3027-6577-a32d-bf41397b3617.htm) | Gets the ObjectIdCollection of all CatchmentLabels for the Catchment. |
|  | [GetAvailableFlowSegmentLabelIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/31fce160-40cf-b2db-121e-692e390d41ab.htm) | Gets the ObjectIdCollection of all FlowSegmentLabels for the Catchment. |
|  | [GetFlowPath](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/11c82acd-c8ad-1498-369d-f4a9adb6adb2.htm) | **Obsolete.**  Get the FlowPath of the Catchment. |
|  | [GetReferenceInfo](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e00188ee-9ed6-8663-c7f5-cbc64fdc2399.htm) | For Data Shortcut reference entity (IsReferenceObject == true), gets the entity's reference information.  (Inherited from [Entity](Entity.md)) |
|  | [SetFlowPath(FlowPath)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ad00a532-d31a-bb5d-b971-955b3ab6c44b.htm) | **Obsolete.**  Sets the FlowPath of the Catchment from another flow path. |
|  | [SetFlowPath(Point3dCollection)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9564574c-133f-4af6-7fea-2d9ad2a69e7f.htm) | **Obsolete.**  Sets the FlowPath of the Catchment from an array of points. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
