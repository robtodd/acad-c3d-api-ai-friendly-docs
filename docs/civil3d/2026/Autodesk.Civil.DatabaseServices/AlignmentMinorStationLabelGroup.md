This class represents an alignment minor station label group.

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
                    [Autodesk.Civil.DatabaseServicesLabelBase](LabelBase.md)\
                      [Autodesk.Civil.DatabaseServicesLabelGroup](LabelGroup.md)\
                        [Autodesk.Civil.DatabaseServicesAutoFeatureLabelGroup](AutoFeatureLabelGroup.md)\
                          [Autodesk.Civil.DatabaseServicesAlignmentLabelGroup](AlignmentLabelGroup.md)\
                            [Autodesk.Civil.DatabaseServicesAlignmentStationLabelGroup](AlignmentStationLabelGroup.md)\
                              Autodesk.Civil.DatabaseServicesAlignmentMinorStationLabelGroup\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public class AlignmentMinorStationLabelGroup : AlignmentStationLabelGroup
```

#### VB

```
Public Class AlignmentMinorStationLabelGroup
	Inherits AlignmentStationLabelGroup
```

#### C++

```
public ref class AlignmentMinorStationLabelGroup : public AlignmentStationLabelGroup
```

The AlignmentMinorStationLabelGroup type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [AllowsAnchorMarker](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a20065be-28ba-6d8f-6817-7b0d9511e6ee.htm) | Gets a boolean value that specifies whether anchor markers are supported by the label object.  (Inherited from [LabelBase](LabelBase.md)) |
|  | [AllowsDimensionAnchors](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4c6acfe0-59d3-4167-e7d8-c32b2443bcda.htm) | Gets a boolean value that specifies whether dimension anchors are supported by the label object.  (Inherited from [LabelBase](LabelBase.md)) |
|  | [AllowsDragging](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/85f2572f-3ced-0cec-177e-1d0d6214dcb4.htm) | Gets a boolean value that specifies whether the label object can be dragged.  (Inherited from [LabelBase](LabelBase.md)) |
|  | [AllowsFlipping](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1bdf637c-b15b-5331-db7f-c40aacca9f11.htm) | Gets a boolean value that specifies whether the label object can be flipped.  (Inherited from [LabelBase](LabelBase.md)) |
|  | [AllowsLeaderAttachment](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f4e7055c-0e9c-0ac9-1e6c-e51133fda78f.htm) | Gets a boolean value that specifies whether leader attachment options are supported by the label object.  (Inherited from [LabelBase](LabelBase.md)) |
|  | [AllowsPinning](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2b53078d-42c8-d476-e2fe-7df0ca4796b8.htm) | Gets a boolean value that specifies whether the label object can be pinned.  (Inherited from [LabelBase](LabelBase.md)) |
|  | [AllowsReversing](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f5d6d08e-1895-6733-08f8-2c0c2b614144.htm) | Gets a boolean value that specifies whether the label object can be reversed.  (Inherited from [LabelBase](LabelBase.md)) |
|  | [ApplicableLabelStyleIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/977372f4-f695-cab9-25e9-ad22a37d4568.htm) | Gets the collection of label styles associated with the label(s).  (Inherited from [LabelBase](LabelBase.md)) |
|  | [Application](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6c8eb140-7eee-7c6f-e283-52289fa12db1.htm) | Gets the Application. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [AutoStagger](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/265019db-55fd-0d0f-a199-c25d8b60caf1.htm) | Gets or sets the auto stagger type on the label object.  (Inherited from [LabelBase](LabelBase.md)) |
|  | [DefaultDimensionAnchorOption](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e704fc3a-1a3b-0b24-a491-dae11e624e4a.htm) | Gets or sets the default dimension anchor option.  (Inherited from [LabelGroup](LabelGroup.md)) |
|  | [DefaultDimensionAnchorValue](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c0611a81-b5d3-7f71-f26d-08cd43655696.htm) | Gets or sets the default dimension anchor value.  (Inherited from [LabelGroup](LabelGroup.md)) |
|  | [Description](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/751d9a84-e54f-fe00-8ed3-fcd5e0a052f1.htm) | Gets or sets the Entity object's description.  (Inherited from [Entity](Entity.md)) |
|  | [DisplayName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2629052f-fc61-f600-baa0-f5bc5ba3e4c7.htm) | Gets the Entity object's display name.  (Inherited from [Entity](Entity.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/af463576-0cf6-322d-27b6-7eb56f9e669f.htm) | Gets the Document. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [FeatureId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e63b8728-c822-239e-3b68-e095626845be.htm) | Gets the ObjectId of the feature being labeled by the label object.  (Inherited from [LabelBase](LabelBase.md)) |
|  | [FingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ae0e32a3-5a2e-2e79-5ea4-0fb99e170476.htm) | Gets or sets FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [FolderId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b239e15-c3a2-eda5-2a3a-5c9c40d54078.htm) | Gets the folder ObjectId of the Entity Returns ObjectId::Null if the Entity is located in root folder  (Inherited from [Entity](Entity.md)) |
|  | [Increment](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8342e716-1702-3e28-4e41-fcf52d13c8f1.htm) | Gets or sets the increment at which to insert major and minor station labels.  (Inherited from [AlignmentStationLabelGroup](AlignmentStationLabelGroup.md)) |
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
|  | [MajorStationLabelGroup](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ed74aa1e-4a00-2625-061c-6a9b8baba308.htm) | Gets or Sets the major station label group. |
|  | [Mask](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/301452de-bc3e-c088-6d00-e7baa29bbd00.htm) | Gets or sets the mask type.  (Inherited from [LabelBase](LabelBase.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/124ec750-1b7b-7c09-e65d-5967901a0606.htm) | Gets or sets the Entity object's name.  (Inherited from [Entity](Entity.md)) |
|  | [RangeEnd](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c98e174f-3b61-154c-25a1-bfa2bb402d61.htm) | Sets the end station.  (Overrides [AlignmentStationLabelGroupRangeEnd](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b30ae060-357f-8c6a-ee25-41b9577fa2e1.htm)) |
|  | [RangeEndFromFeature](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b7fbdd18-5f4e-1dc5-16d9-b0882a83dbdc.htm) | Gets or sets whether the range ends at the same value where the feature ends.  (Overrides [AutoFeatureLabelGroupRangeEndFromFeature](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/886fabb7-b2c5-acbe-ec40-c0a66dccabda.htm)) |
|  | [RangeStart](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cee767f1-4669-69fc-5c6b-abe4ab5779e9.htm) | Sets the start station.  (Overrides [AlignmentStationLabelGroupRangeStart](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f2a128b5-b080-dcdf-27eb-c82843838a5c.htm)) |
|  | [RangeStartFromFeature](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/92af6107-4bf4-30db-bb6c-4bcd68c7412e.htm) | Gets or sets whether the range starts at the same value where the feature starts.  (Overrides [AutoFeatureLabelGroupRangeStartFromFeature](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c54f0e7f-1897-c392-ae0c-2edf50e87648.htm)) |
|  | [RotationType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/59542bbf-8087-9b68-afc3-dfb021aedf8f.htm) | Gets the rotation type of the label object, indicating whether the rotation is due to being dragged or settings in the label composer, or both.  (Inherited from [LabelBase](LabelBase.md)) |
|  | [ShowToolTip](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c92ebb30-3209-0eb4-00f6-5fe43986f900.htm) | Gets or sets whether to show tooltips for the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [StyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/82cc1b49-d0c2-b878-34fb-96ea86d49393.htm) | Gets or sets the label group's style Id.  (Inherited from [LabelGroup](LabelGroup.md)) |
|  | [StyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f6a0204d-100a-3836-ad8d-7723d2bd3533.htm) | Gets or sets the label style name.  (Inherited from [LabelGroup](LabelGroup.md)) |
|  | [SubEntities](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c48760b9-edc4-8078-d871-61b2bcfd3082.htm) | Gets the number of sub-entity labels managed by this group label.  (Inherited from [LabelGroup](LabelGroup.md)) |
|  | [SubEntityCount](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c3c1c73d-eded-492c-880f-083275094525.htm) | Gets the number of sub-entity labels managed by this group label.  (Inherited from [LabelGroup](LabelGroup.md)) |
|  | [ViewId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/daacc512-82c5-8599-3010-a891ac7548dd.htm) | Gets the ObjectId of the view where the label exists.  (Inherited from [LabelBase](LabelBase.md)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [ComputeFingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cb83fa6b-3ad5-fb58-59d8-b6d75ecc0da9.htm) | Compute FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [Create](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3405752f-8240-0c3f-5d1d-a1945d2f79ee.htm) | Creates a new instance of an AlignmentMinorStationLabelGroup on an alignment entity with the specified label style. |
|  | [GetAt](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f7855c6c-13bf-2b12-a9be-119267ad1acd.htm) | Gets one LabelGroupSubEntity from label group according the index.  (Inherited from [LabelGroup](LabelGroup.md)) |
|  | [GetAvailableLabelGroupIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d801d696-6bfc-6aa7-30e1-e827050d1fbd.htm) | Returns an ObjectIdCollection of all AlignmentMinorStationLabelGroup objects on the Alignment. |
|  | [GetAvailableLabelGroups](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a13bc74a-5630-fbe8-fc18-ae68bbe4fbe6.htm) | **Obsolete.**  Returns an ObjectId collection of AlignmentMinorStationLabelGroup objects on the alignment. |
|  | [GetReferenceInfo](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e00188ee-9ed6-8663-c7f5-cbc64fdc2399.htm) | For Data Shortcut reference entity (IsReferenceObject == true), gets the entity's reference information.  (Inherited from [Entity](Entity.md)) |
|  | [ResetAllSubCommonLabelLocations](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/80fbd65a-d268-d8a4-fe46-376446bf939a.htm) | Resets the location of all the sub-entity labels to their defaults.  (Inherited from [LabelGroup](LabelGroup.md)) |
|  | [ResetAllSubCommonLabelProperties](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/111e4a4a-d542-c38f-d3d0-e67502069947.htm) | Resets the properties of all the sub-entity labels to their defaults.  (Inherited from [LabelGroup](LabelGroup.md)) |
|  | [ResetAllSubCommonLabels](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/faf908c7-5596-25cc-0dde-dd56f2ac0971.htm) | Resets all the sub-entity labels (properties and location).  (Inherited from [LabelGroup](LabelGroup.md)) |
|  | [SetRange](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/20abadb6-3b04-ad44-7e9d-0d1ccddee025.htm) | Sets both range parameters (start and end) at once.  (Overrides [AutoFeatureLabelGroupSetRange(Double, Double)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e7de0159-dc34-573d-db7f-23350d8bf6b6.htm)) |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
