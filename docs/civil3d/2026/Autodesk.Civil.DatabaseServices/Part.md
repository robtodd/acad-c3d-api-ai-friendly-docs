A pipe network part, base class for Pipe and Structure classes.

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
                      Autodesk.Civil.DatabaseServicesPart\
                        [Autodesk.Civil.DatabaseServicesPipe](Pipe.md)\
                        [Autodesk.Civil.DatabaseServicesStructure](Structure.md)\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public abstract class Part : GeoEntity
```

#### VB

```
Public MustInherit Class Part
	Inherits GeoEntity
```

#### C++

```
public ref class Part abstract : public GeoEntity
```

The Part type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6c8eb140-7eee-7c6f-e283-52289fa12db1.htm) | Gets the Application. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [ConnectedPartCount](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4c704f6a-c9a6-e0a0-a322-761ca43e8f9e.htm) | Gets the number of parts that connects to the part |
|  | [Description](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/751d9a84-e54f-fe00-8ed3-fcd5e0a052f1.htm) | Gets or sets the Entity object's description.  (Inherited from [Entity](Entity.md)) |
|  | [DisplayName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2629052f-fc61-f600-baa0-f5bc5ba3e4c7.htm) | Gets the Entity object's display name.  (Inherited from [Entity](Entity.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/af463576-0cf6-322d-27b6-7eb56f9e669f.htm) | Gets the Document. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [Domain](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c7dd0399-8d47-967e-abe9-f03c7f931c68.htm) | Gets the part's domain. |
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
|  | [KnownFlow](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/09f80928-1564-60d0-7270-963283a21f64.htm) | Gets or sets the the known flow to a network part. This value is used by the Analyze Gravity Network command in addition to any flow resulting from a catchment. |
|  | [Material](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/86f680f0-7ce4-04df-938e-481ba46f77d5.htm) | Gets the material defined for this part. |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7dc1e2a1-e74e-31ec-6828-e32186fb78b4.htm) | Gets part's name.  (Overrides [EntityName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/124ec750-1b7b-7c09-e65d-5967901a0606.htm)) |
|  | [NetworkId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5891ffe7-23fd-28a5-d9d0-66105e698c19.htm) | Gets the object id of the network to which this part belongs |
|  | [NetworkName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/755b6e1e-e16a-ac8f-6086-f1db4a32bc74.htm) | Gets the name of the network to which this part belongs |
|  | [OverrideRuleSet](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/445851b6-2b85-42f8-3463-da274eb125de.htm) | Gets or sets whether to use overridden rules. |
|  | [ParamsBool](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e587668b-e854-2d75-7ab1-bd97516112b1.htm) | Gets the boolean parameters collection. |
|  | [ParamsDouble](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ab6656ce-f1cb-17fd-4120-66e24894c149.htm) | Gets the double parameters collection. |
|  | [ParamsLong](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c81c983f-7184-9011-5a6c-304493b72fd6.htm) | Gets the long parameters collection. |
|  | [ParamsString](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bc3f5a34-dc86-6633-9624-7981a28cd55d.htm) | Gets the string parameters collection. |
|  | [PartData](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f32b2833-7274-0ecf-e9b2-32dcfe409275.htm) | Gets or sets the part data record. |
|  | [PartDefId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/83cd54f0-46a4-ff8b-3898-f6b12909506a.htm) | Gets the object id of PartDef. |
|  | [PartDescription](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8a688e74-2081-6689-8d8a-860f9ea156a2.htm) | Gets the part’s description in content catalog. |
|  | [PartFamilyId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cd8c23d9-cc7c-ecc0-372c-0eef3e766f51.htm) | Gets the part family Id |
|  | [PartFamilyName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2a7a6dd3-11ad-6216-c6e0-79c8760c5638.htm) | Gets the part family name |
|  | [PartSizeName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b0a76a38-e4d9-e341-9345-3071a908ec08.htm) | Gets the part size name. |
|  | [PartSubType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bf5ab4bf-da1e-180b-a184-cc7b72f959a9.htm) | Gets the part’s subtype. |
|  | [PartType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/804068fb-1a2b-d9ad-82f7-51274a928efa.htm) | Gets the type of the network park. |
|  | [Position](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3b3edd9a-cd13-00d3-1522-5603e80620c9.htm) | Gets or sets the position of the network part. |
|  | [ProfileViewPartId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1f24149a-c665-8ba1-fc74-35320eeb53f7.htm) | Gets the object id of the part's counterpart in profile views. |
|  | [RefAlignmentId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0e54b686-f10d-15cc-d0fb-f8fd85471c32.htm) | Gets or sets the object id of the alignment which this part references. |
|  | [RefAlignmentName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8ebbab0e-f80c-c726-905d-361d57c5f97a.htm) | Gets the name of the alignment which this part references |
|  | [RefSurfaceId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fef93618-93a2-7130-3a1e-7ba1e66988f4.htm) | Gets or sets the object id of the surface that this part references. |
|  | [RefSurfaceName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/43b8e01b-7916-b2a3-672c-02f02ec63330.htm) | Gets the name of the surface which this part references. |
|  | [RuleSetStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f9bb34c6-3f63-756b-2977-3c77fe170430.htm) | Gets or sets the object id of RuleSetStyle. |
|  | [RuleSetStyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ba567f15-3301-8d6d-e906-a90849967e63.htm) | Gets or sets RuleSetStyle by name. |
|  | [SectionViewPartId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2d32b6ca-c87b-f021-bc39-f4a5db355923.htm) | Gets the object id of the part's counterpart in section views. |
|  | [ShowToolTip](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c92ebb30-3209-0eb4-00f6-5fe43986f900.htm) | Gets or sets whether to show tooltips for the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [Solid3dBody](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c89ab82e-a5eb-e04d-6c95-d9432fbb3c10.htm) | Gets the 3d solid body of the part. |
|  | [StyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8ca3cbb7-8f41-cfb4-e030-d60289478846.htm) | Gets or sets the Entity object's style Id.  (Inherited from [Entity](Entity.md)) |
|  | [StyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b642b40-2d4b-1d6b-ed7d-97cd645ade91.htm) | Gets or sets the Entity object's style name.  (Inherited from [Entity](Entity.md)) |
|  | [SurfaceId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4f37f7ca-a4b7-338d-1861-ba77f00ee84a.htm) | **Obsolete.**  Gets or sets the object id of the surface that this part references. |
|  | [WallThickness](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b25bf5cc-5963-6196-4690-246ede46d48d.htm) | Gets the wall thickness for this structure, measured from the inside edge of the structure to the outside edge of the structure. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [AddToProfileView](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9f876ccd-a13f-a932-f07f-50bb0a4ff3e0.htm) | Draws the part into the specified profile view. |
|  | [AddToSectionView](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b2c25eb8-87b0-3ce8-7be2-ba11208b1353.htm) | Draws the part into the specified section view. |
|  | [ApplyRules](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ec3e3cbd-8ebd-a873-92a7-7caa93cce281.htm) | Applies rules. |
|  | [ComputeFingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cb83fa6b-3ad5-fb58-59d8-b6d75ecc0da9.htm) | Compute FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [GetOverriddenRuleIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/833fdcd2-2c2b-8b8c-ab1c-e9555c7a1c3d.htm) | Gets the overridden Rule ids which this part contains. |
|  | [GetPartSizeId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/94913c42-0eee-bb34-80a4-823a020f07e5.htm) | Gets ObjectId of the [PartSize](../Autodesk.Civil.DatabaseServices.Styles/PartSize.md) that is used to create this part. |
|  | [GetProfileViewsDisplayingMe](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/307afdd4-7ad4-d57f-c273-a0d54d9222fe.htm) | Gets the object id collection of all the profile views in which this part was drawn. |
|  | [GetReferenceInfo](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e00188ee-9ed6-8663-c7f5-cbc64fdc2399.htm) | For Data Shortcut reference entity (IsReferenceObject == true), gets the entity's reference information.  (Inherited from [Entity](Entity.md)) |
|  | [GetSectionViewsDisplayingMe](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b27e196e-dec5-a142-07b3-9600fde90892.htm) | Gets the object id collection of all the section views in which this part was drawn. |
|  | [RemoveFromAllProfileViews](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/89584fed-fed0-c39b-4b62-9e5c56b134f8.htm) | Remove the part from all the profile views in which it is drawn. |
|  | [RemoveFromAllSectionViews](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b795fc16-6900-7df7-39fb-fd33366a46b7.htm) | Removes the part from all the section views in which it is drawn. |
|  | [RemoveFromProfileView](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7dab8abd-b713-0073-46fc-63bb13f072bf.htm) | Remove the part from the specified profile view in which it is drawn. |
|  | [RemoveFromSectionView](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5924a225-3128-ed1f-c36d-83d4560dcf42.htm) | Removes the part from the specified section view in which it is drawn. |
|  | [SwapPartFamilyAndSize](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/72fa5a51-22f1-7d1c-da12-3c68a3aac004.htm) | Swaps the part family and size. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
