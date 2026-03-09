The drawing shape used to represent items such as tees, wyes, elbows and reducers used in utility networks. A fitting connects pipes together to form a pipe network.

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
                      [Autodesk.Civil.DatabaseServicesPressurePart](PressurePart.md)\
                        Autodesk.Civil.DatabaseServicesPressureFitting\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccPressurePipesMgd (in AeccPressurePipesMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class PressureFitting : PressurePart
```

#### VB

```
Public NotInheritable Class PressureFitting
	Inherits PressurePart
```

#### C++

```
public ref class PressureFitting sealed : public PressurePart
```

The PressureFitting type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6c8eb140-7eee-7c6f-e283-52289fa12db1.htm) | Gets the Application. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [ConnectionCount](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e77ad089-87e6-60c1-e941-c847a2048849.htm) | Gets the number of connections for this part. Returns 2 for a pipe. Returns n for an appurtenance or a fitting, depending on the part's number of ports.  (Inherited from [PressurePart](PressurePart.md)) |
|  | [Description](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/751d9a84-e54f-fe00-8ed3-fcd5e0a052f1.htm) | Gets or sets the Entity object's description.  (Inherited from [Entity](Entity.md)) |
|  | [DisplayName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2629052f-fc61-f600-baa0-f5bc5ba3e4c7.htm) | Gets the Entity object's display name.  (Inherited from [Entity](Entity.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/af463576-0cf6-322d-27b6-7eb56f9e669f.htm) | Gets the Document. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [FingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ae0e32a3-5a2e-2e79-5ea4-0fb99e170476.htm) | Gets or sets FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [FolderId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b239e15-c3a2-eda5-2a3a-5c9c40d54078.htm) | Gets the folder ObjectId of the Entity Returns ObjectId::Null if the Entity is located in root folder  (Inherited from [Entity](Entity.md)) |
|  | [InsertionPointOffset](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3db5c741-4a45-160e-85f8-fe7d12bb4598.htm) | Gets the offset of insertion point to the reference alignment. |
|  | [InsertionPointStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a12e026e-7331-6b14-842f-6e79ddd16da1.htm) | Gets the station of insertion point to the reference alignment. |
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
|  | [Location](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/08e046e9-f03e-5c35-b715-14aa5b6fd085.htm) | Gets or sets the location. |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5f32a10e-256c-80ad-c4a9-19860553fea8.htm) | Gets part's name.  (Inherited from [PressurePart](PressurePart.md)) |
|  | [NetworkId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/35ab1ed6-bfbb-e03a-3579-8f13f1bd4e95.htm) | Gets the object id of the network to which this part belongs.  (Inherited from [PressurePart](PressurePart.md)) |
|  | [NetworkName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d48a7968-3ef3-521a-c716-c12e8840ad84.htm) | Gets the name of the network to which this part belongs.  (Inherited from [PressurePart](PressurePart.md)) |
|  | [ParamsBool](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/eebb794f-f2f6-ecef-2387-2bfce6ca0180.htm) | **Obsolete.** Gets the boolean parameters collection. (Inherited from [PressurePart](PressurePart.md)) |
|  | [ParamsDouble](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5f01636b-650f-c7ae-34c6-52b840ba8d71.htm) | **Obsolete.** Gets the double parameters collection. (Inherited from [PressurePart](PressurePart.md)) |
|  | [ParamsLong](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/347e7c6a-7837-63bd-d786-babe16885ebf.htm) | **Obsolete.** Gets the long parameters collection. (Inherited from [PressurePart](PressurePart.md)) |
|  | [ParamsString](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bc0128ba-048a-a1ba-ae43-147173c31e38.htm) | **Obsolete.** Gets the string parameters collection. (Inherited from [PressurePart](PressurePart.md)) |
|  | [PartData](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a0157aae-d6e7-89f0-640e-32cb97342770.htm) | Gets the pressure part data, which contain dynamic content data.  (Inherited from [PressurePart](PressurePart.md)) |
|  | [PartDescription](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9106e4f8-608e-0d50-2348-85ffa528e8d7.htm) | Gets the part’s description.  (Inherited from [PressurePart](PressurePart.md)) |
|  | [PartDomain](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7f9c23d8-2e5a-e612-2eac-213d9a0a90ec.htm) | Gets the pressure part's domain type  (Inherited from [PressurePart](PressurePart.md)) |
|  | [PartFamilyName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/999295e9-aa13-26fa-46cf-4842a96609d7.htm) | Gets the part's family name.  (Inherited from [PressurePart](PressurePart.md)) |
|  | [PartType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/70dfc241-61c0-bf10-ef8b-bbf0f1ed3092.htm) | Gets the pressure part's type  (Inherited from [PressurePart](PressurePart.md)) |
|  | [Position](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5c8a07f3-5e49-cff3-ad61-a4b5fde4199e.htm) | Gets or sets the position of the network part.  (Inherited from [PressurePart](PressurePart.md)) |
|  | [ProfileViewPartId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/43569b36-dd48-4ef5-451d-1d0f35b7db35.htm) | Gets the object id of the part's counterpart in profile views.  (Inherited from [PressurePart](PressurePart.md)) |
|  | [ReferenceAlignmentId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/00ffa177-4726-4305-8e04-490e4eb66824.htm) | Gets or sets the object id of the alignment which this part references.  (Inherited from [PressurePart](PressurePart.md)) |
|  | [ReferenceAlignmentName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/393f6be7-67da-af53-617e-7a28e1c8cae0.htm) | Gets the name of the alignment which this part references.  (Inherited from [PressurePart](PressurePart.md)) |
|  | [ReferenceSurfaceId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/55069ef7-2826-57a4-08c5-0976b99c8690.htm) | Gets or sets the object id of the surface which this part references.  (Inherited from [PressurePart](PressurePart.md)) |
|  | [ReferenceSurfaceName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b045009e-4984-9bd2-ed90-bcc5ca81c194.htm) | Gets the name of the surface which this part references.  (Inherited from [PressurePart](PressurePart.md)) |
|  | [ResultantHorizontalAngle](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5072025e-5f0e-694f-dec0-78040c5990cd.htm) | Gets the resultant horizontal angle of the Pressure Fitting object. This method is only valid for elbow fittings. |
|  | [ResultantVerticalAngle](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b40897bc-de3e-3562-801c-686e702fb3db.htm) | Gets the resultant vertical angle of the Pressure Fitting object. This method is only valid for elbow fittings. |
|  | [ShowToolTip](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c92ebb30-3209-0eb4-00f6-5fe43986f900.htm) | Gets or sets whether to show tooltips for the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [StyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/324aa23a-e4a6-f453-c0b0-4d9bb39061cb.htm) | Sets the PressureFitting's style Id.  (Overrides [EntityStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8ca3cbb7-8f41-cfb4-e030-d60289478846.htm)) |
|  | [StyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/efe7b9f7-9f36-fd73-3d62-c1e2e3f43767.htm) | Sets the PressureFitting's style name.  (Overrides [EntityStyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b642b40-2d4b-1d6b-ed7d-97cd645ade91.htm)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [AddToProfileView](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ee7697f3-8630-dc86-f8d6-ac43464529ec.htm) | Draws the part into the specified profile view.  (Inherited from [PressurePart](PressurePart.md)) |
|  | [ComputeFingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cb83fa6b-3ad5-fb58-59d8-b6d75ecc0da9.htm) | Compute FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [ConnectToPipe](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/10610e4b-647a-cb23-e6d8-c7c826317441.htm) | Connects the pipe/fitting/appurtenance to a specified pipe at specified connection ports.  (Overrides [PressurePartConnectToPipe(Int32, ObjectId, Int32)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/41f151f0-f8ab-d111-7f41-4fbdc0185711.htm)) |
|  | [DisconnectAt](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fda5e270-1107-df73-e6f6-3bdb3c55d079.htm) | Disconnects from the part connected at the specified port index.  (Inherited from [PressurePart](PressurePart.md)) |
|  | [Get3dBody](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5e71c368-7d68-5698-e171-a5d96595d277.htm) | Gets the pressure part’s 3d body  (Inherited from [PressurePart](PressurePart.md)) |
|  | [GetConnectionAt](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f6b43ab4-982e-31fb-1f41-80e10efb0b0b.htm) | Gets the connection info at the port index. For a pipe, 0 is the start, 1 is the end (also see Pipe.StartConnection, and pipe.EndConnection) For an appurtenance or a fitting, the index is the part's port.  (Inherited from [PressurePart](PressurePart.md)) |
|  | [GetPartSize](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/77c7867e-3d8d-3c8b-e440-2088e60d79f1.htm) | Gets the part size that is used to create this part.  (Inherited from [PressurePart](PressurePart.md)) |
|  | [GetProfileViewsDisplayingMe](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ceb17c7c-c7c7-9daf-663a-447b25e74233.htm) | Gets the object id collection of all the profile views in which this part was drawn.  (Inherited from [PressurePart](PressurePart.md)) |
|  | [GetReferenceInfo](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e00188ee-9ed6-8663-c7f5-cbc64fdc2399.htm) | For Data Shortcut reference entity (IsReferenceObject == true), gets the entity's reference information.  (Inherited from [Entity](Entity.md)) |
|  | [RemoveFromAllProfileViews](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/14fa3b94-9042-8c2b-06dc-4ed3ab57ce0e.htm) | Remove the part from all the profile views in which it is drawn.  (Inherited from [PressurePart](PressurePart.md)) |
|  | [RemoveFromProfileView](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a2f7a959-6e11-3af7-3253-4a1e31c25187.htm) | Remove the part from the specified profile view in which it is drawn.  (Inherited from [PressurePart](PressurePart.md)) |
|  | [SwapPartSize](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f7f8e4a0-5183-efa0-c247-e44390373f98.htm) | Swaps the part size.  (Inherited from [PressurePart](PressurePart.md)) |

## Remarks

PressureFittings represent physical objects such as tees, wyes, elbows and reducers. A PressureFitting is created by using the AddFitting () method in a PressurePipeNetwork object.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
