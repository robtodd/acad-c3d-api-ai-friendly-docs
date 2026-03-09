This class represents a section minor offset label group.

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
                          [Autodesk.Civil.DatabaseServicesSectionLabelGroup](SectionLabelGroup.md)\
                            [Autodesk.Civil.DatabaseServicesSectionOffsetLabelGroup](SectionOffsetLabelGroup.md)\
                              Autodesk.Civil.DatabaseServicesSectionMinorOffsetLabelGroup\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public class SectionMinorOffsetLabelGroup : SectionOffsetLabelGroup
```

#### VB

```
Public Class SectionMinorOffsetLabelGroup
	Inherits SectionOffsetLabelGroup
```

#### C++

```
public ref class SectionMinorOffsetLabelGroup : public SectionOffsetLabelGroup
```

The SectionMinorOffsetLabelGroup type exposes the following members.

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
|  | [Increment](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bc5b6532-6d7e-7c9a-07ee-19e84618048d.htm) | Gets or sets the increment at which to insert major offset labels.  (Inherited from [SectionOffsetLabelGroup](SectionOffsetLabelGroup.md)) |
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
|  | [MajorOffsetLabelGroupId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/29732e29-f71c-2345-d05a-da10952ceb90.htm) | Gets or sets the ObjectId of the major offset label group. |
|  | [Mask](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/301452de-bc3e-c088-6d00-e7baa29bbd00.htm) | Gets or sets the mask type.  (Inherited from [LabelBase](LabelBase.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/124ec750-1b7b-7c09-e65d-5967901a0606.htm) | Gets or sets the Entity object's name.  (Inherited from [Entity](Entity.md)) |
|  | [RangeEnd](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9074fb4f-d1a4-0d2e-7eb8-0042ad247c80.htm) | (Overrides [SectionLabelGroupRangeEnd](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2b5142fe-8cd1-e7fc-0711-212e987e3899.htm)) |
|  | [RangeEndFromFeature](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a4b95b64-f034-069d-a489-8eb552acfc29.htm) | (Overrides [SectionLabelGroupRangeEndFromFeature](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/34360f70-e8ea-aa6e-0bf5-481ecedd6856.htm)) |
|  | [RangeStart](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9cb107b0-3611-866d-84e6-2f12bb60eb86.htm) | (Overrides [SectionLabelGroupRangeStart](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5a864a0a-59d0-3d68-aa86-be9435e320d3.htm)) |
|  | [RangeStartFromFeature](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a689ecd4-1f0b-c725-5ee3-3393d4878d0a.htm) | (Overrides [SectionLabelGroupRangeStartFromFeature](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/56acd80c-179f-59cd-1b9c-67aa3951d39e.htm)) |
|  | [RotationType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/59542bbf-8087-9b68-afc3-dfb021aedf8f.htm) | Gets the rotation type of the label object, indicating whether the rotation is due to being dragged or settings in the label composer, or both.  (Inherited from [LabelBase](LabelBase.md)) |
|  | [ShowToolTip](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c92ebb30-3209-0eb4-00f6-5fe43986f900.htm) | Gets or sets whether to show tooltips for the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [StaggerLineHeight1](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c7f2c483-eb75-1e55-3bca-410fac049b6c.htm) | Gets or sets the height of the first label stagger line.  (Inherited from [SectionOffsetLabelGroup](SectionOffsetLabelGroup.md)) |
|  | [StaggerLineHeight2](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6effdd18-d48d-aa2f-7d6d-af6f62beabc8.htm) | Gets or sets the height of the second label stagger line.  (Inherited from [SectionOffsetLabelGroup](SectionOffsetLabelGroup.md)) |
|  | [StyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/82cc1b49-d0c2-b878-34fb-96ea86d49393.htm) | Gets or sets the label group's style Id.  (Inherited from [LabelGroup](LabelGroup.md)) |
|  | [StyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f6a0204d-100a-3836-ad8d-7723d2bd3533.htm) | Gets or sets the label style name.  (Inherited from [LabelGroup](LabelGroup.md)) |
|  | [SubEntities](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c48760b9-edc4-8078-d871-61b2bcfd3082.htm) | Gets the number of sub-entity labels managed by this group label.  (Inherited from [LabelGroup](LabelGroup.md)) |
|  | [SubEntityCount](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c3c1c73d-eded-492c-880f-083275094525.htm) | Gets the number of sub-entity labels managed by this group label.  (Inherited from [LabelGroup](LabelGroup.md)) |
|  | [ViewId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/daacc512-82c5-8599-3010-a891ac7548dd.htm) | Gets the ObjectId of the view where the label exists.  (Inherited from [LabelBase](LabelBase.md)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [ComputeFingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cb83fa6b-3ad5-fb58-59d8-b6d75ecc0da9.htm) | Compute FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [Create(ObjectId, Double)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f89b8c22-936e-e6ff-4290-6771b3101dc9.htm) | Creates a new instance of SectionMinorOffsetLabelGroup on the specified SectionOffsetLabelGroup with the default label style. |
|  | [Create(ObjectId, Double, ObjectId)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2de660a6-89fe-47c2-aa43-baf3b4762aa4.htm) | Creates a new instance of a SectionMinorOffsetLabelGroup on the specified SectionOffsetLabelGroup with the specified label style. |
|  | [GetAt](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f7855c6c-13bf-2b12-a9be-119267ad1acd.htm) | Gets one LabelGroupSubEntity from label group according the index.  (Inherited from [LabelGroup](LabelGroup.md)) |
|  | [GetAvailableLabelGroupIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9196aa48-3976-04aa-78d6-0da5c79a8193.htm) | Returns an ObjectIdCollection of all the available SectionOffsetMinorLabelGroup objects on the Section in the specified SectionView. |
|  | [GetReferenceInfo](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e00188ee-9ed6-8663-c7f5-cbc64fdc2399.htm) | For Data Shortcut reference entity (IsReferenceObject == true), gets the entity's reference information.  (Inherited from [Entity](Entity.md)) |
|  | [ResetAllSubCommonLabelLocations](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/80fbd65a-d268-d8a4-fe46-376446bf939a.htm) | Resets the location of all the sub-entity labels to their defaults.  (Inherited from [LabelGroup](LabelGroup.md)) |
|  | [ResetAllSubCommonLabelProperties](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/111e4a4a-d542-c38f-d3d0-e67502069947.htm) | Resets the properties of all the sub-entity labels to their defaults.  (Inherited from [LabelGroup](LabelGroup.md)) |
|  | [ResetAllSubCommonLabels](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/faf908c7-5596-25cc-0dde-dd56f2ac0971.htm) | Resets all the sub-entity labels (properties and location).  (Inherited from [LabelGroup](LabelGroup.md)) |
|  | [SetRange](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e7de0159-dc34-573d-db7f-23350d8bf6b6.htm) | Sets both range parameters (start and end) at once.  (Inherited from [AutoFeatureLabelGroup](AutoFeatureLabelGroup.md)) |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
