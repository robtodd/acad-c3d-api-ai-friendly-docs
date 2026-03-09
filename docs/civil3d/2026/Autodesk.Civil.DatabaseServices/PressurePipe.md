A pipe network part serving to move fluids from one point to another.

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
                        Autodesk.Civil.DatabaseServicesPressurePipe\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccPressurePipesMgd (in AeccPressurePipesMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class PressurePipe : PressurePart
```

#### VB

```
Public NotInheritable Class PressurePipe
	Inherits PressurePart
```

#### C++

```
public ref class PressurePipe sealed : public PressurePart
```

The PressurePipe type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6c8eb140-7eee-7c6f-e283-52289fa12db1.htm) | Gets the Application. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [Bearing](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b7afe7bc-a315-faf7-bfc9-c82c37cbb996.htm) | Gets the bearing of the pressure pipe object. |
|  | [Bulge](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/56091188-2165-d595-689a-b1717436c9d2.htm) | Gets the Bulge of the pressure pipe object. If it is equal to 0.0, this pipe is straight, if not, it is curved pipe. |
|  | [CenterPointLocation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/108cfae6-6a00-551c-3117-929e20f67066.htm) | Gets the center point location (easting,northing) of the pressure pipe object. If the property does not exist for this part, an exception will be thrown |
|  | [ChordLength](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/06da5d9c-9a59-037a-0a13-34fa3b4b976f.htm) | Gets the chrod length of the pressure pipe object. If the property does not exist for this part, an exception will be thrown |
|  | [ConnectionCount](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e77ad089-87e6-60c1-e941-c847a2048849.htm) | Gets the number of connections for this part. Returns 2 for a pipe. Returns n for an appurtenance or a fitting, depending on the part's number of ports.  (Inherited from [PressurePart](PressurePart.md)) |
|  | [CurveGeometry](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/006ccb9f-c2b3-9b3e-552b-998a90d4a698.htm) | Gets or sets the pipe curve geometry. |
|  | [Description](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/751d9a84-e54f-fe00-8ed3-fcd5e0a052f1.htm) | Gets or sets the Entity object's description.  (Inherited from [Entity](Entity.md)) |
|  | [DisplayName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2629052f-fc61-f600-baa0-f5bc5ba3e4c7.htm) | Gets the Entity object's display name.  (Inherited from [Entity](Entity.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/af463576-0cf6-322d-27b6-7eb56f9e669f.htm) | Gets the Document. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [EndConnection](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cefc3b90-6609-0dc9-6cef-6984134e5a42.htm) | Gets the connection at the end of the pressure pipe |
|  | [EndDir](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fa8a1ff7-6d25-0a47-0aef-1264fdedf974.htm) | Gets the end direction of the pressure pipe object. If the property does not exist for this part, an exception will be thrown |
|  | [EndElevation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/edf5935f-a0ab-62be-5a6f-871af892866c.htm) | Gets the end elevation of the pressure pipe. |
|  | [EndFittingId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/751683eb-57ca-c865-c259-6f2012eb0181.htm) | **Obsolete.**  Gets the end fitting id of the Pipe. If no connected fitting, return ObjectId::Null. |
|  | [EndOffset](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/03d61474-3875-a3ef-7de1-a0d673ac6d0e.htm) | Gets the offset of the ending point to the reference alignment. |
|  | [EndPartId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/45b0cebe-b978-3338-5390-47c6f633474b.htm) | Gets the end part id of the Pipe. If no connected part, return ObjectId::Null. |
|  | [EndPoint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f238bc7b-4160-000c-4453-b7fc06a915f9.htm) | Gets or sets the endpoint of the Pipe. |
|  | [EndStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/90bdb8e6-e9b6-2b73-383b-6e717ad64564.htm) | Gets the station of the ending point to the reference alignment. |
|  | [FingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ae0e32a3-5a2e-2e79-5ea4-0fb99e170476.htm) | Gets or sets FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [FolderId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b239e15-c3a2-eda5-2a3a-5c9c40d54078.htm) | Gets the folder ObjectId of the Entity Returns ObjectId::Null if the Entity is located in root folder  (Inherited from [Entity](Entity.md)) |
|  | [HasVerticalSegments](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2bd65c3e-10c1-4a3d-10f8-5a3bc384b0ad.htm) | Gets whether the pipe has vertical segments. |
|  | [HorizontalRadius](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ef1796ad-0598-4c1c-4b5d-7a8a06e415e1.htm) | Gets the horizontal radius of the pressure pipe object. |
|  | [InnerDiameter](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ec4d5561-0652-4fb6-831e-b0a9aed28b1a.htm) | Gets the inner diameter of the pressure pipe. |
|  | [IsCurve](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bfd5f40d-b7ac-27ed-8b8c-02e86ff782e0.htm) | Gets whether the the pipe is a curved pipe in plan. |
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
|  | [IsVerticalCurve](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ca257e1c-154d-5031-db5a-0ffc52c42d1b.htm) | Gets whether the pipe is a curved pipe in vertical. |
|  | [IsVerticalSag](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b710cc3c-5c6a-ede2-ed1b-7714193b84d2.htm) | Gets whether the pipe is a sag curved pipe in vertical. |
|  | [Length2DCenterToCenter](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/471bbbb1-153b-9729-abf0-0bc40702ecfa.htm) | Gets the two-dimensional length of the pressure pipe, measured from the center of the connected starting fitting to the center of the connected ending fitting. |
|  | [Length3DCenterToCenter](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2123fa06-71cb-703c-8697-43124ee3083c.htm) | Gets the three-dimensional length of the pipe, measured from the center of the connected starting fitting to the center of the connected ending fitting. |
|  | [MaximumCover](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d9ef7336-e115-05f8-809f-bf47d8476956.htm) | Gets the maximum cover of the pressure pipe object. |
|  | [MinimumCover](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/864745c8-42a3-818a-faf7-5c7ac4449471.htm) | Gets the minimum cover of the pressure pipe object. |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5f32a10e-256c-80ad-c4a9-19860553fea8.htm) | Gets part's name.  (Inherited from [PressurePart](PressurePart.md)) |
|  | [NetworkId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/35ab1ed6-bfbb-e03a-3579-8f13f1bd4e95.htm) | Gets the object id of the network to which this part belongs.  (Inherited from [PressurePart](PressurePart.md)) |
|  | [NetworkName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d48a7968-3ef3-521a-c716-c12e8840ad84.htm) | Gets the name of the network to which this part belongs.  (Inherited from [PressurePart](PressurePart.md)) |
|  | [NominalDiameter](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/20ace84c-d914-9d45-87ee-b6a9782dd673.htm) | Gets the nominal diameter of the pressure pipe. |
|  | [OuterDiameter](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d2b8b547-569d-2ed8-c614-3d1a85f7a8c6.htm) | Gets the outer diameter of the pressure pipe. |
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
|  | [ShowToolTip](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c92ebb30-3209-0eb4-00f6-5fe43986f900.htm) | Gets or sets whether to show tooltips for the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [Slope](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/aee01e5f-1b5f-8fab-ecfb-5ed2409dc148.htm) | Gets the pipe’s slope in absolute value. |
|  | [StartConnection](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/090d18dd-0498-60b4-5001-6233f47da27a.htm) | Gets the connection at the start of the pressure pipe |
|  | [StartDir](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/10d01d74-4431-b91e-f2df-fbe1db752297.htm) | Gets the start direction of the pressure pipe object. If the property does not exist for this part, an exception will be thrown |
|  | [StartElevation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c3631b90-f665-540d-e51f-224fd7518267.htm) | Gets the start elevation of the pressure pipe. |
|  | [StartFittingId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c329be01-cb57-2e5c-2dfb-d50482b349b8.htm) | **Obsolete.**  Gets the start fitting id of the Pipe. If no connected fitting, return ObjectId::Null. |
|  | [StartOffset](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4d88792d-1111-e416-b94d-5c37daf095c0.htm) | Gets the offset of the starting point to the reference alignment. |
|  | [StartPartId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5c0eb0b1-9a25-5a59-15ae-be5e179f5d1d.htm) | Gets the start part id of the Pipe. If no connected part, return ObjectId::Null. |
|  | [StartPoint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c279e4b1-3cff-8317-06fe-ddc28b0ace2e.htm) | Gets or sets the start point of the Pipe. |
|  | [StartStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/68bfc7a5-a68a-7386-76e6-4a1c6c05e4cd.htm) | Gets the station of the starting point to the reference alignment. |
|  | [StyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b02d2ec8-0f09-08c2-ac25-89f97a1bd020.htm) | Sets the PressurePipe's style Id.  (Overrides [EntityStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8ca3cbb7-8f41-cfb4-e030-d60289478846.htm)) |
|  | [StyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c8e90803-6ce2-7286-0f69-9826022f0010.htm) | Sets the PressurePipe's style name.  (Overrides [EntityStyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b642b40-2d4b-1d6b-ed7d-97cd645ade91.htm)) |
|  | [VerticalRadius](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b1a79ec8-6e80-08c8-3f4a-003db4741525.htm) | Gets the horizontal radius of the pressure pipe object. |
|  | [WallThickness](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ed443e0b-f37b-32a2-d3de-893f26cdf7af.htm) | Gets the pipe’s wall thickness. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [AddToProfileView](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ee7697f3-8630-dc86-f8d6-ac43464529ec.htm) | Draws the part into the specified profile view.  (Inherited from [PressurePart](PressurePart.md)) |
|  | [ComputeFingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cb83fa6b-3ad5-fb58-59d8-b6d75ecc0da9.htm) | Compute FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [ConnectToPipe](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9bb6b9d6-91f9-8774-9359-33ef353b4805.htm) | Connects the pipe to another pipe at specified connection ports.  (Overrides [PressurePartConnectToPipe(Int32, ObjectId, Int32)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/41f151f0-f8ab-d111-7f41-4fbdc0185711.htm)) |
|  | [ConnectToStructure](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6c47dee2-e3f5-80e6-7ecd-0dff7d56e18c.htm) | Connects the pipe to specified structure. |
|  | [DisconnectAt](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fda5e270-1107-df73-e6f6-3bdb3c55d079.htm) | Disconnects from the part connected at the specified port index.  (Inherited from [PressurePart](PressurePart.md)) |
|  | [DisconnectFromStructure](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/aee2256e-51d7-344d-d8a9-961f60330792.htm) | Disconnects the pipe from specified structure. |
|  | [Get3dBody](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5e71c368-7d68-5698-e171-a5d96595d277.htm) | Gets the pressure part’s 3d body  (Inherited from [PressurePart](PressurePart.md)) |
|  | [GetConnectedStructureIdAt](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a9fed3c5-a615-8059-bc2f-a59d849fd0c9.htm) | Gets the object id of connected structure at specified connection port. |
|  | [GetConnectionAt](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f6b43ab4-982e-31fb-1f41-80e10efb0b0b.htm) | Gets the connection info at the port index. For a pipe, 0 is the start, 1 is the end (also see Pipe.StartConnection, and pipe.EndConnection) For an appurtenance or a fitting, the index is the part's port.  (Inherited from [PressurePart](PressurePart.md)) |
|  | [GetPartSize](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/77c7867e-3d8d-3c8b-e440-2088e60d79f1.htm) | Gets the part size that is used to create this part.  (Inherited from [PressurePart](PressurePart.md)) |
|  | [GetProfileViewsDisplayingMe](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ceb17c7c-c7c7-9daf-663a-447b25e74233.htm) | Gets the object id collection of all the profile views in which this part was drawn.  (Inherited from [PressurePart](PressurePart.md)) |
|  | [GetReferenceInfo](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e00188ee-9ed6-8663-c7f5-cbc64fdc2399.htm) | For Data Shortcut reference entity (IsReferenceObject == true), gets the entity's reference information.  (Inherited from [Entity](Entity.md)) |
|  | [GetVerticalSegments](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e93e2354-8561-721f-415f-8e12607b3c96.htm) | Gets the array of vertical segments. |
|  | [RemoveFromAllProfileViews](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/14fa3b94-9042-8c2b-06dc-4ed3ab57ce0e.htm) | Remove the part from all the profile views in which it is drawn.  (Inherited from [PressurePart](PressurePart.md)) |
|  | [RemoveFromProfileView](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a2f7a959-6e11-3af7-3253-4a1e31c25187.htm) | Remove the part from the specified profile view in which it is drawn.  (Inherited from [PressurePart](PressurePart.md)) |
|  | [SwapPartSize](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f7f8e4a0-5183-efa0-c247-e44390373f98.htm) | Swaps the part size.  (Inherited from [PressurePart](PressurePart.md)) |

## Remarks

To make a new pipe a meaningful part of a pipe Network, it must be connected to fittings or other pipes using the ConnectToStructure() or ConnectToPipe() methods.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
