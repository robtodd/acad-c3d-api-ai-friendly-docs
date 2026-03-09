Encapsulates a COGO point object and associated information.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            Entity\
              Autodesk.Civil.DatabaseServicesCogoPoint\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class CogoPoint : Entity
```

#### VB

```
Public NotInheritable Class CogoPoint
	Inherits Entity
```

#### C++

```
public ref class CogoPoint sealed : public Entity
```

The CogoPoint type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Convergence](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6eba81d4-e1fe-5c4f-3de5-a152a98bbc60.htm) | Gets the convergence value of a point, relative to the coordinate zone and the transformation settings specified for the drawing. |
|  | [DescriptionFormat](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/04e2a956-5a0e-8000-6427-9c7c6908501e.htm) | Gets or sets the description format string for the point. |
|  | [Easting](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8996caa4-d51b-bf47-e734-874c1547e025.htm) | Gets or sets a local easting value for the point. |
|  | [Elevation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0635e649-71aa-e1b3-06e9-512ec59d0b57.htm) | Gets or sets an elevation for the CogoPoint. |
|  | [ElevationOverride](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c7922f77-6176-dc5e-a1a2-6b7e74d0dc83.htm) | Gets an elevation for the CogoPoint. This property is applied the override settings in the point's primary PointGroup. |
|  | [FullDescription](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f0265e29-66fa-6aec-c6e4-d01596e6979a.htm) | Gets an expanded description determined by a description key match. |
|  | [FullDescriptionOverride](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/dd840504-49e4-c0ac-3b04-06433c00d3d6.htm) | Gets an expanded description determined by a description key match. This property is applied to the override settings in the point's primary PointGroup. |
|  | [GridEasting](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7944192c-3b3b-6548-6121-e6e1697b2bec.htm) | Gets or sets the calculated grid easting value for the point, relative to the coordinate zone and the transformation settings specified for the drawing. |
|  | [GridNorthing](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e9df85e7-3b03-8d83-fb6b-52d1d49254da.htm) | Gets or sets the calculated grid northing value for the point, relative to the coordinate zone and the transformation settings specified for the drawing. |
|  | [IsCheckedOut](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a75fe53c-f94f-e460-c079-7e70c62970a5.htm) | Gets whether the CogoPoint has been checked out. |
|  | [IsLabelDragged](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3ab188b1-fd04-49dc-880f-24e2cd8e20aa.htm) | Gets the dragged state of the CogoPoint label. |
|  | [IsLabelPinned](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/86ab1901-7c17-0f80-df29-9f67e443c7ab.htm) | Gets or sets the pinned state of the CogoPoint label. |
|  | [IsLabelVisible](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bb1cf201-e247-168d-fd51-d708f9948a9c.htm) | Gets or sets whether the label of the CogoPoint is visible. |
|  | [IsLocked](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6c452eaa-e344-adc4-694d-a24269671d33.htm) | Gets or sets whether the CogoPoint is locked. |
|  | [IsMovable](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6a276cbc-a09e-b318-6f27-545f78adff16.htm) | Indicates whether this CogoPoint is movable. |
|  | [IsProjectPoint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/caf344ef-701f-edac-5ecb-8acaf2e56f28.htm) | Gets whether the CogoPoint is a project point. |
|  | [IsSurveyPoint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b78ca897-79c9-2392-922d-37af78a6716d.htm) | Indicates whether this Cogo Point is a Survey Point. |
|  | [LabelLocation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/afe3dd2c-f5c6-2459-34a7-a6b46c513ea2.htm) | Gets or sets the label location. |
|  | [LabelRotation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/64163d57-e081-21d8-10c3-44ef28357fea.htm) | Gets or sets the rotation value for the point label. |
|  | [LabelStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1937ed6b-0879-32d8-38a4-e24b34dda687.htm) | Gets or sets the point label style for the point. |
|  | [LabelStyleIdOverride](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f92008e5-126d-c5f9-0d0e-2853536d6a50.htm) | Gets the point label style for the point. This property is applied to the override settings of the point's primary PointGroup. |
|  | [Latitude](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/dc63c5c0-0c8c-0295-c726-dc4f90fba85d.htm) | Gets or sets the latitude for a point, relative to the coordinate zone and the transformation settings specified for the drawing. |
|  | [LeaderAttachment](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c1601a5a-9597-d451-f44e-11a3ba970293.htm) | Gets or sets the leader attachment option for the CogoPoint Label. |
|  | [LeaderTailVisibility](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d2a229dd-558f-6eb8-827d-1cf66d5d719f.htm) | Gets or sets the leader tail visibility for the CogoPoint Label. |
|  | [LeaderVisibility](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/57897b11-38f3-5dad-8744-38869db6eb42.htm) | Gets or sets the leader visibility for the CogoPoint Label. |
|  | [Location](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4c1b9c73-5745-4f73-a35d-257db38d3d23.htm) | Gets the point location. |
|  | [Longitude](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b4f1f412-29fa-f09d-7a70-3561f2acbda4.htm) | Gets or sets the longitude for a point, relative to the coordinate zone and the transformation settings specified for the drawing. |
|  | [MarkerRotation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/305aead4-2943-c624-13a0-52a8e8a90455.htm) | Gets or sets the rotation value for the point symbol. |
|  | [Northing](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2e540147-e7a4-0a3e-256d-e2ddfc98fd1b.htm) | Gets or sets a local northing value for the point. |
|  | [PointName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a016ca12-5ddb-dd30-3fbb-8a0c3f212028.htm) | Gets or sets the name of the Cogo Point. |
|  | [PointNumber](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/95dfc9a4-73b6-3c14-d665-5774a85a3eec.htm) | Gets or sets the point number. |
|  | [PrimaryPointGroupId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9acfd36e-6caf-b56c-f13f-750cff7a1b34.htm) | Gets the ObjectId of the primary PointGroup which the CogoPoint belongs to. |
|  | [ProjectVersion](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3b5a4227-6492-add1-cb13-d3d9b8ee9545.htm) | Specifies the version number of the local copy of the point in the drawing. Applies only to project points. |
|  | [RawDescription](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/51eccb47-c97e-800d-97b7-17ce8551b12e.htm) | Gets or sets an unexpanded description for the point, which could be the description entered by the surveyor in the field. |
|  | [RawDescriptionOverride](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bff763e4-142d-1cae-1dc8-822d8fed6fc3.htm) | Gets an unexpanded description for the point, which could be the description entered by the surveyor in the field. This property is applied the override settings in its primary PointGroup. |
|  | [Scale](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f6c68ef0-e454-965b-c776-f9d90a2f96c4.htm) | Gets the scale factor value of a point, relative to the coordinate zone and the transformation settings specified for the drawing. |
|  | [ScaleXY](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7c18915d-5cf4-317e-4dd8-63b427b4baac.htm) | Gets or sets the X-Y scale factor for the point symbol. |
|  | [ScaleZ](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5071bc04-9b5c-5993-38f4-1f480dd27a43.htm) | Gets or sets the Z scale factor for the point symbol. |
|  | [ShowToolTip](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/741aa59f-572f-e902-41c2-1da38699b723.htm) | Gets or sets whether the point should show tooltips in the UI. |
|  | [StyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c4f982c0-b581-9074-84c3-8cc6d52614e5.htm) | Gets or sets the point style for the point. |
|  | [StyleIdOverride](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/570ae29c-b506-6801-c53b-cf85ec077a5a.htm) | Gets the ObjectId of the override point style for the point in the point's primary PointGroup. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [ApplyDescriptionKeys](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6b787fa7-1d22-b4e7-f3e6-9818af2a5216.htm) | Applies the DescriptionKeys to the CogoPoint. |
|  | [ClearAllLabelTextComponentOverrides](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/eab3dc8a-c9e0-5dcb-98da-1d122dc34b61.htm) | Clears all text component overrides in the CogoPoint label. |
|  | [ClearLabelTextComponentOverrides](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1540d3a5-234e-aa4e-0185-a5c11624a118.htm) | Clears the text component overrides on the specified text component in the CogoPoint label. |
|  | [GetLabelTextComponentIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6dab8b71-4491-beb3-3318-47952de42b59.htm) | Gets an ObjectIdCollection containing the text components in the CogoPoint label. |
|  | [GetLabelTextComponentJustificationOverride](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/02b6dcfe-c489-f4f2-078f-15ed00cbf951.htm) | Gets the overriden justification on the specified text component in the CogoPoint label. |
|  | [GetLabelTextComponentOverride](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/51d98151-34e1-5874-f5d5-b2cd0f461d35.htm) | Gets the overriden text on the specified text component in the CogoPoint label. |
|  | [GetUDPValue(UDPBoolean)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/51a72599-efa8-0556-405f-55c6e42e69ac.htm) | Gets the value the for the user-defined property with a boolean data type. |
|  | [GetUDPValue(UDPDouble)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/03a1ed6e-c7e7-7e3b-6bca-7dc86b807bd2.htm) | Gets the value the for the user-defined property with a double data type. |
|  | [GetUDPValue(UDPEnumeration)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/255a0277-850b-041d-cc02-ce5097073db0.htm) | Gets the value the for the user-defined property with an enumeration data type. |
|  | [GetUDPValue(UDPInteger)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e8cd171f-7d9b-078a-00f2-933d6c6ed288.htm) | Gets the value the for the user-defined property with an integer data type. |
|  | [GetUDPValue(UDPString)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2da1b78f-2a72-afeb-42b8-80206da27dc6.htm) | Gets the value the for the user-defined property with a string data type. |
|  | [IsLabelTextComponentOverriden](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1e773f24-eb99-7f7b-8233-3b5fbf885d3c.htm) | Returns whether the specified text component is overridden in the CogoPoint label. |
|  | [Renumber(UInt32)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a7f0b234-6442-e2e0-0912-e7e070661130.htm) | Renumbers the PointNumber to a new value. |
|  | [Renumber(UInt32, PointNumberResolveType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/60faa08a-5554-7237-3696-a4cec8d41c32.htm) | Renumbers the PointNumber to a new value. |
|  | [ResetLabel](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4d5e32b5-1d7c-d42e-2231-a440efd119d3.htm) | Resets the CogoPoint label object to its defaults. |
|  | [ResetLabelLocation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/abcbf70d-7f40-3f40-f4f2-ff7c128142cb.htm) | Resets the location of the CogoPoint label object to its defaults. |
|  | [ResetLabelRotation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/09e940fc-5bfb-3636-c8f3-a44c9a0cf212.htm) | Resets the rotation status of the CogoPoint label object to its defaults. |
|  | [SetLabelTextComponentJustificationOverride](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7d4ce439-5565-cc45-0063-a806b3fb120b.htm) | Overrides the justification on the specified text component in the CogoPoint label. |
|  | [SetLabelTextComponentOverride](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c507fcae-001e-af9b-017b-4e04bbf04f78.htm) | Overrides the text on the specified text component in the CogoPoint label. |
|  | [SetUDPValue(UDPBoolean, Boolean)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/902f5730-15a6-acca-a484-3193f008690b.htm) | Sets the value the for the user-defined property with a boolean data type. |
|  | [SetUDPValue(UDPDouble, Double)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/549f68ab-97cd-55a3-bf1f-9caac180888c.htm) | Sets the value the for the user-defined property with a double data type. |
|  | [SetUDPValue(UDPEnumeration, String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/02be1227-c30f-811f-1f5c-45898ce02c31.htm) | Sets the value the for the user-defined property with an enumeration data type. |
|  | [SetUDPValue(UDPInteger, Int32)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/295c1454-8e7d-e615-49a4-db83ec5ead88.htm) | Sets the value the for the user-defined property with an integer data type. |
|  | [SetUDPValue(UDPString, String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6a318b5a-46d0-3dbe-1f53-0c5deedf50a9.htm) | Sets the value the for the user-defined property with a string data type. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
