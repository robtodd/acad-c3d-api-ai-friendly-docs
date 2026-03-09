A base class for feature label classes, such as AlignmentCurveLabel.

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
                      [Autodesk.Civil.DatabaseServicesLabel](Label.md)\
                        Autodesk.Civil.DatabaseServicesFeatureLabel\
                          [More](#fullInheritance)\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public abstract class FeatureLabel : Label
```

#### VB

```
Public MustInherit Class FeatureLabel
	Inherits Label
```

#### C++

```
public ref class FeatureLabel abstract : public Label
```

The FeatureLabel type exposes the following members.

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
|  | [AnchorInfo](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b2b734b9-715e-4e65-1e76-cf9cba33d4db.htm) | Gets information about the label anchor.  (Inherited from [Label](Label.md)) |
|  | [AnchorMarkerRotationAngle](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/069e7b2f-2b35-beac-b356-d7d356bda459.htm) | Gets or sets the anchor marker rotation angle.  (Inherited from [Label](Label.md)) |
|  | [AnchorMarkerStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6af79ea4-e670-bfe7-3a78-928f27e88081.htm) | Gets or sets the anchor marker style.  (Inherited from [Label](Label.md)) |
|  | [ApplicableLabelStyleIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/977372f4-f695-cab9-25e9-ad22a37d4568.htm) | Gets the collection of label styles associated with the label(s).  (Inherited from [LabelBase](LabelBase.md)) |
|  | [Application](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6c8eb140-7eee-7c6f-e283-52289fa12db1.htm) | Gets the Application. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [AutoStagger](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/265019db-55fd-0d0f-a199-c25d8b60caf1.htm) | Gets or sets the auto stagger type on the label object.  (Inherited from [LabelBase](LabelBase.md)) |
|  | [CanRotate](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fbddc145-bf53-8089-4d9f-bbebb42cfa0b.htm) | Gets whether the label object can be rotated.  (Inherited from [Label](Label.md)) |
|  | [DefaultDimensionAnchorOption](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e22d7a8b-61ef-499f-1bd8-b5af2ae17410.htm) | **Obsolete.**  (Inherited from [LabelBase](LabelBase.md)) |
|  | [DefaultDimensionAnchorValue](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a64cad10-5545-2dd3-67c7-cdbc32c6df59.htm) | **Obsolete.**  (Inherited from [LabelBase](LabelBase.md)) |
|  | [Description](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/751d9a84-e54f-fe00-8ed3-fcd5e0a052f1.htm) | Gets or sets the Entity object's description.  (Inherited from [Entity](Entity.md)) |
|  | [DimensionAnchorInfo](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d9a180f5-a42a-4960-90a3-e587d02afd37.htm) | Gets information about the label dimension anchor.  (Inherited from [Label](Label.md)) |
|  | [DimensionAnchorOption](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3cbfd952-5b5f-7ea1-f94c-5a34d8460206.htm) | Gets information about the label dimension anchor.  (Inherited from [Label](Label.md)) |
|  | [DimensionAnchorValue](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fbfefae1-94cb-660e-d356-24b59d565a8e.htm) | Gets or sets the dimension anchor value.  (Inherited from [Label](Label.md)) |
|  | [DisplayName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2629052f-fc61-f600-baa0-f5bc5ba3e4c7.htm) | Gets the Entity object's display name.  (Inherited from [Entity](Entity.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/af463576-0cf6-322d-27b6-7eb56f9e669f.htm) | Gets the Document. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [Dragged](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/02b99712-a296-0dce-1008-a0a75c718a8d.htm) | Gets a bool value that specifies whether the label has been dragged.  (Inherited from [Label](Label.md)) |
|  | [DraggedOffset](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9301805b-0733-b82a-fd02-51e9b164c165.htm) | Gets or sets the dragged offset on the sub-entity label.  (Inherited from [Label](Label.md)) |
|  | [FeatureId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e63b8728-c822-239e-3b68-e095626845be.htm) | Gets the ObjectId of the feature being labeled by the label object.  (Inherited from [LabelBase](LabelBase.md)) |
|  | [FingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ae0e32a3-5a2e-2e79-5ea4-0fb99e170476.htm) | Gets or sets FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [Flipped](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b7959ea3-91f8-ff91-598a-73cdb5ce1651.htm) | Gets or sets the flipped state of the label.  (Inherited from [Label](Label.md)) |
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
|  | [LabelLocation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c21cf97b-aee1-0047-3399-b376796bfbfd.htm) | Gets or sets the label location.  (Inherited from [Label](Label.md)) |
|  | [LeaderAttachment](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/de678a8e-0c03-7c38-2c7b-0886e18af84a.htm) | Gets or sets the leader attachment option.  (Inherited from [Label](Label.md)) |
|  | [LeaderTailVisibility](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b0413145-2bf2-63d0-1e9d-28b6c814e973.htm) | Gets or sets the leader tail visibility.  (Inherited from [Label](Label.md)) |
|  | [LeaderVisibility](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8d4029e8-4083-f68c-b5a4-9a82a4add9c8.htm) | Gets or sets the leader visibility.  (Inherited from [Label](Label.md)) |
|  | [Mask](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/301452de-bc3e-c088-6d00-e7baa29bbd00.htm) | Gets or sets the mask type.  (Inherited from [LabelBase](LabelBase.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/124ec750-1b7b-7c09-e65d-5967901a0606.htm) | Gets or sets the Entity object's name.  (Inherited from [Entity](Entity.md)) |
|  | [Pinned](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5a5bc55b-d2d8-69da-6210-c2b5fe6dce08.htm) | Gets or sets the pinned state of the label.  (Inherited from [Label](Label.md)) |
|  | [Reversed](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/acb539e2-726e-2d37-a067-a9cbee02f5fe.htm) | Gets or sets the reversed state of the label.  (Inherited from [Label](Label.md)) |
|  | [RotationAngle](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/47cffd9f-6800-99b6-494e-bbfd9fab86b2.htm) | Gets or sets the rotation angle of the label.  (Inherited from [Label](Label.md)) |
|  | [RotationType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/59542bbf-8087-9b68-afc3-dfb021aedf8f.htm) | Gets the rotation type of the label object, indicating whether the rotation is due to being dragged or settings in the label composer, or both.  (Inherited from [LabelBase](LabelBase.md)) |
|  | [ShowToolTip](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c92ebb30-3209-0eb4-00f6-5fe43986f900.htm) | Gets or sets whether to show tooltips for the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [StyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/69ab01c3-de50-276d-1e07-1e9affbacbec.htm) | Gets or sets the Entity object's style Id.  (Inherited from [Label](Label.md)) |
|  | [StyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9e19a35d-0d7f-fe92-4886-8366bc2d7c15.htm) | Gets or sets the label style name.  (Inherited from [Label](Label.md)) |
|  | [ViewId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/daacc512-82c5-8599-3010-a891ac7548dd.htm) | Gets the ObjectId of the view where the label exists.  (Inherited from [LabelBase](LabelBase.md)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [ClearAllTextComponentOverrides](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4a3f033f-1bd6-93f6-023f-612d9fa55843.htm) | Clears all text component overrides in the label.  (Inherited from [Label](Label.md)) |
|  | [ComputeFingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cb83fa6b-3ad5-fb58-59d8-b6d75ecc0da9.htm) | Compute FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [GetReferenceInfo](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e00188ee-9ed6-8663-c7f5-cbc64fdc2399.htm) | For Data Shortcut reference entity (IsReferenceObject == true), gets the entity's reference information.  (Inherited from [Entity](Entity.md)) |
|  | [GetReferenceTextTarget](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6480ae43-e7e0-1545-4426-cb06c36ce3ba.htm) | Get the ObjectId of civil object which is referred by specified reference text component.  (Inherited from [Label](Label.md)) |
|  | [GetTextComponentIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2d8b87b8-7725-df26-3b31-7fea4f051df3.htm) | Gets a collection of object ids that represent the text components in a label.  (Inherited from [Label](Label.md)) |
|  | [GetTextComponentJustificationOverride](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/da54158b-5450-37bd-2109-60db5d80eee5.htm) | Get the overriden justification on the specified text component.  (Inherited from [Label](Label.md)) |
|  | [GetTextComponentOverride](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ea39c488-1cfd-a85a-7167-238171926848.htm) | Get the overriden text on the specified text component.  (Inherited from [Label](Label.md)) |
|  | [IsTextComponentOverriden](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/46b618a3-1573-56e0-8bf8-6e950629c612.htm) | Returns whether the specified text component is overridden.  (Inherited from [Label](Label.md)) |
|  | [Reset](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/87d7b247-52b3-8ac9-4d49-e8706476f9a6.htm) | Resets the label object to its defaults.  (Inherited from [Label](Label.md)) |
|  | [ResetLocation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3a6bff59-5a21-dce9-a26a-e97fd2053275.htm) | Resets the location of the label object to its default.  (Inherited from [Label](Label.md)) |
|  | [ResetProperties](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/dc5a90dd-9963-3a7a-cca0-284e40d2e882.htm) | Resets the properties of the label object to its defaults.  (Inherited from [Label](Label.md)) |
|  | [SetReferenceTextTarget](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2284c431-b902-e9de-0a92-d07ba9c6bd5f.htm) | Makes the reference text component refer to other civil object.  (Inherited from [Label](Label.md)) |
|  | [SetTextComponentJustificationOverride](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a93abfd1-3711-a0cf-0ce4-fa122070bd03.htm) | Overrides the justification on the specified text component.  (Inherited from [Label](Label.md)) |
|  | [SetTextComponentOverride(ObjectId, String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1ce3e182-ed19-97ff-1333-697d806d82de.htm) | Overrides the text on the specified text component.  (Inherited from [Label](Label.md)) |
|  | [SetTextComponentOverride(ObjectId, String, TextJustificationType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d8e0ad8f-dd3e-5c0b-61e6-49827cdd40da.htm) | Overrides the text and justification on the specified text component.  (Inherited from [Label](Label.md)) |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)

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
                      [Autodesk.Civil.DatabaseServicesLabel](Label.md)\
                        Autodesk.Civil.DatabaseServicesFeatureLabel\
                          [Autodesk.Civil.DatabaseServicesAlignmentCurveLabel](AlignmentCurveLabel.md)\
                          [Autodesk.Civil.DatabaseServicesAlignmentIndexedPILabel](AlignmentIndexedPILabel.md)\
                          [Autodesk.Civil.DatabaseServicesAlignmentPILabel](AlignmentPILabel.md)\
                          [Autodesk.Civil.DatabaseServicesAlignmentSpiralLabel](AlignmentSpiralLabel.md)\
                          [Autodesk.Civil.DatabaseServicesAlignmentTangentLabel](AlignmentTangentLabel.md)\
                          [Autodesk.Civil.DatabaseServicesCatchmentLabel](CatchmentLabel.md)\
                          [Autodesk.Civil.DatabaseServicesFlowSegmentLabel](FlowSegmentLabel.md)\
                          [Autodesk.Civil.DatabaseServicesIntersectionLocationLabel](IntersectionLocationLabel.md)\
                          [Autodesk.Civil.DatabaseServicesParcelAreaLabel](ParcelAreaLabel.md)\
                          [Autodesk.Civil.DatabaseServicesPartProfileLabel](PartProfileLabel.md)\
                          [Autodesk.Civil.DatabaseServicesPartSectionLabel](PartSectionLabel.md)\
                          [Autodesk.Civil.DatabaseServicesPipeLabel](PipeLabel.md)\
                          [Autodesk.Civil.DatabaseServicesPressureAppurtenanceLabel](PressureAppurtenanceLabel.md)\
                          [Autodesk.Civil.DatabaseServicesPressureFittingLabel](PressureFittingLabel.md)\
                          [Autodesk.Civil.DatabaseServicesPressurePartProfileLabel](PressurePartProfileLabel.md)\
                          [Autodesk.Civil.DatabaseServicesPressurePartSectionLabel](PressurePartSectionLabel.md)\
                          [Autodesk.Civil.DatabaseServicesPressurePipeLabel](PressurePipeLabel.md)\
                          [Autodesk.Civil.DatabaseServicesProfileProjectionLabel](ProfileProjectionLabel.md)\
                          [Autodesk.Civil.DatabaseServicesProfileViewDepthLabel](ProfileViewDepthLabel.md)\
                          [Autodesk.Civil.DatabaseServicesSectionProjectionLabel](SectionProjectionLabel.md)\
                          [Autodesk.Civil.DatabaseServicesSectionViewDepthLabel](SectionViewDepthLabel.md)\
                          [Autodesk.Civil.DatabaseServicesSectionViewOffsetElevationLabel](SectionViewOffsetElevationLabel.md)\
                          [Autodesk.Civil.DatabaseServicesSpanningPipeLabel](SpanningPipeLabel.md)\
                          [Autodesk.Civil.DatabaseServicesSpanningPipeProfileLabel](SpanningPipeProfileLabel.md)\
                          [Autodesk.Civil.DatabaseServicesStationElevationLabel](StationElevationLabel.md)\
                          [Autodesk.Civil.DatabaseServicesStationOffsetLabel](StationOffsetLabel.md)\
                          [Autodesk.Civil.DatabaseServicesStructureLabel](StructureLabel.md)\
                          [Autodesk.Civil.DatabaseServicesSurfaceElevationLabel](SurfaceElevationLabel.md)\
                          [Autodesk.Civil.DatabaseServicesSurfaceSlopeLabel](SurfaceSlopeLabel.md)\
