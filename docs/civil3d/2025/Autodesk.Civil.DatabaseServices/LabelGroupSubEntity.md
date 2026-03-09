A class that represents individual labels in a label group.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesLabelGroupSubEntity\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public class LabelGroupSubEntity : ICommonLabelOptions,
	ICommonLabel
```

#### VB

```
Public Class LabelGroupSubEntity
	Implements ICommonLabelOptions, ICommonLabel
```

#### C++

```
public ref class LabelGroupSubEntity : ICommonLabelOptions,
	ICommonLabel
```

The LabelGroupSubEntity type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [AllowsAnchorMarker](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b131ca84-ef42-f17e-eafc-ccc0640f6aa3.htm) | Gets a boolean value that specifies whether anchor markers are supported by the label object. |
|  | [AllowsDimensionAnchors](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/3dde7d64-77bc-e3d8-a406-40f3024f71a2.htm) | Gets a boolean value that specifies whether dimension anchors are supported by the label object. |
|  | [AllowsDragging](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/88834c9c-8d8b-fd63-3d91-74e44bba5ad6.htm) | Gets a boolean value that specifies whether the label object can be dragged. |
|  | [AllowsFlipping](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b4340d6f-db16-8019-6a46-84d200f58371.htm) | Gets a boolean value that specifies whether the label object can be flipped. |
|  | [AllowsLeaderAttachment](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/c74e3379-add5-f2ba-887d-bf3c2f4aca38.htm) | Gets a boolean value that specifies whether leader attachment options are supported by the label object. |
|  | [AllowsPinning](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6a232a65-5977-d917-f5c4-c55d90ea6c1b.htm) | Gets a boolean value that specifies whether the label object can be pinned. |
|  | [AllowsReversing](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ed28962e-9c6d-3e7a-b0aa-ad55c12d588a.htm) | Gets a boolean value that specifies whether the label object can be reversed. |
|  | [AnchorInfo](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/0414b536-1202-926f-c77b-db9aecb364ef.htm) | Gets information about the label anchor. |
|  | [AnchorMarkerRotationAngle](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/faf0c4f5-94b7-ce8f-5e95-7a5d5274185b.htm) | Gets or sets the anchor marker rotation angle. |
|  | [AnchorMarkerStyleId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b3f71d38-d91e-4d3c-6d52-ff3327cba143.htm) | Gets or sets the anchor marker style. |
|  | [CanRotate](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/10fa2b97-c501-b6f0-2815-0f11a4b9bffd.htm) | Gets whether the label object can be rotated. |
|  | [DefaultDimensionAnchorOption](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/dfeb3549-7aa3-182e-c2d0-91995e3d9147.htm) | **Obsolete.** |
|  | [DefaultDimensionAnchorValue](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/eeacea58-5c65-e29d-f0c2-f846dc546db5.htm) | **Obsolete.** |
|  | [DimensionAnchorInfo](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/e82f6000-c22b-3367-3506-8b65e2ba8856.htm) | Gets information about the label dimension anchor. |
|  | [DimensionAnchorOption](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/31dce886-ef8a-7e3d-ec84-5f2d4259b266.htm) | Gets or sets the dimension anchor option. |
|  | [DimensionAnchorValue](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/03e5c4c6-14ed-1001-3e5b-3b723ee44720.htm) | Gets or sets the dimension anchor value. |
|  | [Dragged](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/d69d5a03-cfb0-8e3a-ca49-75244a0fe344.htm) | Gets a bool value that specifies whether the label has been dragged. |
|  | [DraggedOffset](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/c6378f66-c751-1be1-c7a4-66d40eb5e901.htm) | Gets or sets the dragged offset on the sub-entity label. |
|  | [Flipped](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/41efbe83-f4c1-f653-faf9-6e6230c5920e.htm) | Gets or sets the flipped state of the label. |
|  | [Index](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/bd1000ea-1477-b8d6-655c-a525a28e863b.htm) | Gets a reference to the LabelGroup instance parent of this object. |
|  | [LabelLocation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/55cc3329-592e-bc6b-8746-059ec055998e.htm) | Gets or sets the label location. |
|  | [LeaderAttachment](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/44c483d6-36ff-b07f-a815-7c975c29afd8.htm) | Gets or sets the leader attachment option. |
|  | [LeaderTailVisibility](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a8925575-6a43-0867-d4b2-3ac9c2b92246.htm) | Gets or sets the leader tail visibility. |
|  | [LeaderVisibility](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/4e88591d-45bd-b221-ca62-f0780dac6c27.htm) | Gets or sets the leader visibility. |
|  | [Parent](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/18c978b9-7142-ac82-c12a-3ff434dec585.htm) | Gets a reference to the LabelGroup instance parent of this object. |
|  | [Pinned](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/e69cb811-eb5f-6de2-a313-4b7f8b4ee3f4.htm) | Gets or sets the pinned state of the label. |
|  | [Reversed](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/52f22744-551d-91a5-006f-68e8461e503c.htm) | Gets or sets the reversed state of the label. |
|  | [RotationAngle](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/3aa49493-f69e-9c7f-6116-234d2950da75.htm) | Gets or sets the rotation angle of the label. |
|  | [RotationType](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/da6c3357-d025-0859-6cef-51d9d3dfea3b.htm) | Gets the rotation type of the label object, indicating whether the rotation is due to being dragged or settings in the label composer, or both. |
|  | [StyleId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1c42c66e-8505-b62a-c0b6-72f8708b93d2.htm) | Gets or sets the label style. |
|  | [Visibility](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/0dd98348-ac67-36bf-c766-e9e6dc910dca.htm) | Gets or sets the entity's visibility. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [ClearAllTextComponentOverrides](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/3833c3f6-140e-cc93-9311-b0acea3a7b93.htm) | Clears all text component overrides in the label. |
|  | [GetReferenceTextTarget](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/dac6ae0d-40c5-66f7-7888-624a5f14fa3a.htm) | Get the ObjectId of civil object which is referred by specified reference text component. |
|  | [GetTextComponentIds](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5e1a1b95-40f8-6920-0451-dc422c6251a1.htm) | Gets a collection of object ids that represent the text components in a label. |
|  | [GetTextComponentJustificationOverride](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f3b88f80-9d01-37b8-f0d1-36bfb4aeaa35.htm) | Get the overriden justification on the specified text component. |
|  | [GetTextComponentOverride](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/fd8a42d4-fce4-4758-8ad6-0d77e778399b.htm) | Get the overriden text on the specified text component. |
|  | [IsTextComponentOverriden](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5352213f-0192-49c8-c9bd-dd09e7ed81d7.htm) | Returns whether the specified text component is overridden. |
|  | [Reset](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1488ca7b-d185-5bb5-f3e7-c11ed33c9402.htm) | Resets the label object to its defaults. |
|  | [ResetLocation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/897d7c3d-2528-b0da-53ba-affc55f2a895.htm) | Resets the location of the label object to its default. |
|  | [ResetProperties](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/4853679e-42f8-5116-e69e-1cb67347ee56.htm) | Resets the properties of the label object to its defaults. |
|  | [SetReferenceTextTarget](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f0317b0e-ee23-cce1-237f-b47ff9c122f9.htm) | Makes the reference text component refer to other civil object. |
|  | [SetTextComponentJustificationOverride](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f5af9fb7-4d6a-d98a-b9e0-0486b2b056ae.htm) | Overrides the justification on the specified text component. |
|  | [SetTextComponentOverride(ObjectId, String)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/af499082-39ee-06da-d7ae-e4d6cfcc9159.htm) | Overrides the text on the specified text component. |
|  | [SetTextComponentOverride(ObjectId, String, TextJustificationType)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/c3c481d3-d5bc-2c1e-658e-f2d970d2d5b9.htm) | Overrides the text and justification on the specified text component. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
