The interface ICommonLabel declares properties and methods common to all classes representing labels.

\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public interface ICommonLabel
```

#### VB

```
Public Interface ICommonLabel
```

#### C++

```
public interface class ICommonLabel
```

The ICommonLabel type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [AnchorInfo](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/207ecfb8-3286-d79e-9617-fc3d2e349316.htm) | Gets information about the label anchor. |
|  | [AnchorMarkerRotationAngle](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/24e5b32c-def0-d332-40b8-524a8c9b9b1d.htm) | Gets or sets the anchor marker rotation angle. |
|  | [AnchorMarkerStyleId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/822a0c64-fd10-11c4-4fd1-87e03988c994.htm) | Gets or sets the anchor marker style. |
|  | [CanRotate](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/7360e400-4ce9-1013-10ee-4571a3f3fc20.htm) | Gets whether the label object can be rotated. |
|  | [DimensionAnchorInfo](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/3f545b08-37d6-3e56-2252-b527494cca55.htm) | Gets information about the label dimension anchor. |
|  | [DimensionAnchorOption](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/51953cc7-1b2a-8c6d-6af3-7f4d8587900b.htm) | Gets or sets the dimension anchor option. |
|  | [DimensionAnchorValue](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/df853a4a-2602-61bd-d84f-58569e711440.htm) | Gets or sets the dimension anchor value. |
|  | [Dragged](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b764edb8-77e6-08d4-27fc-f73526d4e2b1.htm) | Gets a bool value that specifies whether the label has been dragged. |
|  | [DraggedOffset](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/3dd3b178-cf1b-8480-16ea-835af792b51e.htm) | Gets or sets the dragged offset on the sub-entity label. |
|  | [Flipped](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/cfd4c788-9353-742c-bb9d-c516e267a685.htm) | Gets or sets the flipped state of the label. |
|  | [LeaderAttachment](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a3a2fbaf-c96e-21bd-05f5-373bf46f383e.htm) | Gets or sets the leader attachment option. |
|  | [LeaderTailVisibility](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/53969dda-18e8-b613-8828-530ad1f032bf.htm) | Gets or sets the leader tail visibility. |
|  | [LeaderVisibility](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/afe04816-b5dd-2279-3b4b-73044ea488ce.htm) | Gets or sets the leader visibility. |
|  | [Pinned](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/af29a336-6114-013b-dd32-8c4921489490.htm) | Gets or sets the pinned state of the label. |
|  | [Reversed](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/11065813-1398-f945-b051-bd407224a924.htm) | Gets or sets the reversed state of the label. |
|  | [RotationAngle](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/febb5d93-afa3-88fc-9fd2-a3c825439491.htm) | Gets or sets the rotation angle of the label. |
|  | [StyleId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/85d71fdb-c260-c887-20bf-7d068b45872a.htm) | Gets or sets the label style id. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [ClearAllTextComponentOverrides](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/663026f7-055f-c4de-49b5-bfa8b2fbb936.htm) | Clears all text component overrides in the label. |
|  | [GetReferenceTextTarget](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/afcb6229-deb6-b670-f04a-15d7e86d641e.htm) | Get the ObjectId of civil object which is referred by specified reference text component. |
|  | [GetTextComponentIds](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/545d4b3c-6d3c-8dc0-6af0-a2e994808bc7.htm) | Gets a collection of object ids that represent the text components in a label. |
|  | [GetTextComponentJustificationOverride](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2b3f6f51-3ca6-63f9-07b1-b360afae0ee3.htm) | Get the overriden justification on the specified text component. |
|  | [GetTextComponentOverride](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/30f09e1b-3d60-8038-51a7-bde4c2e9cb6a.htm) | Get the overriden text on the specified text component. |
|  | [IsTextComponentOverriden](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/edd624f4-24d1-2fad-c56d-5a6d3dec7ba9.htm) | Returns whether the specified text component is overridden. |
|  | [Reset](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/8f098b1b-65b6-a062-c225-4d52421dfd81.htm) | Resets the label object to its defaults. |
|  | [ResetLocation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/efca6730-c2e3-099d-b040-8de6ef4eddd4.htm) | Resets the location of the label object to its default. |
|  | [ResetProperties](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/133ac97b-cbfe-c653-020e-721edf127544.htm) | Resets the properties of the label object to its defaults. |
|  | [SetReferenceTextTarget](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/8b41729e-1478-a23b-98e8-bfec10aa08ea.htm) | Makes the reference text component refer to other civil object. |
|  | [SetTextComponentJustificationOverride](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a4f4ef48-9aff-7917-1da8-f9b502d14813.htm) | Overrides the justification on the specified text component. |
|  | [SetTextComponentOverride(ObjectId, String)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/8cbd7765-ca6e-c00b-6a0e-329b85f20dde.htm) | Overrides the text on the specified text component. |
|  | [SetTextComponentOverride(ObjectId, String, TextJustificationType)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/9d4e381f-1bf1-e4f9-da9d-089b93d51729.htm) | Overrides the text and justification on the specified text component. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
