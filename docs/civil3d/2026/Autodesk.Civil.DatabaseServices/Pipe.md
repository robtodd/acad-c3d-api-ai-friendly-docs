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
                      [Autodesk.Civil.DatabaseServicesPart](Part.md)\
                        Autodesk.Civil.DatabaseServicesPipe\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class Pipe : Part
```

#### VB

```
Public NotInheritable Class Pipe
	Inherits Part
```

#### C++

```
public ref class Pipe sealed : public Part
```

The Pipe type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6c8eb140-7eee-7c6f-e283-52289fa12db1.htm) | Gets the Application. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [AverageLoss](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/edc1f954-fca4-eea9-cde6-a3cede1b7b2a.htm) | Gets or sets the pipe average loss. Thrown when newValue is less than 0.0. |
|  | [Bearing](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8319ae18-907b-26b4-529b-14fb5c8edf01.htm) | Gets the horizontal bearing for straight pipes, and chord bearing for curved pipes. |
|  | [ConnectedPartCount](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4c704f6a-c9a6-e0a0-a322-761ca43e8f9e.htm) | Gets the number of parts that connects to the part  (Inherited from [Part](Part.md)) |
|  | [CoverOfEndpoint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f3dba85a-cfc0-99fd-bc91-059bbe76fd06.htm) | Gets the end point's cover of pipe. |
|  | [CoverOfStartPoint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/678fa5ce-985f-412a-3f74-ab5900e6202b.htm) | Gets the start point's cover of pipe. |
|  | [CrossSectionalShape](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/12568481-be56-aa5d-f7f1-77eb00c8c4da.htm) | Gets the pipe’s cross sectional shape, such as circular, egg-shaped, elliptical, or rectangular. |
|  | [Curve2d](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c4411786-53a4-baeb-1786-a40a164184d3.htm) | Gets the pipe curve geometry in plan. |
|  | [CurveGeometry](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9a07eaa0-448b-7b8b-b896-d8f8bb3a7383.htm) | Gets or sets the pipe curve geometry. |
|  | [Description](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/751d9a84-e54f-fe00-8ed3-fcd5e0a052f1.htm) | Gets or sets the Entity object's description.  (Inherited from [Entity](Entity.md)) |
|  | [DisplayName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2629052f-fc61-f600-baa0-f5bc5ba3e4c7.htm) | Gets the Entity object's display name.  (Inherited from [Entity](Entity.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/af463576-0cf6-322d-27b6-7eb56f9e669f.htm) | Gets the Document. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [Domain](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c7dd0399-8d47-967e-abe9-f03c7f931c68.htm) | Gets the part's domain.  (Inherited from [Part](Part.md)) |
|  | [EndOffset](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cd121b20-425d-754d-fe3f-5521ff9444e2.htm) | Gets the offset of the ending point for the pipe object. |
|  | [EndPoint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c7c67a31-0582-55cf-5ca5-295f2d93c8c5.htm) | Gets or sets the endpoint of the Pipe. |
|  | [EndStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1da4bcce-0f52-1299-71b6-2ca0ba96c547.htm) | Gets the station of the ending point for the pipe object. |
|  | [EndStructureId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9fe89002-8da9-77d6-a4ff-05ffe265ce69.htm) | Gets the end structure id of the Pipe. If no connected structure, return ObjectId::Null. |
|  | [EnergyGradeLineDown](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ed501c02-3396-1c9e-7375-5b040e95b94f.htm) | Gets or sets the elevation of the hydraulic grade line for pipe networks flowing in a downstream direction and that contain hydraulic property data. |
|  | [EnergyGradeLineUp](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e972045f-fe78-885d-d209-785de3f42cda.htm) | Gets or sets the elevation of the energy grade line for pipe networks flowing in an upstream direction and that contain hydraulic property data. |
|  | [EntryLoss](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3bbc2fc4-b6e1-b605-acb0-55c2ef3432b2.htm) | Gets or sets the pipe entry loss. Thrown when newValue is less than 0.0. |
|  | [ExitLoss](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/45a435b5-1f34-b6dc-5a10-b133b44c67e5.htm) | Gets or sets the pipe exit loss. Thrown when newValue is less than 0.0. |
|  | [FingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ae0e32a3-5a2e-2e79-5ea4-0fb99e170476.htm) | Gets or sets FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [FlowDirection](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5c320b78-6ed9-e1a5-3684-2d3cc969485c.htm) | Gets the current flow direction of the pipe, relative to the start and endpoint of the pipe. |
|  | [FlowDirectionMethod](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ec0b5823-c521-036c-2359-efaed7901336.htm) | Gets or sets the method that is used to determine the flow for this pipe. |
|  | [FlowRate](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/81bf19da-4db9-257d-58c2-12ad48dac617.htm) | Gets or sets the pipe flow rate. |
|  | [FolderId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b239e15-c3a2-eda5-2a3a-5c9c40d54078.htm) | Gets the folder ObjectId of the Entity Returns ObjectId::Null if the Entity is located in root folder  (Inherited from [Entity](Entity.md)) |
|  | [HasManningCoefficient](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4053ec97-62c6-9e9a-e053-49676415968b.htm) | Gets a boolean value that pipe has manning coefficient or not |
|  | [HoldOnResizeType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/826135d7-18a3-2adc-9219-10b26255ccd1.htm) | Gets or sets how Structure should hold when resized. |
|  | [HydraulicGradeLineDown](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/156c3260-bd45-0ed6-bb99-f6b93d547ae0.htm) | Gets or sets the elevation of the hydraulic grade line for pipe networks flowing in a downstream direction and that contain hydraulic property data. |
|  | [HydraulicGradeLineUp](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8cd6ef19-4803-9018-5670-14292c918f98.htm) | Gets or sets the elevation of the hydraulic grade line for pipe networks flowing in an upstream direction and that contain hydraulic property data. |
|  | [InnerDiameterOrWidth](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/296b687e-e80f-1b06-d91f-083760a09632.htm) | Gets the inner diameter or inner width of the pipe. |
|  | [InnerHeight](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6b4e9d64-fc03-64cf-0da0-286064da9213.htm) | Gets the inner height of the pipe in drawing units. |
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
|  | [JunctionLoss](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/97d9cdd9-a547-fe66-2ce5-fae69ee754c5.htm) | Gets or sets the pipe junction loss. |
|  | [KnownFlow](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/09f80928-1564-60d0-7270-963283a21f64.htm) | Gets or sets the the known flow to a network part. This value is used by the Analyze Gravity Network command in addition to any flow resulting from a catchment.  (Inherited from [Part](Part.md)) |
|  | [Length2D](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3afebc59-757b-ddc8-051e-d2c8ed6f002f.htm) | Gets the two-dimensional length of the pipe, measured from from pipe start to pipe end. |
|  | [Length2DCenterToCenter](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/41520a32-eacf-f272-77f3-d88b35b22cb2.htm) | Gets the two-dimensional length of the pipe, measured from the center of the connected starting structure to the center of the connected ending structure. |
|  | [Length2DToInsideEdge](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4c53a731-a81b-45d5-32b2-6d97a7fa25f1.htm) | Gets the two-dimensional length of the pipe, measured from the inside edge of the connected starting structure to the inside edge of the connected ending structure. |
|  | [Length3D](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6ce473ea-a9cf-fd20-ab34-d9f197aa4a82.htm) | Gets the three-dimensional length of the pipe, measured from from pipe start to pipe end. |
|  | [Length3DCenterToCenter](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/56120143-74c0-19fc-63a2-40b558d5731b.htm) | Gets the three-dimensional length of the pipe, measured from the center of the connected starting structure to the center of the connected ending structure. |
|  | [Length3DToInsideEdge](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/aa70a356-7a57-89b0-357c-270e6c8b6a81.htm) | Gets the three-dimensional length of the pipe,measured from the inside edge of the connected starting structure to the inside edge of the connected ending structure. |
|  | [ManningCoefficient](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/225a613c-045b-7565-b55b-b7b029bc558a.htm) | Gets the manning coefficient |
|  | [Material](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/86f680f0-7ce4-04df-938e-481ba46f77d5.htm) | Gets the material defined for this part.  (Inherited from [Part](Part.md)) |
|  | [MaximumCover](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4b1da2bb-9197-a428-01a2-40121a5ed539.htm) | Gets the maximum depth of cover along the entire length of pipe, from the top outside of the pipe to the reference surface. |
|  | [MinimumCover](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f581b177-ce43-cdcb-2234-ef93e5f33278.htm) | Gets the minimum depth of cover along the entire length of pipe, from the top outside of the pipe to the reference surface. |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7dc1e2a1-e74e-31ec-6828-e32186fb78b4.htm) | Gets part's name.  (Inherited from [Part](Part.md)) |
|  | [NetworkId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5891ffe7-23fd-28a5-d9d0-66105e698c19.htm) | Gets the object id of the network to which this part belongs  (Inherited from [Part](Part.md)) |
|  | [NetworkName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/755b6e1e-e16a-ac8f-6086-f1db4a32bc74.htm) | Gets the name of the network to which this part belongs  (Inherited from [Part](Part.md)) |
|  | [OuterDiameterOrWidth](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1516bb40-378c-b506-d3f2-20571682a23c.htm) | Gets the outer diameter or outer width of the pipe. |
|  | [OuterHeight](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/30cf6ee2-eceb-1941-22ca-86beaba84475.htm) | Gets the outer height of the pipe in drawing units. |
|  | [OverrideRuleSet](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/445851b6-2b85-42f8-3463-da274eb125de.htm) | Gets or sets whether to use overridden rules.  (Inherited from [Part](Part.md)) |
|  | [ParamsBool](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e587668b-e854-2d75-7ab1-bd97516112b1.htm) | Gets the boolean parameters collection. (Inherited from [Part](Part.md)) |
|  | [ParamsDouble](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ab6656ce-f1cb-17fd-4120-66e24894c149.htm) | Gets the double parameters collection. (Inherited from [Part](Part.md)) |
|  | [ParamsLong](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c81c983f-7184-9011-5a6c-304493b72fd6.htm) | Gets the long parameters collection. (Inherited from [Part](Part.md)) |
|  | [ParamsString](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bc3f5a34-dc86-6633-9624-7981a28cd55d.htm) | Gets the string parameters collection. (Inherited from [Part](Part.md)) |
|  | [PartData](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f32b2833-7274-0ecf-e9b2-32dcfe409275.htm) | Gets or sets the part data record.  (Inherited from [Part](Part.md)) |
|  | [PartDefId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/83cd54f0-46a4-ff8b-3898-f6b12909506a.htm) | Gets the object id of PartDef.  (Inherited from [Part](Part.md)) |
|  | [PartDescription](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8a688e74-2081-6689-8d8a-860f9ea156a2.htm) | Gets the part’s description in content catalog.  (Inherited from [Part](Part.md)) |
|  | [PartFamilyId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cd8c23d9-cc7c-ecc0-372c-0eef3e766f51.htm) | Gets the part family Id  (Inherited from [Part](Part.md)) |
|  | [PartFamilyName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2a7a6dd3-11ad-6216-c6e0-79c8760c5638.htm) | Gets the part family name  (Inherited from [Part](Part.md)) |
|  | [PartSizeName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b0a76a38-e4d9-e341-9345-3071a908ec08.htm) | Gets the part size name.  (Inherited from [Part](Part.md)) |
|  | [PartSubType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bf5ab4bf-da1e-180b-a184-cc7b72f959a9.htm) | Gets the part’s subtype.  (Inherited from [Part](Part.md)) |
|  | [PartType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/804068fb-1a2b-d9ad-82f7-51274a928efa.htm) | Gets the type of the network park. (Inherited from [Part](Part.md)) |
|  | [Position](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3b3edd9a-cd13-00d3-1522-5603e80620c9.htm) | Gets or sets the position of the network part.  (Inherited from [Part](Part.md)) |
|  | [ProfileViewPartId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1f24149a-c665-8ba1-fc74-35320eeb53f7.htm) | Gets the object id of the part's counterpart in profile views.  (Inherited from [Part](Part.md)) |
|  | [Radius](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0194ff85-dd3d-c489-54d9-8556bf044c5c.htm) | Gets the radius of the pipe. |
|  | [RefAlignmentId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0e54b686-f10d-15cc-d0fb-f8fd85471c32.htm) | Gets or sets the object id of the alignment which this part references.  (Inherited from [Part](Part.md)) |
|  | [RefAlignmentName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8ebbab0e-f80c-c726-905d-361d57c5f97a.htm) | Gets the name of the alignment which this part references  (Inherited from [Part](Part.md)) |
|  | [RefSurfaceId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fef93618-93a2-7130-3a1e-7ba1e66988f4.htm) | Gets or sets the object id of the surface that this part references.  (Inherited from [Part](Part.md)) |
|  | [RefSurfaceName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/43b8e01b-7916-b2a3-672c-02f02ec63330.htm) | Gets the name of the surface which this part references.  (Inherited from [Part](Part.md)) |
|  | [ReturnPeriod](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c3829abb-2f5b-19e2-dba0-72bd959cadf7.htm) | Gets or sets the pipe return period. |
|  | [RuleSetStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f9bb34c6-3f63-756b-2977-3c77fe170430.htm) | Gets or sets the object id of RuleSetStyle.  (Inherited from [Part](Part.md)) |
|  | [RuleSetStyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ba567f15-3301-8d6d-e906-a90849967e63.htm) | Gets or sets RuleSetStyle by name.  (Inherited from [Part](Part.md)) |
|  | [SectionViewPartId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2d32b6ca-c87b-f021-bc39-f4a5db355923.htm) | Gets the object id of the part's counterpart in section views.  (Inherited from [Part](Part.md)) |
|  | [ShowToolTip](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c92ebb30-3209-0eb4-00f6-5fe43986f900.htm) | Gets or sets whether to show tooltips for the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [Slope](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b9a6d588-057f-a1b0-9704-5ec953964b03.htm) | Gets the pipe’s slope in absolute value. |
|  | [Solid3dBody](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c89ab82e-a5eb-e04d-6c95-d9432fbb3c10.htm) | Gets the 3d solid body of the part.  (Inherited from [Part](Part.md)) |
|  | [StartOffset](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9bafcf9f-3f6e-ed5d-dc1a-4baf94c35da7.htm) | Gets the offset of the starting point for the pipe object. |
|  | [StartPoint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/48cdbcb7-2be0-73ca-9630-012c2a6d40cb.htm) | Gets or sets the start point of the Pipe. |
|  | [StartStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ee89a85f-5f37-7666-2cc3-34b91323271c.htm) | Gets the station of the starting point for the pipe object. |
|  | [StartStructureId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a6b3f45f-d738-1058-bb46-c77af583dd5b.htm) | Gets the start structure id of the Pipe. If no connected structure, return ObjectId::Null. |
|  | [StyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/729fcd53-59b4-405d-2e69-b75c7e18ddb0.htm) | Sets the Pipe's style Id.  (Overrides [EntityStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8ca3cbb7-8f41-cfb4-e030-d60289478846.htm)) |
|  | [StyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b642b40-2d4b-1d6b-ed7d-97cd645ade91.htm) | Gets or sets the Entity object's style name.  (Inherited from [Entity](Entity.md)) |
|  | [SubEntityType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e42fd130-90e6-0351-1e27-a02fbe8a09a5.htm) | Gets the type of the pipe. |
|  | [SurfaceId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4f37f7ca-a4b7-338d-1861-ba77f00ee84a.htm) | **Obsolete.**  Gets or sets the object id of the surface that this part references.  (Inherited from [Part](Part.md)) |
|  | [WallThickness](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b25bf5cc-5963-6196-4690-246ede46d48d.htm) | Gets the wall thickness for this structure, measured from the inside edge of the structure to the outside edge of the structure.  (Inherited from [Part](Part.md)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [AddToProfileView](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9f876ccd-a13f-a932-f07f-50bb0a4ff3e0.htm) | Draws the part into the specified profile view.  (Inherited from [Part](Part.md)) |
|  | [AddToSectionView](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b2c25eb8-87b0-3ce8-7be2-ba11208b1353.htm) | Draws the part into the specified section view.  (Inherited from [Part](Part.md)) |
|  | [AdjustEndpoint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b037df57-6d62-7884-349a-4b3386730acd.htm) | Adjusts the location where the pipe endpoint connects within the connected structure. You can adjust the the pipe to connect to the structure's center, inner wall or outer wall. You can also specify a positive offset. |
|  | [ApplyRules](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ec3e3cbd-8ebd-a873-92a7-7caa93cce281.htm) | Applies rules.  (Inherited from [Part](Part.md)) |
|  | [ComputeFingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cb83fa6b-3ad5-fb58-59d8-b6d75ecc0da9.htm) | Compute FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [ConnectToPipe](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2e2567bd-87f2-6f22-0cd0-6aaea09d15c6.htm) | Connect one pipe to another pipe. If needed, disconnect the original one and move the pipe to that pipe for connecting and add a structure. |
|  | [ConnectToStructure](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0d2d1622-2919-cb07-7dec-577aadf4ded2.htm) | Connect one pipe to another structure. If needed, disconnect the original one and move the pipe to that structure for connecting. |
|  | [Disconnect](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/26bb3f15-b1e6-b36e-fbc6-86d9fe12dad8.htm) | Disconnect pipe. |
|  | [GetAvailablePipeLabelIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/33ed79f2-f387-67f5-43b2-585247bb4360.htm) | Gets an ObjectIdCollection of available PipeLabels. |
|  | [GetAvailableSpanningPipeLabelIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/de16d814-af87-0fbd-396f-9b0869adbee2.htm) | Gets an ObjectIdCollection of SpanningPipeLabels. |
|  | [GetClosestPointTo](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f311be6f-c58c-9b25-1a49-dc37846ad0ba.htm) | **Obsolete.**  Gets the closest point found to the given point on a pipe. |
|  | [GetLabelIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a3389e1f-8a8a-9474-8879-aedcf1c0b327.htm) | **Obsolete.**  Gets an ObjectIdCollection of labels on the pipe. |
|  | [GetOverriddenRuleIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/833fdcd2-2c2b-8b8c-ab1c-e9555c7a1c3d.htm) | Gets the overridden Rule ids which this part contains.  (Inherited from [Part](Part.md)) |
|  | [GetParamAtPoint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f9437401-20b6-f1c7-3d12-30b31274269c.htm) | Gets the scale on the pipe for the given point. |
|  | [GetPartSizeId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/94913c42-0eee-bb34-80a4-823a020f07e5.htm) | Gets ObjectId of the [PartSize](../Autodesk.Civil.DatabaseServices.Styles/PartSize.md) that is used to create this part.  (Inherited from [Part](Part.md)) |
|  | [GetPipeLabelIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/58598ffe-91fa-0574-b802-fad9cba57338.htm) | Gets an ObjectIdCollection of labels on the pipe. |
|  | [GetPointAtParam](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6cebc13b-09f1-a8d0-f9c0-8b234b5fcf41.htm) | Gets a 3d point for the given parameter. |
|  | [GetProfileViewsDisplayingMe](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/307afdd4-7ad4-d57f-c273-a0d54d9222fe.htm) | Gets the object id collection of all the profile views in which this part was drawn.  (Inherited from [Part](Part.md)) |
|  | [GetProject2dPointVertically](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5ec2384b-7c02-046b-720f-5b02c4e21f32.htm) | Returns true if get the Project2dPoint successfully, otherwise false. |
|  | [GetReferenceInfo](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e00188ee-9ed6-8663-c7f5-cbc64fdc2399.htm) | For Data Shortcut reference entity (IsReferenceObject == true), gets the entity's reference information.  (Inherited from [Entity](Entity.md)) |
|  | [GetSectionViewsDisplayingMe](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b27e196e-dec5-a142-07b3-9600fde90892.htm) | Gets the object id collection of all the section views in which this part was drawn.  (Inherited from [Part](Part.md)) |
|  | [IsMaxCoverViolated](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3669c18a-a4b7-5651-9eba-d0960b915b76.htm) | Returns true if the Maximum Cover is violated. |
|  | [IsMinCoverViolated](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d35f6bc0-0e3b-580f-c6cb-30b3568e4ecf.htm) | Returns true if the Minimum Cover is violated. |
|  | [RemoveFromAllProfileViews](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/89584fed-fed0-c39b-4b62-9e5c56b134f8.htm) | Remove the part from all the profile views in which it is drawn.  (Inherited from [Part](Part.md)) |
|  | [RemoveFromAllSectionViews](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b795fc16-6900-7df7-39fb-fd33366a46b7.htm) | Removes the part from all the section views in which it is drawn.  (Inherited from [Part](Part.md)) |
|  | [RemoveFromProfileView](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7dab8abd-b713-0073-46fc-63bb13f072bf.htm) | Remove the part from the specified profile view in which it is drawn.  (Inherited from [Part](Part.md)) |
|  | [RemoveFromSectionView](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5924a225-3128-ed1f-c36d-83d4560dcf42.htm) | Removes the part from the specified section view in which it is drawn.  (Inherited from [Part](Part.md)) |
|  | [ResizeByInnerDiameterOrWidth](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cffd784b-9421-9366-e3e2-ec26fff18e1c.htm) | Resize the pipe by inner diameter or width. |
|  | [SetSlopeHoldEnd](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cfbf959d-da10-9414-464e-64583b281ad7.htm) | Sets the slope of the pipe away from the pipe’s end point. |
|  | [SetSlopeHoldStart](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c0aa4009-47e6-b714-e518-4e7db3d153fe.htm) | Sets the slope of the pipe away from the pipe’s start point. |
|  | [SwapPartFamilyAndSize](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/72fa5a51-22f1-7d1c-da12-3c68a3aac004.htm) | Swaps the part family and size.  (Inherited from [Part](Part.md)) |

## Remarks

Pipe objects represent the conduits of the pipe network. Pipes are created using the Network object's AddLinePipe() and
AddCurvePipe() methods. Both methods require you to specify a particular part family and a particular part size filter object
(both identified by ObjectId) as well as the geometry information (line or curve) of the pipe. The order of the start and
end points of the geometry may have meaning in describing flow direction.
To make a new pipe a meaningful part of a pipe Network, it must be connected to structures or other pipes using the ConnectToStructure() or ConnectToPipe() methods.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
